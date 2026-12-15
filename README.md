# DGT Study Desk

Study notes and tests for the Spanish DGT theory exam, for category B (cars) and A1/A2 (motorcycles).

The main screen lets you choose a category, then one of its 13 topics. Category B is complete, with all 13 topics written: Topic 1, definitions and general concepts; Topic 2, use of the road; Topic 3, speed; Topic 4, priority; Topic 5, manoeuvres; Topic 6, carrying people and goods; Topic 7, lights; Topic 8, signs and signals; Topic 9, documentation; Topic 10, accidents and their factors; Topic 11, first aid; Topic 12, driving techniques; and Topic 13, vehicle maintenance and accessories. Category A1/A2 is complete too, with all 13 topics written: Topic 1, definitions and general concepts; Topic 2, use of the road; Topic 3, speed; Topic 4, priority; Topic 5, manoeuvres; Topic 6, carrying people and goods; Topic 7, lights; Topic 8, signs and signals; Topic 9, documentation; Topic 10, accidents and their factors; Topic 11, first aid; Topic 12, riding techniques; and Topic 13, maintenance and accessories. A topic that is listed in the catalogue but not yet written shows as "Coming soon".

- English, Spanish and Ukrainian, chosen from a language menu at the top of every page
- Light and dark theme
- Questions per topic (58 in Topic 1, 92 in Topic 2, 88 in Topic 3, 91 in Topic 4, 137 in Topic 5, 95 in Topic 6, 77 in Topic 7, 196 in Topic 8, 116 in Topic 9, 259 in Topic 10, 107 in Topic 11, 99 in Topic 12, 77 in Topic 13; 60 in A1/A2 Topic 1, 89 in A1/A2 Topic 2, 70 in A1/A2 Topic 3, 60 in A1/A2 Topic 4, 93 in A1/A2 Topic 5, 60 in A1/A2 Topic 6, 62 in A1/A2 Topic 7, 120 in A1/A2 Topic 8, 88 in A1/A2 Topic 9, 89 in A1/A2 Topic 10, 79 in A1/A2 Topic 11, 81 in A1/A2 Topic 12, 63 in A1/A2 Topic 13): exam simulation (30 questions, pass with 3 mistakes or fewer), all questions by section, and practice of your own mistakes
- Printable PDFs of each topic in English, Spanish and Ukrainian, with a self-test
- Progress, mistakes, error analysis and a generated study task
- Accounts (with `npm start`): sign up with name, surname, email and password, or continue with Google, and your progress follows you to every device where you sign in

## Open it

Open `dgt-study-desk.code-workspace` in VS Code (File > Open Workspace from File). It carries the settings, tasks, debug configuration and extension recommendations.

## Run it

1. **Terminal** (recommended): `npm start`, then open http://localhost:5173. Needs Node.js 24.7 or newer, no packages.
2. **Run and Debug (F5):** "Open in Chrome" starts the same server and opens the main screen with the debugger attached.

Progress is saved in the browser either way (see below), so **Live Server**, any static web host and opening `index.html` straight from disk all work too, only without accounts: the "Sign in" button appears only when `server.js` serves the site.

`npm test` runs the server's tests (Node's built-in test runner, no packages).

## Pages

- `index.html`: the main screen. Choose a category, then a topic (`index.html#b` lists category B, `index.html#a` lists A1/A2). Each topic shows how far you've got: questions seen, accuracy and open mistakes. **Continue** reopens the last topic you studied. Export and Import are at the bottom.
- `topics/b-01.html` to `topics/b-13.html`: Topics 1 to 13 of category B; `topics/a-01.html` to `topics/a-13.html`: Topics 1 to 13 of category A1/A2; with their study notes and tests. The arrow at the top left goes back to the topic list.
- `login.html`, `register.html`, `account.html`: signing in, creating an account, and the account itself (name, how you sign in, sign out). Every page's header links to them: "Sign in", or your name with a small menu once you are signed in.

## Layout

