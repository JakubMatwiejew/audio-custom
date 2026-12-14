// Audio Custom · waitlist configuration
//
// To add a product: add an entry to `products` below, then allow its id in the
// database (see docs/waitlist.md: one-line migration). Order here = order on the page.
//   id      short, stable, lowercase; stored in the database, never rename
//   name    shown on the card and in the form
//   note    one line under the name
//   status  "in-progress" | "planned" | "available"
//   url     product page, or null if there is none yet
//
// The Supabase URL and publishable (anon) key are public by design: the anon role can only
// insert into waitlist_signups (row level security), never read.

window.AC_WAITLIST = {
  supabaseUrl: "https://fgsmcozwuhwvslucvhvn.supabase.co",
  supabaseAnonKey: "sb_publishable_HENTek9QNrmmnxrY8cttIg_HHSbMeFr",

  products: [
    {
      id: "re201-panel",
      name: "Space Echo RE-201 replacement panel",
      note: "Metal faceplate with the original layout and legends.",
      status: "in-progress",
      url: "/space-echo-re-201-panel/",
    },
    {
      id: "re301-panel",
      name: "Chorus Echo RE-301 replacement panel",
      note: "Metal faceplate with the black, green and brushed sections.",
      status: "in-progress",
      url: "/chorus-echo-re-301-panel/",
    },
    {
      id: "mpc2000xl-case",
      name: "Akai MPC2000XL enclosure clone",
      note: "A new enclosure for units with a cracked, worn or missing original.",
      status: "in-progress",
      url: "/mpc2000xl-enclosure/",
    },
    {
      id: "mpc2000-case",
      name: "Akai MPC2000 (classic) enclosure clone",
      note: "The same idea for the original MPC2000.",
      status: "planned",
      url: null,
    },
    {
      id: "tr909-case",
      name: "Roland TR-909 enclosure clone",
      note: "A new enclosure for the TR-909.",
      status: "planned",
      url: null,
    },
  ],

  statusLabels: {
    "in-progress": "In progress",
    planned: "Planned",
    available: "Available",
  },
};
