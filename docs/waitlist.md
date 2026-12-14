# Waitlist (/waitlist/)

Static page + Supabase. No build step, no dependencies.

| What | Where |
|---|---|
| Page (generated) | `tools/build_pages.py` → `waitlist_page()` → `waitlist/index.html` |
| Products, Supabase URL, anon key | `waitlist/config.js` |
| Form logic | `waitlist/waitlist.js` |
| Styles | `site.css`, section `=== WAITLIST ===` |
| Database | `supabase/migrations/*_waitlist_signups.sql` |
| Privacy text | `tools/build_pages.py` → `privacy_page()` (section `#waitlist`) |

## Viewing sign-ups

Supabase dashboard → project → Table Editor → `waitlist_signups`.
Set `status` by hand as you work through them: `new` → `contacted` → `converted` / `closed`.
There are no email notifications (owner decision 2026-12-14).

## Adding a product

1. Add an entry to `products` in `waitlist/config.js` (id, name, note, status, url).
2. Allow the id in the database. Run in the SQL editor and save it as a new file in
   `supabase/migrations/` (list every id, old and new):

   ```sql
   alter table public.waitlist_signups drop constraint waitlist_signups_products_allowed;
   alter table public.waitlist_signups add constraint waitlist_signups_products_allowed check (
     products <@ array['re201-panel','re301-panel','mpc2000xl-case','mpc2000-case','tr909-case','NEW-ID']::text[]
   );
   ```

   Without this step sign-ups for the new product are rejected ("Something in the form wasn't accepted").
3. Optional: link to it with `/waitlist/?product=NEW-ID` (preselects it and is saved in `source`).
4. Commit, push `main`, deploy (runbook: `~/Brain/4-Projects/infra/vps.md`).

Changing a status (in progress → available) is only step 1. Never rename an id: old rows keep it.

## Security model

- The anon key in `config.js` is public. The `anon` role has `INSERT` on selected columns only and an
  RLS insert policy; no select/update/delete. `status`, `created_at`, `consent_at` are set by the trigger.
- Trigger `waitlist_signups_before_insert` normalises input and rejects a 4th sign-up from the same email
  within 24 h (`waitlist_rate_limited`).
- Front: honeypot field `website` and a 2.5 s minimum fill time; both fake success and send nothing.
- Later, if spam appears: Cloudflare Turnstile verified by an Edge Function.