| Path | What it is | Edit by hand? |
|---|---|---|
| `index.html` | Main screen: categories and topics | Yes |
| `topics/b-01.html` … `b-13.html`, `a-01.html` … `a-13.html` | One page per written topic, in all of its languages | No, generated |
| `server.js` | The server: serves the pages and the accounts API (`npm start`) | Yes |
| `server/` | The server's parts: `app.js` (routes), `auth.js` (sign-up, sign-in, sign-out), `google.js` (Google sign-in), `progress.js` (progress in the account), `password.js` (password hashing), `validate.js` (field rules), `sessions.js`, `db.js` (database and its schema), `store.js` (queries), `http.js`, `static.js`, `ratelimit.js`, `config.js` (settings) | Yes |
| `test/` | Tests for the server (`npm test`) | Yes |
| `login.html`, `register.html`, `account.html` | The account pages | Yes |
| `.env.example` | Every setting of the server, explained; copy it to `.env` | Yes |
| `data/app.db` | The accounts database, created on first start. Not in git | |
| `css/styles.css` | All styles and the light/dark colour tokens | Yes |
| `js/shared.js` | Used by every page: saving progress, export/import, language and theme, the account button and keeping progress in the account | Yes |
| `js/auth.js` | The account pages: forms, checks and messages | Yes |
| `js/home.js` | The main screen | Yes |
| `js/app.js` | A topic's tests, error analysis and study task | Yes |
| `js/catalog.js` | Categories and topics for the main screen | No, generated |
| `js/topics/b-01.js` … `b-13.js`, `a-01.js` … `a-13.js` | Each topic's question bank and section recaps | No, generated |
| `tools/catalog.py` | Categories, the 13 topics in each, and their titles | Yes |
| `tools/topics/__init__.py` | The list of written topics (`BUILT`) | Yes |
| `tools/topics/b01/`, `b02/` | One folder per topic: `content.py` (study text as English/Spanish pairs), `diagrams.py` (SVG figures), `bank.py` (questions; the first option is always the correct one), `__init__.py` (titles and intro), `uk.py` (the Ukrainian text, see below) | Yes |
| `tools/i18n.py` | Puts the Ukrainian text into a topic for the build; `todo` and `check` show what is left to translate | Yes |
| `tools/blocks.py`, `tools/svgkit.py` | Building blocks for the study text and the figures, shared by all topics | Yes |
| `tools/build_site.py` | Regenerates the topic pages, their data and `js/catalog.js` | |
| `tools/build_pdf.py` | Regenerates the PDFs in `pdf/` (needs Google Chrome) | |
| `pdf/` | Printable topics in English, Spanish and Ukrainian (`…_UK_v1.pdf`) | |

After changing anything in `tools/`, run `npm run build` (needs Python 3, no packages).
`npm run build:pdf` rebuilds every topic's PDFs. `python3 tools/build_pdf.py v1 a-13` rebuilds just one topic, in each of its languages.

## Ukrainian

All 26 topics, in both categories, are also in Ukrainian: study text, figures, questions, section recaps, the glossary (Spanish → Ukrainian) and the PDFs. Choose Українська from the language menu on any page; the choice is kept for every page.

- Each topic folder has a `uk.py`. `UK.meta(...)` holds the titles and intro, `Q(id, question, [correct, wrong, wrong], why)` the questions, and `TAG(tag, name, [recaps], trap)` the section recaps. Every other text is `X("key", "…")`, where the key is a short hash of the English text.
- An A1/A2 topic builds on the B topic with the same number, so its `uk.py` uses that B file as a base (`UK.use(B08)`) and holds only its own questions, recaps and the texts that differ. A text the two pages share is translated once, in the B file, and a correction there reaches both pages.
- Figures are the English drawing with each label swapped. Where a label must read differently in one figure, use `X("figure_name:English label", "…")`.
- Text that is the same in English and Spanish (numbers, sign codes, MIN/MAX) needs no entry. It gets Ukrainian units and number format only (km/h → км/год, 1.5 → 1,5, 3,500 → 3 500), and drawings are never touched.
- `python3 tools/i18n.py todo b-05` lists what is left to translate in a topic, with the Spanish shown next to each figure's labels. `python3 tools/i18n.py check` reports missing, unused and unknown entries for every translated topic.
- When you change an English text, its key changes. Until the new text is translated, the page and the PDF show it in English and the build prints a warning. `check` then lists the old entry as unused.
- Spanish exam terms stay in Spanish and in *italics*, as in the English text.
- A new topic without a `uk.py` offers only English and Spanish in its language menu. If Українська was chosen, the page shows in English with a note saying it is not translated yet (`NOT_HERE` in `js/shared.js`), and the main screen marks its category as English and Spanish only. To translate it, add a `uk.py` to its folder and the Ukrainian title to `tools/catalog.py`, then run the build.

