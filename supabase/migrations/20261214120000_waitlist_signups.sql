-- Waitlist for audiocustom.pl (/waitlist/).
-- The public site inserts with the anon key; nobody but the owner can read.
-- Allowed product ids must match waitlist/config.js. To add a product, add its
-- id there and run a new migration that recreates waitlist_signups_products_allowed
-- (see docs/waitlist.md).

create table public.waitlist_signups (
  id            uuid primary key default gen_random_uuid(),
  created_at    timestamptz not null default now(),
  name          text not null,
  email         text not null,
  products      text[] not null default '{}',
  other_request text,
  country       text not null,
  quantity      int not null default 1,
  notes         text,
  consent       boolean not null,
  consent_at    timestamptz not null default now(),
  source        text,
  status        text not null default 'new',

  constraint waitlist_signups_name_len     check (char_length(btrim(name)) between 1 and 120),
  constraint waitlist_signups_email_len    check (char_length(email) between 3 and 254),
  constraint waitlist_signups_email_format check (email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  constraint waitlist_signups_other_len    check (other_request is null or char_length(other_request) <= 1000),
  constraint waitlist_signups_country_len  check (char_length(btrim(country)) between 2 and 80),
  constraint waitlist_signups_quantity     check (quantity between 1 and 100),
  constraint waitlist_signups_notes_len    check (notes is null or char_length(notes) <= 2000),
  constraint waitlist_signups_source_len   check (source is null or char_length(source) <= 300),
  constraint waitlist_signups_consent      check (consent = true),
  constraint waitlist_signups_status       check (status in ('new', 'contacted', 'converted', 'closed')),
  constraint waitlist_signups_products_len check (cardinality(products) <= 20),
  constraint waitlist_signups_something    check (
    cardinality(products) > 0 or char_length(btrim(coalesce(other_request, ''))) > 0
  ),
  constraint waitlist_signups_products_allowed check (
    products <@ array['re201-panel', 're301-panel', 'mpc2000xl-case', 'mpc2000-case', 'tr909-case']::text[]
  )
);

comment on table public.waitlist_signups is 'Waitlist sign-ups from audiocustom.pl/waitlist/. Insert-only for anon.';

create index waitlist_signups_email_created_idx on public.waitlist_signups (email, created_at desc);
create index waitlist_signups_created_idx on public.waitlist_signups (created_at desc);

-- Normalise input, pin server-side fields and limit sign-ups per email.
-- security definer: anon has no select, but the per-day count must see the rows.
create or replace function public.waitlist_signups_before_insert()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  recent int;
begin
  new.email         := lower(btrim(new.email));
  new.name          := btrim(new.name);
  new.country       := btrim(new.country);
  new.other_request := nullif(btrim(coalesce(new.other_request, '')), '');
  new.notes         := nullif(btrim(coalesce(new.notes, '')), '');
  new.products      := coalesce(array(select distinct unnest(new.products) order by 1), '{}');
  new.created_at    := now();
  new.consent_at    := now();
  new.status        := 'new';

  select count(*) into recent
    from public.waitlist_signups
   where email = new.email
     and created_at > now() - interval '24 hours';

  if recent >= 3 then
    raise exception 'waitlist_rate_limited'
      using errcode = 'P0001',
            hint = 'Max 3 sign-ups per email address per 24 hours.';
  end if;

  return new;
end;
$$;

revoke all on function public.waitlist_signups_before_insert() from public, anon, authenticated;

create trigger waitlist_signups_before_insert
  before insert on public.waitlist_signups
  for each row execute function public.waitlist_signups_before_insert();

-- RLS: anon may insert only. No select/update/delete policies exist, so those are denied.
alter table public.waitlist_signups enable row level security;

revoke all on table public.waitlist_signups from anon, authenticated;
grant insert (name, email, products, other_request, country, quantity, notes, consent, source)
  on table public.waitlist_signups to anon;

create policy waitlist_signups_anon_insert
  on public.waitlist_signups
  for insert
  to anon
  with check (consent = true);