## Accounts

With `npm start`, the study materials are for signed-in users only, except Topic 1 of each category (`b-01`, `a-01`), which anyone can open as a demo. The materials are the topic pages, their question banks (`js/topics/`) and the PDFs.

- **Opening a topic while signed out:** the sign-in page opens and then brings you back to the topic.
- **A topic's script or a PDF while signed out:** the server answers `401`.
- **Always open:** the main screen and the account pages. For a guest, the topic list says that Topic 1 is open and that the other topics need a sign-in.
- **With payments on** (see [Payments](#payments)), a category that has a price also needs a purchase. Opening one of its topics without it leads to the account page to unlock it; a script or PDF answers `403`.
- **Where the rule lives:** `privateCategory` in `server/static.js`, and `hasAccess` in `server/billing.js`.
- **Opening the files straight from disk (`file://`):** there is no server, so there is no check.
- **Screenshots:** no web page can block screenshots, screen recording or a phone camera. Instead, on a topic that needs an account, the signed-in person's email and the date are laid faintly over the window (`paintMark` in `js/shared.js`), so a screenshot, recording or printout that gets passed around shows whose account it came from. It only discourages sharing: the PDFs carry no mark, and anyone can remove it with the browser's developer tools or reader view.

Anyone can create an account: name, surname, email and a password typed twice, or **Continue with Google**. Signed in, every answer is saved in the browser as before and also in the account, so the same progress is there on every device where you sign in. Progress made before signing in is not lost: the first time you sign in on a browser, its progress and the account's are combined question by question, keeping the most recent answer to each, as Import does.

### How passwords and sign-ins are kept safe

- **Passwords are never stored**, not even encrypted (anything encrypted can be decrypted by whoever gets the key). Each one goes through **Argon2id**, a deliberately slow one-way function, with its own random salt (OWASP's settings: 19 MiB, 2 passes). Only the result is stored, and it can only be checked against a password someone types. It is Node's own `crypto.argon2`, no package.
- **Password rules:** 12 to 128 characters, with no "one capital and one symbol" rules. Passwords that attackers try first are refused: common words and keyboard rows with a few digits (`Password2024!`, `qwertyuiop12`), runs (`123456789012`), and the person's own name or email.
- **Sign-in:** a wrong password and an unknown email get the same answer, after the same time, so nobody can find out which emails have an account. After 5 failures for one email from one address, that pair waits 15 minutes; one address may fail 50 times an hour and create 20 accounts an hour.
- **Sessions:** a random token in an `HttpOnly` cookie that page scripts cannot read (`__Host-`, `Secure` over https). The database keeps only the token's SHA-256. A session lasts 30 days from the last visit; signing out ends it on the server.
- **Requests that change anything** must come from this site's own pages, as JSON, so another site cannot act for a signed-in visitor. Pages are served with a strict Content-Security-Policy.
- **Google:** the code flow with PKCE, all on the server. The ID token's signature is checked against Google's published keys, and accounts are matched on Google's permanent id, not on the email. If an email-and-password account with the same address exists but its address was never verified, Google sign-in takes it over: its password and sessions are removed, because whoever registered the address first might not own it.

### Setting up Google sign-in

1. In [Google Cloud Console](https://console.cloud.google.com/), create a project, then **APIs & Services > OAuth consent screen**: user type *External*, scopes `openid`, `email` and `profile` only (these need no review by Google), with the app name, a support email, the home page and a privacy policy link.
2. **Credentials > Create credentials > OAuth client ID > Web application.** Authorised redirect URIs: `http://localhost:5173/api/auth/google/callback`, and the same path on the public address, `https://<your domain>/api/auth/google/callback`.
3. Copy `.env.example` to `.env` and fill in `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`. Restart `npm start`; it says "Google sign-in is on", and the sign-in pages show the Google button.
4. While the consent screen is in *Testing*, only the test users listed there can sign in. Publish it (*In production*) before opening the site to everyone.

### Running it for everyone

GitHub Pages cannot run `server.js`, so accounts need a Node host (Fly.io, Render, Railway, a small VPS…) with https and a persistent disk for the database. Set, in that host's environment or in `.env`: `NODE_ENV=production`, `PUBLIC_URL=https://<your domain>`, `SESSION_SECRET` (32+ random characters), `HOST=0.0.0.0`, `DB_PATH` on the persistent disk, `TRUST_PROXY` (the header with the visitor's address, e.g. `fly-client-ip`), and the two Google values. The server refuses to start in production without https or a session secret. Back up the database file. The GitHub Pages copy is a demo with no accounts. It holds only the main screen and Topic 1 of each category, and lists the other topics as account-only. If you set the repo variable `FULL_SITE_URL` (an https:// address), the demo also links to the full site.

Two workflows deploy the parts separately: `.github/workflows/deploy-pages.yml` publishes that demo to GitHub Pages when `index.html`, `css/`, `js/`, `topics/` or `tools/` change, and `.github/workflows/deploy-server.yml` tests and deploys the server to Fly.io (`Dockerfile`, `fly.toml`, database on the `dgt_data` volume) when `server/`, `server.js`, `package.json` or `test/` change. Setup steps are at the top of the server workflow. The Fly app also serves the pages, so accounts work there; the Pages copy cannot reach the server, because the pages call it on their own address only.

Not done yet: confirming email addresses, "forgot my password", changing the password or email, and deleting an account. These need a way to send email.

## Payments

**Off unless `PAYMENTS=on`.** Off, the Stripe settings are ignored even when they are set, Stripe is never called, the account page shows no prices, and every topic but Topic 1 opens with a sign-in. The code, the `purchases` table and any purchases already recorded stay as they are, so payments can be switched on again later. The server's start-up log says which way it is.

When it is on, each licence category is sold separately, with **one payment** (no subscription). The purchase opens all of that category's topics for `ACCESS_DAYS` (365 by default), and buying again before the end adds the same time on top. Topic 1 of each category stays free. Prices include VAT, and [Stripe Tax](https://docs.stripe.com/tax.md) works out the VAT for the buyer's country.

- **Buying:** the account page lists each paid category with its price and the date its access ends. **Unlock** opens Stripe's hosted Checkout page; the site never sees card details. The payment methods offered are the ones switched on in the Stripe Dashboard, since the code doesn't list any.
- **Access is given** when Stripe confirms the payment, by whichever comes first: the webhook (`POST /api/stripe/webhook`, signature checked), or the account page when Stripe sends the buyer back (`POST /api/billing/confirm`, which asks Stripe about that Checkout Session). Each payment is recorded once in the `purchases` table, however often it is reported. Bank debits that pay days later open access only when `checkout.session.async_payment_succeeded` arrives.
- **Taken away:** by a full refund, and while a dispute (chargeback) is open; a dispute that is won gives the access back. A partial refund keeps it.
- **Code:** `server/billing.js` (routes, access rule, fulfilment), `server/stripe.js` (the Stripe API over `fetch`, pinned to API version `2026-11-18.endive`, and the webhook signature check), `test/billing.test.js`.

### Setting up Stripe

Do all of it first in a [sandbox](https://docs.stripe.com/sandboxes.md) (a separate test environment in your Stripe account), then again in live mode: products, prices, tax settings, keys and webhooks are separate there.

1. **Tax** (Dashboard > Tax): under **Settings**, the business's head-office address, and default tax behaviour *Inclusive*. Under **Locations**, add a registration for each place where you are registered to collect VAT (Spain, and any other your tax adviser names). **Without a registration Stripe collects no VAT, and says nothing.** Stripe records registrations, but it does not register you with the tax office.
2. **Products** (Dashboard > Product catalogue): one per category, e.g. "Category B pass" and "Category A1/A2 pass". Set each one's **tax code**. Stripe's closest codes for this kind of product are `txcd_20060358` *On demand Online Courses – written material content (viewable or viewable and downloadable)* and `txcd_20060058` *Training Services – Self-study Web-based*. Pick with your tax adviser; the [tax code list](https://docs.stripe.com/tax/tax-codes.md) has the details. Give each product a **one-time** price in EUR with *Include tax in price: Yes*, and copy its `price_…` id.
3. **API key** (Developers > API keys > Create restricted key): *Checkout Sessions: Write* and *Prices: Read*. If a checkout fails with a permission error, the server log quotes Stripe's message, which names the missing permission. Use a restricted key rather than the secret key: if it leaks, it can do far less.
4. **Webhook** (Developers > Webhooks > Add destination): URL `https://<your domain>/api/stripe/webhook`, events `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `checkout.session.async_payment_failed`, `charge.refunded`, `charge.dispute.created`, `charge.dispute.closed`. Copy its signing secret (`whsec_…`).
5. **Settings:** `PAYMENTS=on`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `STRIPE_PRICE_B`, `STRIPE_PRICE_A` and optionally `ACCESS_DAYS`. The price settings hold Stripe price ids (`price_…`), not amounts: the amount lives on the price in Stripe. Locally they go in `.env`. For Fly, put them in the GitHub repo (Settings > Secrets and variables > Actions): `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET` as **secrets**; `PAYMENTS`, the prices and `ACCESS_DAYS` as **variables**. `deploy-server.yml` checks them and hands them to Fly on each deploy; run it by hand after changing them. Unless `PAYMENTS` is `on`, the deploy sets payments off on Fly and sends nothing else. The server refuses a live key unless `NODE_ENV=production`, and it logs a warning when a price is not tax-inclusive.
6. **Receipts:** Dashboard > Settings > Customer emails > *Successful payments*, so buyers get Stripe's receipt.

**Trying it locally:** with sandbox values in `.env`, `npm start`, sign in, open the account page and pay with the test card `4242 4242 4242 4242` (any future date, any CVC). Stripe's webhook can't reach `localhost`, but the account page confirms the payment when Stripe sends you back, so access opens anyway. To receive webhooks locally too, run `stripe listen --forward-to localhost:5173/api/stripe/webhook` with the [Stripe CLI](https://docs.stripe.com/stripe-cli.md) and use the `whsec_…` it prints.

**Before taking real money:** check that test purchases show VAT in the Dashboard (a payment's tax details, or Tax > Transactions). Then decide, with your adviser, how the checkout handles the EU's 14-day right of withdrawal: for digital content that starts straight away, the buyer must expressly agree to that and acknowledge losing the right. Stripe Checkout can add terms acceptance and custom text for this. Nothing is written for it yet.

## Where progress is stored

Progress is saved in the browser's `localStorage` after every answer: one key per topic (such as `dgt-progress-b-01`) and `dgt-prefs` for language and theme. Close the tab, come back weeks later, and it is still there. The indicator at the top of each page shows a green dot and "Progress saved in this browser". If the browser blocks storage (some private windows, or site data turned off), the dot turns orange and the indicator says so: the page still works, but its progress is gone once you close it.

That storage belongs to one browser and one address: `localhost:5173`, `127.0.0.1:5173`, `file://` and a web host each have their own, and clearing the browser's site data deletes it. Export now and then to keep a backup, or sign in: then the account keeps a copy too (`progress` table of `data/app.db`, one row per topic), the indicator says "Progress saved to your account", and for each topic the copy that changed last wins. Signing out leaves the browser's copy in place. If someone else then signs in on that browser, their account's progress replaces it, so one person's progress never ends up in another's account. Tabs of the same address share it, so an answer or an import in one tab shows up in the others straight away.

Progress saved before topics existed (the browser key `dgt-topic1-v1`) becomes Topic 1 of category B automatically. Earlier versions also saved progress to `progress/progress.json` when run with `npm start`. That file is no longer read or written. It has the same format as an export, so if it holds progress you want, load it with **Import progress**, then delete the `progress/` folder.

### Moving progress to another device

At the bottom of the main screen, under **Back up or move your progress**:

1. Click **Export progress**. A file named like `dgt-progress-2026-11-13.json` is downloaded. It holds every topic.
2. Copy the file to the other device or browser (USB stick, cloud drive, email to yourself).
3. There, open the main screen, click **Import progress** and pick the file.

The imported progress is saved to that browser's `localStorage` at once, and the main screen shows it without reloading; topic pages open in other tabs update too. Importing merges the file with whatever is already there, topic by topic. Files exported before topics existed still import, into Topic 1 of category B. Nothing is thrown away. For each question the most recently answered record is kept, and the test histories are combined. You can move back and forth between devices this way. Language and theme stay as each device has them.

### Inside a Claude artifact

`js/shared.js` and `js/app.js` also look for `window.claude`. That object exists only when the pages run as a Claude artifact, where progress is saved to the account and a button asks Claude for new questions. Locally it is absent and those two features switch themselves off.

## Adding topics

- **Name a topic** before it's written: add its title to `titles` for that category in `tools/catalog.py`, then run `npm run build`.
- **Write a topic:** both categories are complete, so a new topic means a new entry in `tools/catalog.py` (a new category or topic number). Copy a topic folder, for example `tools/topics/a07/`, to a new folder and replace its content, figures, questions and titles. Then add it to `BUILT` in `tools/topics/__init__.py` (topic id → folder, as in `"a-07": "a07"`), give it a title in `tools/catalog.py`, and run `npm run build`. Its page is built to `topics/<topic id>.html`, the main screen links to it automatically, and its progress is saved under the same id. Question ids must be unique within the topic and must not start with `ai`. The build checks this.

## Content

The text is original, written from Spanish traffic law (sources are listed at the end of each page) and checked in November 2026. Topic 2 follows the section order of the course's Topic 2 (*Uso de las vías*). Its wording and diagrams are original, and it includes the Reglamento General de Circulación reform in force since 1 October 2026: motorcycles on the hard shoulder in traffic jams, the emergency corridor, and snow on motorways. Topic 3 follows the course's Topic 3 (*La velocidad*) the same way and adds the new rule for overtaking cyclists out of town (at least 20 km/h below the limit); it notes that the travesía limit can only be lowered since 2021 and that the extra 20 km/h for overtaking ended in March 2022. Topic 4 follows the course's Topic 4 (*La prioridad*) and adds the reform's new pedestrian priority on single-level shared streets, the definition of vulnerable road users, and the police order to stop with a forward red light (July 2025). Topic 5 follows the course's Topic 5 (*Las maniobras*), including the 2026 overtaking rules and the connected V-16 warning light. Topic 6 follows the course's Topic 6 (*Transporte de personas y mercancías*), including the seat-belt exemptions removed in October 2026. Topic 7 follows the course's Topic 7 (*Las luces*). Topic 8 follows the course's Topic 8 (*Las señales*), using the official sign catalogue in force since 1 July 2025 (RD 465/2025). Its sign drawings are simplified versions made for this site and live in `tools/topics/b08/signs.py`. Topic 9 follows the course's Topic 9 (*Documentación*) and adds the compulsory insurance for e-scooters (VMP) in force since January 2026; it gives the legal 7-day deadline for the accident report form where the course says 15 days. Topic 10 follows the course's Topic 10 (*Los accidentes y sus factores*) and states the October 2026 rules for e-scooters, cyclists and motorcyclists from the decree itself (RD 518/2026); its list of driver-assistance systems allowed in the driving test follows the DGT instruction COND 2024/12. Topic 11 follows the course's Topic 11 (*Primeros auxilios*) and adds the Penal Code penalties for failing to help and for leaving the scene; where the course's CPR and bleeding advice is older than the current European Resuscitation Council guidelines, the page keeps the course's answer for the exam and shows the current guidance next to it. Topic 12 follows the course's Topic 12 (*Técnicas de conducción*); it notes that displaying the environmental label is voluntary (DGT), that the labels did not change in 2026, and corrects the course on carbon monoxide (colourless, not black smoke). Topic 13 follows the course's Topic 13 (*Mantenimiento del vehículo y accesorios*); its compulsory-equipment list is checked against annex XII of the Reglamento General de Vehículos, including the vest that motorcycles must carry since 1 October 2026. A1/A2 Topic 1 follows that course's Topic 1 (*Definiciones y conceptos generales*); it shares three figures with B Topic 1 and notes where the course still gives the old quadricycle limits. A1/A2 Topic 2 follows that course's Topic 2 (*Uso de las vías*) from a rider's point of view: helmet intercoms, motorcycles in VAO lanes, and the hard-shoulder rule for motorcycles in jams (RD 518/2026). It notes that since January 2026 a single-occupant car, zero-emission ones included, may use a VAO lane only when the panels allow it, where the course says zero-emission cars always may. A1/A2 Topic 3 follows that course's Topic 3 (*La velocidad*) with the limits for motorcycles, three-wheeled vehicles, quadricycles and mopeds; it adds that three-wheelers treated as motorcycles take the motorcycle limits, and notes that since October 2026 the −10 % trailer rule no longer covers bicycles. A1/A2 Topic 4 follows that course's Topic 4 (*La prioridad*); it shows where motorcycles sit in the narrow-stretch order and adds the police order to stop, single-platform priority and the definition of vulnerable road users, which now includes motorcyclists. A1/A2 Topic 5 follows that course's Topic 5 (*Las maniobras*) with arm signals for riders and the overtaking rules that concern two-wheelers; it notes that since October 2026 there is no longer any exception for overtaking at level crossings or pedestrian crossings, and adds the high-visibility vest that motorcycles must carry. A1/A2 Topic 6 follows that course's Topic 6 (*Transporte de personas y mercancías*); it adds the gloves and closed shoes required since October 2026, shows how far a load may stick out on a motorcycle, and lists the vehicle signs in that course. A1/A2 Topic 7 follows that course's Topic 7 (*Las luces*) with a front-and-rear map of a motorcycle's compulsory and optional lights and how a passenger or load raises the headlight beam. A1/A2 Topic 8 follows that course's Topic 8 (*Las señales*). A sign means the same whatever you ride, so its page takes the sign catalogue from Category B Topic 8 (`tools/topics/a08/content.py` builds on `b08`, so a correction to a sign there reaches both pages) and adds what singles out motorcycles and mopeds: which no-entry signs stop each of them, the advanced stop box and the motorcyclist guidance marks, each with its own figure, and a rider's summary table. Its 120 questions are written from the rider's seat. A1/A2 Topic 9 follows that course's Topic 9 (*Documentación*): it writes the rider's parts itself (the A1, A2 and A licences with a figure of the steps between them and a worked check of which motorcycles fit the A2, the novice plate on a motorcycle, the ITV calendar of motorcycles and mopeds, and what the compulsory insurance pays for a passenger) and takes the rules that are the same for every driver (renewal, duplicates, ITV results, the points and speeding tables, liability) from `b09`. It includes the October 2026 reform: gloves and closed shoes for riders, and a compulsory habitual driver when the owner has no licence. A1/A2 Topic 10 follows that course's Topic 10 (*Los accidentes y sus factores*), written for riders, with its own figures for stopping distance on a motorcycle, guardrail posts and a fallen rider, helmet types, and crossing a low-grip patch upright; the alcohol and drug rules and the testing procedure come from `b10`. A1/A2 Topic 11 follows that course's Topic 11 (*Primeros auxilios*); first aid is the same for every road user, so its page takes the text of B Topic 11 and replaces only what differs on a motorcycle: protecting the scene (the vest every motorcycle must carry since October 2026, the V-16 that is optional), the PAS figure, and a section with a figure on the injured rider's helmet. A1/A2 Topic 12 follows that course's Topic 12 (*Técnicas de conducción*) and is written for this topic only, with figures for mirrors and blind spots on a motorcycle, the line through a bend, emergency braking, group riding and where to carry luggage; the controls figure comes from `b10`. A1/A2 Topic 13 follows that course's Topic 13 (*Mantenimiento del vehículo y accesorios*), written for motorcycles, with figures for the motorcycle's systems, two-stroke and four-stroke engines, checking the oil and looking after the chain; it corrects two slips in the course (two- and four-stroke lubrication swapped in its introduction, and a chain slack of "2–3 mm" where owner's manuals give about 20–30 mm) and adds the vest every motorcycle must carry since October 2026. Check dgt.es before the exam in case a rule has changed.
