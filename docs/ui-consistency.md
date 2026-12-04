# UI consistency

Two parts. **Rules for every app** is the master UI/UX guide for all of Mat's apps (Sift, Quizaroo, Swarm2MQTT and any new one): other repos link here, never copy it. **Sift** below it is how every area of Sift shows its controls.

## Rules for every app

The look and behaviour every app copies, drawn from Sift and Quizaroo. Apps differ in content, never in how things feel. Where these rules are silent, Sift's standards below decide, and the choice gets added here if it should be shared. Windows desktop apps (WinSqueeze, WinTapeRecorder, WinGCal, WinSwitch) also follow their shared `docs/DESIGN.md` for tray dots and cards.

**Keeping this up to date:** any change in any app that adds or alters a shared pattern updates this section in the same piece of work. Each app's AGENTS.md (or working notes) says so.

### Taste

- Task-based and visual. Show it, don't explain it. Minimal text; no explanatory text inside lists.
- One way to do each thing. Push back on settings that paper over a problem; fix the behaviour instead.
- Plain words. No jargon, no internal names, no IDs unless asked for (tucked under Details).
- Mockups before any visual change. One recommendation, not a choice of mockups.
- Every colour, dot or badge must explain itself in one click, and match a label of the same colour.

### Look

- **Themes:** Quizaroo's Glass (dark: navy gradient with soft blue light top left) and Light. Both from the same CSS variables (`--bg`, `--bg-image`, `--glass`, `--glass-border`, `--bar`, `--sheet`, `--accent`, `--text`, `--muted`).
- **Surfaces:** glass cards (translucent white, 1px soft border), corners 14 to 18px, blur behind bars and sheets.
- **Type:** system UI font. Page title large and light (weight 300) with its icon before it.
- **Colour:** pastel tints for things a person picks or acts on (pills, the active sidebar item, badges), each item its own tint. Accent blue (`#4f8ff0`) for choosing, focus and primary buttons. Status colours: green fine, amber needs a look, red not working.
- **Pills:** primary actions are rounded pills in a pastel tint with dark text. Round + button top right for the page's main "new" action.
- **Pictures:** real thing pictures on a white rounded square, never cropped by the row.

### Frame

- **Computer:** sidebar on the left (wordmark, then areas; Settings pinned to the bottom). The active area fills with its own pastel tint.
- **Phone (700px and narrower):** the same areas in a bar fixed at the bottom, icon over label. Up to 4 pinned, the rest under More. The person reorders them by press, hold and drag, exactly as rows. The bar is plain and quiet: dark, slightly see-through with a frosted blur, a faint light line along its top, 22px line icons with small labels, other areas grey. The current area gets a soft accent-blue fill with a thin blue outline and white text, never a pastel block (pastel shouts on a phone bar).
- **Home Screen:** a web app ships a Home Screen icon (iPhone 180px, 192/512 and a maskable one), its name under the icon, and full-screen app mode. Settings has a Home Screen panel (first on an iPhone that hasn't added it): Show me how gives the steps, and once added it says "✓ Opens as an app".
- **Top bar:** page title left; right: status chip(s), 👁 View, ⋯ (rare things only), round +. Sticky, glass once stuck.
- **Parts of a page:** underlined tabs in one row under the top bar (never a second row of tabs, never headings to split a page).
- **Opened things:** back button "‹ <where you came from>" with Esc; swipe sideways on a phone goes back.
- **Settings:** a column of panels, as Quizaroo: each a glass card closed by default, its title with a one-line status beside it (Updates · Version 2.4.1), a small chevron on the left that turns as it opens. Which are open is remembered on the device. One with a problem shows it in red in its status and opens by itself.
- **Updates** show within about two minutes of a release, as a banner with Update now, without a reload: web apps re-check when they come back to the front; installed apps ask every couple of minutes and whenever their page opens.

### Changes and undo

- **Every change** shows a pill at the bottom centre: what happened, **Undo**, and a small doughnut that empties as its time runs out (6 s with an action, 1.6 s without).
- **Ctrl+Z / Ctrl+Y** undo and redo outside text fields, even after the pill has gone.
- **Undo history** (called that): every change recorded field by field (before and after), grouped per action and named after its pill, listed newest first, reachable from Settings too. Clicking an entry steps back to before it (undoing everything after it, in order); clicking an undone one redoes up to it; a "You are here" marker sits between done and undone. Ctrl+Z / Ctrl+Y with nothing left say "Nothing to undo" / "Nothing to redo". Ctrl+R stays the browser's reload.
- **Every press shows.** A pressed button presses in, then pulses and can't be pressed again until its answer comes. After about 4 s a pill says what it's waiting for (a device to answer; a sleeping device: press its button to wake it). The end is always a result or a plain-words failure with what to try, never silence and never a raw library error. Say what really happened, not that it was sent: read back where possible ("2 of 3 done. Hall lamp didn't confirm."). Actions a thing can't do aren't shown.
- **Never confirm, always undo.** No "Are you sure?" dialogs. Something that can't be undone for real (a device leaving a network, an email going out) waits until its doughnut runs out before it happens.
- **Bottom floats stack**, never overlap: selection bar lowest, then the update banner, then pills.

### Choosing several

- **Press and hold** any row or card (about 0.3 to 0.45 s) to choose it: an accent ring and a light accent fill. On a computer, Ctrl/⌘+click too.
- While any are chosen, a tap adds or removes one; Shift+click (or Shift+↑/↓) chooses a run. Esc or ✕ clears.
- **Selection bar** at the bottom centre: ✕ with Esc first, then "n chosen", then the actions, each showing its key (A Archive, D Delete, Ctrl+Enter Done). A button that opens more (Move ▸) opens beside itself in the same bar.
- Holding never starts text selection or the phone's own press-and-hold menu.
- Quick repeated taps on a button (+ and − beside a number, for example) are taps, never the phone's double-tap zoom: buttons, links and fields get `touch-action: manipulation`, so pinch zoom still works.

### Dragging

- **Hold anywhere on a row** to pick it up; with a mouse, cards drag straight away.
- Picked up, it tilts slightly (under 1°) with a springy wobble and a shadow, as if lifted. Put down, it wobbles straight.
- The other rows slide aside, and a **dashed outline** (accent blue, light fill) shows where it will land.
- Several chosen move together. The order becomes "Your order"; dragging in a list sorted another way switches to Your order quietly.
- The same code everywhere a list reorders: never a drag of a view's own.

### Keys

- Keys are shown on buttons as small boxes (hidden on touch screens).
- ↑ / ↓ move between rows, Enter opens, Esc closes or steps back one level, / searches, Shift+Enter goes one step further (quick edit, then full panel).
- Esc closes a panel wherever the focus is, unless a menu is open on top.

### Help

- First-run hints: a small callout with its own ✕, each shown once for good. Settings can show them all again or hide them all.
- No paragraphs of help. If a screen needs explaining, the screen is wrong.
- **Formats stay visible.** A box that needs a format or an example (an address, a port, a range) shows it as a hint under the box that stays while typing, never only as a placeholder: e.g. "Like mqtt://<IP address>:1883". Placeholders only name the box.
- **Reading what's typed** (a time in a title, say): never applied by itself and never takes the focus. The words read are underlined, and a small balloon beside them offers the result ("Set 10:00 – 12:00", Tab or click). Once taken, the balloon offers ✕ Remove from title (Tab) and Reset. Editing the words follows them; deleting them puts things back. Enter still does what it always does.

### Phone specifics

- Buttons the thumb needs live at the bottom (bottom bar, selection bar, pills).
- A list opens to its rows; a tapped thing opens as its own page.
- Swipe a row for its quick actions where the app has them (⋯ More, ✓ Done, Delete).

# Sift

All new Sift UI follows the **standards** below. Where there's no standard yet, copy what most areas already do and add the choice here. This part is also GitHub issue #284; keep the two in sync.

Audited at 1.54.09 (29 September 2026), updated for 1.60.11.

## Standards to follow

Every version that changes something on screen adds a What's new entry with a Show me pointing at it (`app/js/whatsnew.js`, see "What's new" in `docs/working-notes.md`).

**Buttons and menus**
- **+ New [thing]** is a pill at the top left of the page. Scans' "Scan" button is the one exception (it takes a photo), with "From photos" beside it for photos already taken.
- **⋯ menus** hold only rarely used things (Show Archive, Show Bin, import, export, example data). Primary actions never go in one. ⋯ menus open below the top bar and sticky bars and scroll inside if long (1.55.03).
- **Green means open or close** (More, More (full), ✓ Close, a note's ⤢ and its Done), and a green button with a key shows it (hidden on touch screens) (1.55.04, 1.55.14). Shared rule in `app.css` (search `.close-top, .md-full`).
- **Printing** (1.60.96): 🖨 Print… is the last item of a Share menu, under a line (in Advanced's Share sheet, a 🖨 Print… button). It opens the one Print screen (`openPrint` in `print.js`): ‹ Back Esc top left, choices on the left, a live preview on the right (the page that prints), 🖨 Print Ctrl+P under the choices. Every printout has Look (Colour, or Black and white: lines only, no blocks of colour, photos in grey) and Paper (A5, A4, A3, Letter); each kind of thing keeps its own choices on the device. No Print buttons outside Share menus. An area's Share prints what the page shows as a list (only the chosen rows when some are chosen); an opened thing with a printout of its own sets it in `printers` (`share.js`), as a case does (1.60.98). Every Share menu copies as plain text, rich text, WhatsApp and Markdown. Sharing with people is the first item of the Share menu (Day Planner, an open list or project: 👥 Share with someone…), never a pill of its own (1.60.99). Things to print that are pictures (a scan) swap Look for their own tone choice (Colour, Grey, Black and white) with Contrast and Lightness; an opened thing whose words aren't rows sets `sharers` (`share.js`) so the copies share its words (1.61.00). More printouts of one thing go after Print… in the same menu (Batch Book: 🏷 Print labels…, 1.61.01). Every opened thing has the Share pill in its top bar; a thing whose printout is its details uses `printRecord` (`print.js`), as a contact and a contract do (1.61.03). Under Print… every Share menu has 🖼 Share as picture… and 📄 Share as PDF…: the same Print screen (`shareNext` in `print.js`), ending in Share (`printshare.js`), the printout as a file for the share sheet (1.61.08). Printouts with photos pass `photos: true` for the Photo size choice and size pictures by `var(--ps)`.
- **Typing in someone to share with** (1.61.79): the share sheet's email box suggests people you've shared with before or who share with you (not you, not already on it), by `personName`, with the email beside them when two names match. One or two: 👤 chips under the box. More: a `.dd-menu` list under the box, in the sheet's flow (never cut off), narrowed as you type; ↑ ↓ move, Enter picks, Esc closes only the list. Picking fills the box and moves to Share.
- **Adding to a case's references and people** (1.62.37): one box (`factbox.js`), never a picker of contacts on its own. Focused and empty, it lists recent people; typing narrows them (name, text, number) and adds Add "…" as a reference and Add "…" as a new person, the likelier first (a phone number, email or words: person; anything else with a digit: reference). A `.dd-menu` in the page's flow; ↑ ↓ move, Enter adds and keeps the box for the next, Enter on empty or a second Esc is Done. A contact with no name is listed by `contactLabel` (the text or number it was made from), never "(no name)".
- **The picture and file viewer** (`view()` in `attachments.js`, used everywhere a photo or file opens) has round glass buttons: ✕ top right, Share top left (the device's share sheet with the file itself, or Save a copy where files can't be shared), ‹ › at the sides (at the bottom on phones) (1.60.75).
- **Coming back to an area** (1.61.73): Batch Book reopens where it was left on this device (book, tag, Recipes | Batches, the open recipe or batch, scroll), kept in localStorage `sift_batch_place` by `views/recipes.js`. Other areas don't yet.
- **Switching between parts of an area** (Tasks | Projects, Recipes | Batches) is always visible on the page, never in a menu.
- **Filter bars and section tabs** are underlined tabs in one row under the page's top buttons, the shared `.dump-filter-row` / `.dump-filter` (Brain Dump, Tasks, Find Things' life areas, Batch Book's books, Contacts' Recent | Directory | Cases (coloured with an emoji each, as Batch Book's books, 1.60.91), Lists' Lists | Templates, Scans, Contracts, Tidied's areas) (1.58.10, 1.59.01). Never plain-text headings to split a page into parts. Sections a person sets up (Batch Book's books, Tasks' sections) have ⋯ as the last tab, opening a sheet of rows: ⠿ drag, icon, name, colour, × each, then + Add (Tasks: `tasksections.js`, 1.61.59).

**Keys**
- **Shift+Enter** goes one step further: name, then quick edit with its note, then the full panel. Lists and the Day Planner's tasks (not its schedule) have no quick stage and go straight to the panel (1.55.05, 1.58.06, 1.58.09).
- **↑ / ↓** move editing between rows edited in place (Tasks, Day Planner, an open list, a box's things); **Shift+↑ / ↓** select. The blue browsing box is only for cards and grids (1.55.07). Only from the row's own name: never from Add a comment or another field in a row, and not at all in Advanced, where tasks are chosen only from the ⠿ (with text typed it selects to the start or end of the line; Esc clears a choice, 1.60.78).
- **Shift+Alt+↑ / ↓** in a row's name or note moves the row up or down past its neighbour, carrying its sub-rows; a sub-row stays inside its parent ("Already the first sub-task" at the end). Top-level rows cross a project's milestone and person headings, as a drag does, but nothing else (never Advanced's Done heading). The moved row (and its sub-rows) pulses yellow once where it lands (`MOVED` in `flash.js`, the Show me yellow, 1.60.84). The cursor stays in the same field at the same place, and the new order saves as a drag's does, with Undo. Tasks, an open list, a box's things, Advanced and Batch Book's steps (a recipe's or batch's, 1.61.46) through `listkit.js` (`stepRow`, `refocus` for views whose note editor opens on its own); the Day Planner's Tasks in `views/planner.js`. Not from Add a comment (`data-no-move`), not on cards or grids, not in the schedule (its order is the time) (1.60.82).
- **Ticking off** (one tick, or Done / Tick on a selection bar) plays the same animation everywhere: `tickWave` then `fadeFold` in `tickwave.js` (tick springs with a ring, letters hop, light passes, line drawn, then fade and fold if the row is leaving). Tasks, Projects, Day Planner, Lists (1.56.02).
- **Key labels on buttons** use `keys()` from `keys.js` (one box per key). A button showing a key centres its text, icon and keys as boxes (one rule in `app.css`), so they sit in the middle on every platform, Windows included (1.60.02).
- **Esc closes a full panel** (✓ Close Esc) wherever the focus is, unless a sheet or pill menu is open on top (Day Planner 1.60.04).
- **Alt+Enter opens a note full screen** wherever its ⤢ shows Alt Enter, whatever has the focus (a task's name, a button, nothing); the hint shows only where the key does that. A row's name with no panel open: Alt+Enter opens the panel, and no note shows the hint. One rule for every area (`altTarget` in `richtext.js`, 1.60.08).
- **Selection bars**: ✕ (clear, Esc) first, then the count, then the actions; a new selection always shows the bar from its start (1.60.49). A Archive, D (or Delete) Delete, Ctrl+Enter Done or Tick, each key shown on its button. Built into `listkit.js` (1.55.13). A button that opens more (Move ▸, Move to ▸, Status ▸) shares one shaded pill with what it opens while open, and on a narrow bar the bar slides along to show them (1.60.30). A chosen row's sub-rows show chosen too, a lighter shade (`.carried`), and every action on the bar does them as well (1.61.51).
- **Things floating at the bottom** stack, never overlap: the selection bar lowest, then the "new version" banner, then toasts (Undo, Moved, Saved). One set of CSS variables (`--sel-lift`, `--upd-lift` in `app.css`) does it for every area (1.58.12).
- **Remove from Advanced view** (1.62.06): one setting on any Day Planner item, timed or not, with the same words everywhere: the item's ⋯ panel and the Selections bar, in the Day Planner and in Advanced. A removed item shows nowhere in Advanced, so it's added from the Day Planner.
- **Sharing a comment** (1.62.08): Share… in the comment's ⋯ menu (`shareComment` in `comments.js`). Words only, never its files: the share sheet, or copied where there isn't one.
- **Fixed-width pages are centred** on a wide window (a case, View case; 1.62.21), never against the left edge.
- **Two columns on a wide window** (1300px and up, 1.62.21): a task's full panel puts its words in a readable column (`--read`) with details beside them, on the left. One column below that, in the same order.
- **No curves in Advanced's Minimal** (1.62.23): Advanced and View case in Minimal have no rounded corners at all, what floats over them included. One rule at the end of `app.css` (only the press-and-hold splash stays round; the top bar is the whole app's).
- **Cases and Contacts** (1.62.28): two areas, one view (`views/contacts.js`, by its `#main`'s area). Cases is `#/cases`, with no tabs; `#/contacts/cases…` goes there. Contacts has Recent and Directory.
- **Help hints** (1.62.27): `hintHtml(id, html)` in `hints.js`, one id for each hint, for good: a small callout with its own ✕. Settings has Reset and show all, and Hide all. Settings' own explanations are plain text and always show; so is a count or a label a page needs (never `.hint`).
- **View case** (1.60.62, 1.60.63): one task on a screen of its own (`casepage.js`). In Advanced a View case chip sits beside each name (where More was; the full panel is ⋯ or Shift+Enter); a task's full panel (Tasks, Advanced; not the Day Planner, 1.62.17) also has View case. Leaving is only "‹ Back Esc" top left, back to the view it came from; ✓ Mark case done / Reopen case sits under the status, never beside Back. Order: name, note, Add a comment and 📎, status; history (newest first); then the other details (1.60.65). Esc steps out of the comment line first; nothing underneath takes that Esc. It uses Advanced's ticket look (1.60.68): `.adv-status`, `.adv-stat` tiles, `.adv-card` with `.adv-card-h`. Its History is the same timeline as a case (`.ctl`), and each comment has the ⋯ menu (`commentMenu`, 1.62.09). The note is at the top. Files go where they're pasted or dropped: the note (the case), a comment, or Add a comment (a new comment) (1.62.10).
- **Logging something** (a contact's Log, a case's New entry) is one box (`.log-box`): kind and who contacted whom, then what happened, then files waiting to go on it, then When with Now, 📎 Attach and Log it on the right; on a phone each is a row of its own. Files belong to the entry (an `interactions` or `case_notes` record), shown under it in the Timeline (1.60.88). Nothing else sits right under the box: a case's + Task for this case is bottom left, as a contact's + Task with this contact. A case's kinds end with ✎ Note (a plain note, no one contacted); there is no separate Add note. When follows the clock until it's changed by hand (Now puts it back). Each saved entry has a faint ✎ that opens it in place: When, kind, words, Save Enter, Cancel Esc, Delete (1.60.85).
- **Correcting read text** (Scans' Text on it, 1.61.95): a small ✎ Edit link beside the heading (next to Copy) turns the text into a box in place, with Cancel Esc and Save Ctrl+Enter bottom right (Enter is a new line); Put back what was read, bottom left, shows once it has been corrected.
- **A case's page** (Contacts and Cases, 1.60.92): no area header while a contact or case is open; top row "‹ Cases Esc" left, Share and ⋯ right (⋯: add a task, archive, delete; references and people are changed with their own ✎ Edit chip, not from ⋯). Every control on it is one size (`.kc-btn`: 44px high, 14px corners, glass; round ones 44px circles). A hero card with the status colour down its left edge (as a project's colour): "📁 Case · opened ..." above the name as a heading, the summary under it (both edited in place), a big status pill that opens Open / Waiting / Closed (no status pills anywhere else), three figures (days open, entries, since last), then the references (tap copies) and people as chips with ✎ Edit. Then New entry, the one raised card: kinds as big emoji tiles, Received | Sent, what happened (Ctrl+Enter logs), and one bar: When (Now, following the clock; tap to pick a date; ↺ back to now), 📷, 📎, Log it. Then Photos and documents as big square tiles with + first, then the Timeline (a rail with each event's emoji in a circle, lined up, ringed blue for received and amber for sent, each event a callout starting with its date, month bars), then + Task, Archive, Delete. Entries read "Letter received", "Call made" and so on.
- **Files on a record** use `attachments.js` everywhere (thumbnails, 📎 Attach, drop, the shared viewer). A case has them under Files, above its Timeline, each also shown in the Timeline when it was attached (1.60.85).
- **Pasting and dropping files** (1.61.97): mark the element a file should go on with `data-attach="<collection>:<id>"` (or `data-attach="new"` for something not saved yet, which gets an `attach-files` event: a comment or log entry being written), and `watchAttach(root, done)` redraws. The innermost marked element round the field being typed in (Ctrl+V, Paste) or under the pointer (a drop) wins, and one blue dashed box (`.drop-box`) goes round it while dragging; a row and its open panel next to it with the same mark are boxed as one. `data-attach-only="image"` takes photos only (Batch Book); `data-attach-show` lights up the button that does the same (a case's + Add). Words on the clipboard always paste as words. Every new place that holds files gets marked. A note's toolbar has 📎 in its own section just left of ↗ Make, shown only where files can go (`chooseInto`).
- **Esc on an opened page**: the first Esc leaves the field (keeping what's typed; an Add items box adds it), the next goes back. The back button shows Esc when nothing is being typed (1.55.15).

- **Full-screen screens** (the Print screen, Batch Book's Follow along) have "‹ Back Esc" top left and are pages of their own (everything else hidden while open, so nothing underneath scrolls or catches taps; closing returns to the same place, 1.61.15), the area's header included; Esc or Back leaves (1.61.12). Follow along's steps are ticked off with a green ✓ Done, next pill at the bottom right of the step in the middle (Enter), which shows a small green ✓ beside the step's number and rolls on (1.61.16); ↺ Not done takes it back (1.61.15). Its tabs are whole pills (tap anywhere on one) and drag as a whole, sideways only, the others making way round a dotted gap like Tasks; touch holds a moment first so a swipe still scrolls (side by side the recipe's title drags the same way, 1.61.18): side by side shows the first tabs; ✕ on a tab has Undo (1.61.16). The list's ▶ Cooking (n) pill, back to Follow along, is green like ▶ Follow along (1.61.23). ⏱ Start the clock sits in the space above the first step until tapped; then "⏱ Started 18:42 · 25 min" shows at the right of the recipe's title (on phones, where the button was), and All done's time is from then (1.61.26). Ticking the last step adds an All done card below the steps (1.61.24, its own card, not inside the step): a report of label | value | control rows (Time taken as text with ✎, a switch to save it on the recipe; New batch switch, recipes only; Photos with 📷 Add and a 📖 recipe | 🧪 batch choice when there's a batch), and a footer saying what Finish will do beside the green ✓ Finish. Nothing is saved before ✓ Finish (this one and its timers go; Undo takes back everything it saved). Cards that gather choices commit on one button, and switches (`.fa-switch`) are used for yes/no choices there. Ending one (✓ Finished cooking) never asks: Undo in the message brings it back (1.61.14).
- **Cards' ⋯ menus** open over everything on the page, sticky bars included (1.61.14). Batch Book's cards keep only ☆ and ⋯ under them; ▶ Follow along and 🧪 Make lead the ⋯ menu (1.61.14).
- **Timers** (`timers.js`, 1.61.12) are pills: the time big, the name small under it, ⏸ / ▶ beside it, 🔕 once a countdown has rung (red, pulsing, beeping, and counting how long it has been over: "0:00 (+2:35)", 1.61.19), which silences it and leaves it there, then ✕ removes it with Undo (1.61.21); tapping the time lights the whole pill and opens a list under it: a summary (the time big, name · recipe, or Step 3 · recipe with a small Go to step 3 › link for timers started from a step, opening Follow along at that step, 1.61.34, "Set for 10 min at 18:42", 1.61.27), one Change time box (1.61.34) holding four tiles −5, −1, +1, +5 min (they keep it open; 1.61.25) with the net change top right, then once changed a full-width "↺ Revert to 5:00" counting down the time it would show unchanged (1.61.28) and ↻ Restart (first length again from now) beside ⏲ Set to… (the New timer wheel, titled Set Simmer to, for exactly how long is left, 1.61.36); Revert and Restart both put Undo in the message, then ▶ Follow recipe, ➜ Move to another recipe (Follow along with two or more open, the others listed under it, 1.61.22), ☑ Choose several, Rename timer, Remove timer with Undo, never a confirm (1.61.13, 1.61.21). A finished timer stays red while its menu is open. It beeps only on the device that started it and on devices that had Follow along open since; with Sift in the background, for one minute (1.61.35). Sift's sound mixes with other apps' music ('ambient'); only a beep takes over ('playback', 1.61.39). Press and hold a timer to choose several: the same selection bar as lists (✕ Esc, count, All, ±5 / ±1 min, Pause, Carry on, Remove), above Follow along too. A step's Start timer starts one timer per step; tapping again flashes the one going. They sit in Follow along's top bar and, on every other page, stacked at the bottom right above the bar of areas (`#timer-dock`), lifting with the selection bar and the update banner like toasts.
**Rows, cards and pages**
- **Filter rows and the arrow keys**: every filter row (the underlined `dump-filter` tabs, or segmented tabs at a page's top) goes in `bars` in `browse.js`'s table, so ↓ stops on it between the search box and the items, as in Brain Dump. Rows edited in place go in `rows`, so Esc out of one leaves it highlighted (1.61.04). Where the add line sits right under the filter row (Tasks' New task under its section tabs), ↑ from the add line goes up to the row with a yellow flash, and ↓ from the row goes back into the add line (`newLine`, `belowBars`, 1.61.72).
- **Choosing several cards**: things shown as cards or boxes (Find Things' boxes, Brain Dump notes, Batch Book recipes, Contacts, the Lists page's lists and templates (1.60.00)) can be chosen by pressing and holding one, which brings up the selection bar, as in Batch Book; while any are chosen, a tap adds or removes one (Shift+tap: a run). Shift+arrows select while browsing. Esc or the bar's ✕ clears. Holding never starts text selection, and a chosen card shows the same accent ring everywhere (1.58.14). Built into `listkit.js` (`holdSelect`) and `browse.js` (1.56.00, 1.57.00).
- **Cards have no ⠿** when nothing is typed in them (Batch Book's recipes, Lists' cards, Contacts and Cases, Directory's categories (1.61.76), Find Things' boxes; listkit `tiles`, 1.61.64): press and hold chooses a card (blue ring) and, with the finger still down, moving on drags it; a chosen card drags from anywhere on it (several chosen move together). With a mouse, any card drags straight away, a click opens it, and press and hold or Ctrl/⌘+click chooses. The browser's own drag of a card's link or picture and its press-and-hold menu are off (iPad). Brain Dump notes work the same (1.61.77), the kind pill in the ⠿'s old place; their text is edited by clicking it, so a press there still drags.
- **Opening a card** zooms: the card grows into the opened page, and going back shrinks the page into its card (`zoom.js`: Find Things' boxes, the Lists page's lists, templates and shared lists, 1.60.00).
- **Managing categories, areas and groups** (Brain Dump's types, Find Things' life areas and groups) always uses the one manager sheet (`openManager` in `typesheet.js`): a pull-up list to add, rename, drag to reorder and remove, opened by the ⋯ at the end of the filter bar. No small pop-up menus for this. Removing one with things in it asks first and says what goes to the Bin with it (1.56.00, 1.57.03). Two levels (Find Things: life areas with their groups) are one sheet with the inner level indented, a short hint at the top, and the Tasks way of moving rows: hold and drag, drop onto a row, Tab / Shift+Tab, ⠿ to choose several (1.58.00).
- **Swiping sideways on an opened thing** (a project, list, box, contact, case, recipe, batch, scan or contract) goes back, either way, as its ‹ button does: a box goes back to the boxes, a project to Projects and then Tasks. Built once in `app.js` (`installSwipe`, any visible `#main button.back`); Tasks does it for projects through ← / → (1.57.05).
- **Adding to an opened thing** (a project's tasks, an open list, a box's contents): the add box is at the top, above what's in it, as Tasks. In a box it is one line in line with the things, with a faint cube where theirs are (no lined paper, no rounded box); in Tasks and Lists it follows 👁 Layout (a rounded box with Add Enter when lined paper is off). ↓ from it goes to the first row (1.57.06, 1.57.07).
- **A long opened thing keeps its top in view** as it scrolls: an open list's head and ticks bar, a box's back and search bar and its whole lid (label, where it lives, notes, photo), a project's head and progress, each with a glass backing once stuck (1.57.09, 1.58.02). A field that is usually empty (a box's Notes) shows as a small + Add pill until it has something.
- **Editing a row**: click anywhere on its line to start, anywhere outside to stop.
- **Sideways rows** (filter bars, tabs, pill rows) scroll with the mouse wheel; at the end the page scrolls. Built once (`installWheelRows` in `app.js`) (1.55.02). They keep where they were scrolled to when their page is drawn again, and the chosen tab is brought into view; a new sideways row joins `SIDEWAYS_ROWS` in `app.js` (`installRowKeep`) (1.60.90).
- **Search boxes** share one style with a ✕ to clear (1.55.11). Tasks, Projects, Lists and the Day Planner have none on purpose: the top bar search covers them.
- **Sticky top**: on an area's main page, the whole top (+ New pills, 👁, ⋯, search, filter bar) stays in view while scrolling, with a glass background once stuck (Batch Book, Find Things 1.58.01, Tasks, Projects and Contacts 1.58.03). Brain Dump keeps its New note box scrolling away and pins its search and types. A sticky bar's gap above it (`--stick-pad`) is always there, pulled up by as much, so only the glass changes when it sticks: nothing moves (1.61.06). A new sticky bar joins that rule in app.css and watches for sticking with its top plus its top padding.
- **Details tables** (a list shown like a file explorer's details view: Contacts and Cases' Cases, 1.60.94) use `detailtable.js`: drag a heading's right edge to resize (double-click: back to normal), click a heading to sort (again: the other way, dates newest first), and its ▾ sorts and filters like a spreadsheet (ticked values, Contains…, or a period for dates). Widths, sort and filters are a synced view choice (`choiceOf` / `setChoice` in `viewcog.js`), and a ✕ Clear filters pill shows on the filter bar while any are on. On phones the table scrolls sideways inside its box.
- **Sorting cards** is in 👁, a Sort choice above the rest, with Your order (dragging) first; dragging in a list sorted another way switches it to Your order quietly (Batch Book's recipes, per book, 1.61.11).
- **A task's notes toolbar** is one square bar joined to the top of its notes box, buttons side by side (every style; full screen keeps its own bar).
- **Styles** (skins) for pages of rows: a Style choice at the top of 👁, a tile per style with a small picture of its look (`SKINS` in `viewcog.js`; Tasks and its projects, Lists, Brain Dump, and the Day Planner's Advanced, whose choice View case follows, 1.62.12). A style's own options (LAYOUTS entries with `skin`) show under the tiles only while it's picked; a style can set Layout switches itself (`forces`, hidden while it's picked) and be offered in some areas only (`areas`). Spacing stays separate and works with every style. Alternate shading is Lined paper's own (1.61.52). Minimal shows each row's ⠿ all the time, flat compact pills and a compact task panel with lines in place of boxes, and line drawings for a row's marks (`mark()` in `views/tasks.js`) (1.61.54). Minimal is in Lists too (1.61.71); the joined notes toolbar covers list items' notes as well. Brain Dump has Cards and Minimal (1.61.78); in Cards the notes in a row are as tall as the tallest, Archive and ⋯ along the bottom (1.61.88): Minimal there is a grid of equal square-edged notes drawn like small Notepad windows (1.61.85: kind as the open tab; with Multicolour the tab is underlined in the note's colour and the note lightly tinted with it, 1.61.86; Archive and ⋯ in a bottom bar), 4 across on a computer, 3 on an iPad, 2 on a phone, Compact one more and Loose one fewer (1.61.81); a long note fades at the bottom of its box, and a note opens straight to full screen to edit (1.61.84; richText `full`; Esc or a click beside it finishes it, 1.61.89).
- **A list with more than one way to show it** (Cases: Details or Cards) has a "Show cases as" choice in 👁 in place of Spacing (1.60.94).
- **👁 Spacing on card grids** changes the cards' size: Tight is small cards (more on screen), Loose is big ones showing more of each (Find Things' boxes 1.58.01). Batch Book's cards: Tight is the picture and name only, smaller; Medium has the description but no tags or Made line; Loose shows everything; Make, ★ and ⋯ stay in every spacing (1.60.97).
- **Cards with a photo** keep one shape: the photo is cropped to its frame (square on recipe cards, 4:3 on scans) and never sets the card's height (1.55.17).
- **A thing's colour** shows the project way wherever it has one: a 4px coloured edge on its card and page head, and its progress bar in its colour, whatever the Look. Built on `--c` (1.55.08).
- **Dragging rows** is `listkit.js` + `sortable.js` everywhere rows are reordered (Tasks, Lists, Advanced day tasks, Batch Book's steps with the ⠿ at the left of the step's number, 1.61.46): hold anywhere on a row to lift it, the tilt and wobble, rows sliding aside, and the dashed outline (`.drop-slot`) where it will land, in every list whether or not rows can be dropped onto each other (1.60.57). Never a drag of a view's own.
- **Rows in a sheet of things to act on** (the Day Planner's ↓ Bring items in, every tab, 1.61.99): one compact row each, the name with its icons and notes running on after it (two lines at most; a tap shows it all), short buttons on the right that never wrap (one primary word such as Claim or Bring, then ✓, the Archive icon, Skip, 🗑); dates belong in the sheet's heading, not on the buttons or rows. Groups that can be long (each project in From Tasks) are panels closed until tapped, with their count in the title.
- **Rows of things inside an opened thing** (a recipe's batches) are the same rows as their own list (Batch Book's Batches): ⠿ to choose several, the same selection bar, and a red Delete pill (white words, as a swiped row's Delete) always at the right end of each row, Undo in the message (1.61.09, 1.61.10). The row is one glass box with its ⠿ inside on the left, as a task's in Tasks.
- **Deleting something with a linked copy** (a task and its Day Planner copies) asks Delete everywhere, Only in [where you are] or Cancel, wherever the delete is made (⋯, panel, Selections bar, swipe, emptied name). Taking a task out of a project shared with someone (delete everywhere, Make unique, Move, don't copy) always gets a second red sheet with Cancel focused (1.60.57).
- **Putting something into a project** (Move, 📁 Project pill, Brain Dump conversion, any picker) lists projects shared with you too, with 👥.
- **Who does a task**: a task's owner (👤 name, shared projects only) and Waiting on (⏳ name) are pills on the task's own line, in every spacing including tight, never squeezed out; nothing shows when nobody is set. Built once in `row()` in `views/tasks.js`, so every list of tasks (Now, Next, Later, All, Done, a project's page) has them (1.60.43). A shared project filters by person with the standard underlined filter bar under its name (Everyone, Mine, each person's, Nobody's), and its order and grouping are in the 👁 menu as "This project" buttons, like Look (1.60.45). In its quick edit the 👤 Who pill takes Energy's place, and its Selections bar has Assign to…, opening the people as a small list above the button, as Move ▸ Project… does (`.list-menu`, 1.60.50). Inside any project the bar has no Move ▸: tasks stay in their project, and a misfiled one moves from its panel (1.60.48).

## 1. Page level: areas that list things

What each area shows before anything is opened. "Share (copy)" is the Share pill that copies the page as text; "👥" is sharing with a person.

| | Brain Dump | Tasks > Tasks | Tasks > Projects | Day Planner | Lists | Find Things | Contacts | Scans | Contracts | Batch Book | Tidied |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **New item** | "New note" box at the top of the page, Save button | None: type into the "New task" line | "+ New project" pill top left, beside Tasks \| Projects (on phones, on the row under it) | None: click a ruled line (Schedule), "New task" line (Tasks) | One pill top left for the tab shown: "+ New list" (Lists, Shared with me) or "+ New template" (Templates) (1.59.01) | Three pills top left: "+ New box" (primary, asks which group), "+ New group", "+ New life area" (no per-group tile since 1.58.01) | "+ New contact" pill top left (becomes "+ New case" on Cases); also a capture box with Save | "Scan" pill top left (icon, no "+ New"); "Add from files…" in ⋯ | "+ New contract" pill top left | "+ New recipe" pill top left | None |
| **Switch between parts** | None | Tasks \| Projects: small pills in own glass, top left | Same | None (day ‹ 📅 Today › top left) | Lists \| Templates (\| Shared with me): underlined tabs on their own row, in the sticky top (1.59.01) | None (life areas are its filter bar) | Recent \| Directory \| Cases: underlined tabs on their own row under "+ New contact" (1.58.10) | None | None | Recipes \| Batches: small pills with emoji, on the right next to 👁 (drops to row 2 on phones) | Archive \| Bin: pills in own glass, top left |
| **Filter bar** | Underlined tabs, full width, under search; ⋯ at the end edits types | Underlined tabs (Task Dump, Now, Next, Later, Done, All), same row as Tasks \| Projects | None | None | None | Life areas: underlined tabs like Brain Dump's and Tasks', full width, ⋯ at the end opens the Life areas / groups sheet; ← / → switch them | None (Directory uses category tiles) | Underlined tabs, own row (1.58.10) | Underlined tabs, own row; "All" last (1.58.10) | Underlined tabs per book, coloured underline, ⋯ at the end of the books; a 🏷 Tags dropdown pill at the far right (1.61.05) | Underlined tabs (areas), own row under Archive \| Bin (1.58.10); Day Planner's "Let go, not done" stays a pill |
| **Search** | "Search your notes…", with ✕ | None (intended) | None (intended) | None (intended) | None (intended) | "Find anything… (press /)", full width, own row above everything, with ✕ | "Search contacts…", Recent tab only, under the capture box, with ✕ | "Search scans…" in the header row, with ✕ | "Search contracts…" in the header row, with ✕ | "Search recipes…" in the header row, with ✕ | "Search…" full width, with ✕ |
| **Share (copy)** | Pill, top right on the search row | Pill, top right | Pill, top right | Pill "Share" with 👥 options inside | Pill, top right | Pill, row 2 right | Pill, top right | Pill, top right | Pill, top right | **None** | None |
| **👁 View** | Style (Cards, Minimal; 1.61.78), Look, Spacing | Style (Cards, Lined paper with Show margin and Alternate shading, Minimal; 1.61.52), Layout (5 switches), Spacing | Same as Tasks | Paper, Timeslots, Layout, Nudges, Look, Spacing | Style (Cards, Lined paper with Show margin and Alternate shading, Minimal from 1.61.71), Layout (Highlight), Look (Original, Multicolour), Spacing | Look, Spacing | Look, Spacing (Cases: Show cases as Details or Cards instead, 1.60.94) | Layout (cut to the page's edges, scanned look, read the text, keep every scan on this device; 1.60.79 to 1.60.83), Spacing | Spacing only | Paper, Layout (Lined paper, Show margin), Spacing | None |
| **⋯ page menu** | Show Archive, Show Bin | Show Archive, Show Bin | Show Archive, Show Bin | Reset this week to this page's paper, Reset all pages to today's paper, Clear this day… | Show Archive, Show Bin | Import CSV, Export CSV, Split quantities, Show Archive, Show Bin | New category, Show Archive, Show Bin | Add from files…, Show Archive, Show Bin | Show Archive, Show Bin | Edit books, Import recipes, Add example recipes, Show Archive, Show Bin | None |
| **Pinned** | Yes: ☆ top right of card, "★ Pinned" filter | No | No | No | No | No | Yes: ☆ on contact page, pinned sort first, no filter, no Unpin in selection bar | No | No | Yes: ☆ on card, "★ Pinned" tab | No |
| **Lined paper / box** | Box only | Choice: lined (with or without margin) or box | Cards | Paper styles (always ruled) | Cards | Box only | Box only | Box only | Table (computer), cards (phone) | Cards | Box only |
| **Sticky header** | Search and types only (the New note box scrolls away), glass once stuck | Yes, glass once stuck (1.58.03) | Yes, glass once stuck (1.58.03) | No | No | Yes: the whole top (pills, search, life areas), glass once stuck (1.58.01) | Yes, glass once stuck (1.58.03) | No | No | Yes, glass once stuck | No |

## 2. Page level: an opened thing

| | Project | List | Box (Find Things) | Contact | Scan | Contract | Recipe | Batch |
|---|---|---|---|---|---|---|---|---|
| **Back** | "‹ Projects" pill inside the head box | "‹ Lists" pill inside the head box | "‹ [group name]" in its own bar | "‹ Back" | "‹ Scans" | "‹ Contracts" | "‹ Recipes" | "‹ [recipe]" or "‹ Batches" |
| **Swipe back (phone)** | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| **Top stays in view** | Yes (head and progress, 1.58.02) | Yes (head and ticks bar) | Yes (back and search, then the whole lid, 1.58.02) | No | No | No | No | No |
| **Add box** | New task line at the top | Add items at the top | Add line at the top of the contents, in line with the things, faint cube on its left | n/a | n/a | n/a | Add lines at the end of each part (the paper) | n/a |
| **Opens with a zoom** | No | Yes (1.60.00) | Yes | No | No | No | No | No |
| **Area header still shown** | Yes (Tasks \| Projects, Share, 👁, ⋯) | No | No | No (a contact and a case, 1.60.89) | No | No | No | No |
| **👥 Share with a person** | Button in head, always | Button in head, always ("👥 Share") | None | None | None | None | Only once already shared (else card ⋯) | Only once shared |
| **👁 / ⋯ on the page** | Both (area's) | 👁 only | Neither | Both (area's) | Neither | Neither | 👁 only | 👁 only |
| **Name** | Input in glass head, colour dot | Input in glass head, colour dot | Label and name inputs, colour dot | Input in glass head | Input in glass head | Input in glass head | Textarea on the paper | Textarea on the paper |
| **Archive / Delete** | Bottom: Pause, Mark finished left; "Archive project", "Delete project" right | Bottom: "Archive list", "Delete list" | Bottom: "Archive box", "Delete box" | Bottom: Colour, Archive, Delete | Bottom: → Contract, Archive, Delete | Bottom: Renew or switch…, Archive, Delete | Bottom: "Archive recipe", "Delete recipe" | Bottom: "Delete batch" only (no Archive) |

## 3. Item level

Rows and cards inside an area. "Top right" means on the row's own first line, at the right.

| | Task (Tasks, project page) | Day Planner item | List item | Brain Dump note | Box item (Find Things) | Recipe card | Contact card | Scan / contract |
|---|---|---|---|---|---|---|---|---|
| **Resting** | ⠿ (hover), tick, title, chips, note | ⠿ (text glyph), tick, title, tags, note | ⠿, tick, text, ▾ n/m, note line | Head row (type, time, ☆; no ⠿), text, Archive and ⋯ (→ Task, Plan it, → Find Things are in the ⋯) | Cube grip, name, ×qty, tags | Photo, title, tags, Make, ☆, ⋯ (no ⠿) | Name, about, chips (no ⠿) | Card or table row |
| **Computer hover** | Green **"More"** top right | Green **"More"** top right | Green **"More"** top right | Action row brightens; **⋯ bottom right** | Green **"More"** top right | Card lifts | Background | Background only |
| **Start editing** | Click anywhere on the line | Click anywhere on the line | Click anywhere on the line | Click the body text only | Click anywhere on the line | Open the page | Open the page | Open the page |
| **While editing: More** | "More ⇧Enter" **top right**, then "More (full) ⇧Enter" in the same spot; "✓ Done Ctrl+Enter" beside it | Schedule, as Tasks: "More ⇧Enter" top right, then "More (full) ⇧Enter"; More shows the note to edit and the pills, its own time and note pills hide (1.58.09). Tasks section: "More ⇧Enter" goes straight to the panel (1.58.06). More also shows while typing a new line (1.60.01). ✓ Done in the pill row | "More ⇧Enter" top right, goes straight to the panel (no quick stage, intended); no Done. The hover More opens the panel, it doesn't start editing | No More, no Done: click away or Esc | "More (full)" top right; Quantity pill underneath | n/a | n/a | n/a |
| **Full panel: Close** | **"✓ Close Esc" top right** | **"✓ Close Esc" top right** | "✓ Close" top right | No panel | "✓ Close" top right | n/a (page, ‹ back) | n/a (page) | n/a (page) |
| **Panel footer** | + Sub-task · Archive · Delete | Unallocate time · Let go · → Tasks · Archive · Delete | Archive · Delete (no + Sub-item) | n/a | Colour · Archive · Delete | n/a | n/a | n/a |
| **Shift+Enter** | More (with the note), then full panel; from the note too | Schedule: More (note and pills), then full panel. Tasks section: full panel | Full panel's note | New line | n/a | n/a | n/a | n/a |
| **↑ / ↓ keys** | Move editing row to row; Shift selects | Same | Same (since 1.55.07) | Blue box browses cards | Same as Tasks (since 1.55.07) | Blue box browses cards | Blue box browses cards | Blue box browses cards |
| **Ctrl+Enter** | Tick | Tick | Nothing | Save / finish | Add items (box page) | n/a | n/a | n/a |
| **Phone** | Swipe: ⋯ More, ✓ Done / Delete; hold drags | Swipe: ⋯ More, ✓ Done / Delete; tap arms, tap edits | Swipe: ⋯ More, **✓ Tick** / Delete | No swipe; hold selects | No swipe; ⋯ hidden (a box card: hold selects) | Hold selects, moving on drags | No swipe; hold selects, moving on drags | No swipe |
| **Selection bar** | Indent, Outdent, ↑ ↓, Done Ctrl+Enter, Move ▸, Archive A, Delete D | Done Ctrl+Enter, Let go, Tomorrow, Archive A, Delete D | Indent, Outdent, ↑ ↓, Tick Ctrl+Enter, Untick, Add to template, Cut X, Archive A, Delete D (the lists themselves: Combine lists, Colour…, Archive A, Delete D) | ↑ ↓, Colour…, Move ▸ (→ Tasks, Plan it…, → Find Things…), Pin, Unpin, Archive A, Delete D | Indent, Outdent, ↑ ↓, Move to box…, Colour…, Archive A, Delete D (the boxes themselves: Move to…, Colour…, Archive A, Delete D) | ↑ ↓, Move to ▸, Pin, Unpin, Archive A, Delete D | Colour…, Store, Pin, Archive A, Delete D (no Unpin) | None |
| **Drag** | Hold anywhere | Hold anywhere | Hold anywhere | Hold, or a chosen note from anywhere; mouse: drag (1.61.77) | Hold anywhere (1.58.04) | Hold, or a chosen card from anywhere; mouse: drag (1.61.64) | Recent and Cases as recipes; Directory none | None |
| **Sub-items** | 3 levels | None | 1 level | None | 1 level | n/a | n/a | n/a |

## 4. Main inconsistencies

### Still open

★ marks the ones already raised.

- ★ **Cards**
  - The ⋯ on recipe, contact, scan and contract cards comes in different styles.
  - Brain Dump notes and recipe cards use a plain ⋯ at the bottom right where rows use a green More (Brain Dump notes having no More is intended).
  - Contact cards look unlike Brain Dump notes and Find Things' boxes: plain glass, wider columns, name not bold, the when at the bottom, no action row.
- **Colour** on Brain Dump notes, contacts, Find Things' box cards and a box's things only shows with 👁 Look Multicolour. To decide: always, the project way, or leave to Multicolour.
- ★ **Page headers**
  - New buttons: Contacts has a New button and a capture box; wording mixes "New" and "Add" (+ Add a detail, + Detail).
  - Switches between parts: Tasks | Projects (top left), Recipes | Batches (on the right by 👁) and Tidied's Archive | Bin are still small pills, while Contacts' Recent | Directory | Cases are now underlined tabs (1.58.10). To decide: underlined tabs for these too, or keep pills for switching parts.
  - "All" is first in Scans' filter bar, last in Contracts'.
  - Search sits in the header row, on its own row, beside Share or further down; only Find Things says "(press /)".
  - The Projects page still splits into parts with plain-text headings ("Shared with me", "Finished") under its projects: to make underlined tabs like Lists'.
- **Share**
  - One word for two jobs: the Share pill copies text, "👥 Share" shares with a person.
  - Batch Book has no Share pill; an open list has 👥 but no copy Share; recipes show 👥 only once shared.
- **Opened pages**
  - The area header stays on project and contact pages only; 👁 and ⋯ come and go.
  - Back reads "‹ Back", "‹ Projects", "‹ [group name]" and so on.
  - "Archive project/list/box" vs plain "Archive"; batches can't be archived.
- **👁 View menu** contents vary: no Look in Scans, Contracts and Batch Book; no Multicolour in Tasks and the Day Planner; Contracts has shading that can't be switched on.
- ★ **Lined paper or box** is only offered in Tasks and Lists; the Day Planner and Batch Book have their own Paper styles; "Lined Paper" is capitalised differently in Batch Book.
- ★ **Pinned** exists only in Brain Dump, Batch Book and Contacts, shown three ways; Contacts has no Pinned filter and no Unpin.
- **Keys and wording**
  - Ctrl+Enter ticks in Tasks and the Day Planner but not on list items.
  - Tick words: "Tick / Untick" in Lists, "Done / Not done" in Tasks and the Day Planner, where "Done" also closes some sheets.
  - Saved messages: "✓ Saved" with no Undo in Settings, "Saved · Undo" elsewhere.
  - Empty states: "Nothing matches." / "Nothing here." / "Nothing found"; Tasks has none apart from Done.
- **No selection bar** on Scans or Contracts (so no press and hold to choose there either).
- **Opening a card with a zoom** (the card grows into its page and shrinks back) is only on Find Things' boxes and the Lists page's cards: Batch Book recipes, Projects and Contacts open without it.
- **List headings** don't drag, except a project's milestone headings: held and dragged, a milestone carries its tasks and only drops between milestones or at the end (1.60.53).
- **Dragging cards to reorder** works on Batch Book recipes and the Lists page's cards, not on Find Things' boxes.
- **Manager sheets**: Batch Book's "Edit books" sheet is its own (books also carry details and kinds of reading), and a project's milestones still use a small pop-up menu, not the one manager sheet.
- **Drag handles**: an icon in most areas, a text "⠿" in the Day Planner; Contacts' cards drag in Recent and Cases (1.60.94); a Directory category's don't (research buttons sit under each).
- **Closing sheets and panels**: ✓ Close top right, "Done" bottom right, "Cancel … Save", ✕, or nothing.
- **Hard to reach**: History is only linked from Settings; Tidied has no link from Settings.
- The Day Planner's green "↓ Bring items in" opens a sheet (1.60.05), so it keeps to the green rule.

### Addressed

- List items and a box's things edit like tasks: click the line, More and ✓ Close top right (1.54.10, 1.55.01).
- Mouse wheel scrolls sideways rows (1.55.02).
- ⋯ menus stay below sticky bars (1.55.03).
- Full-screen ⤢ and its Done are green (1.55.04) and show their keys (1.55.14).
- Shift+Enter goes one step further, from the note too (1.55.05).
- Day Planner tasks: no quick edit stage, More goes straight to the full panel (no start and end times in it) and no longer covers the time pill (1.58.06; a scheduled task's panel has Time and Until again, 1.60.03); schedule items edit as Tasks do, with the note shown to edit (1.58.09).
- Day Planner new lines (schedule and New task) show More while typing, as Tasks' New task does; More sits in the middle of the line inside its edge (1.60.01).
- Writing like a pad (Tasks' 👁 Layout, on, needs New tasks appear at top; 1.60.72): Enter on the New task line adds the task under the line and opens a fresh line under that task (`openNewAfter`, as Enter in a task's name does), so a run of tasks reads top to bottom and Tab makes the next a sub-task. Advanced's New task follows the same switch: a run typed one after another stays in typed order. Off: every new task goes above the others, as before.
- A time typed in a new task's name (Day Planner, Tasks, a new sub-task) is offered, never applied: the toast after adding says what it spotted, with Set time and Undo (`spotTime` / `offerTime` in `summary.js`, 1.60.57). A time at the very start of a Day Planner line still sets it straight away.
- Tick-off fade restored (1.55.06).
- Arrow keys in an open list and a box's things work like Tasks (1.55.07).
- List colours show like project colours (1.55.08).
- Find Things' New buttons are pills top left; its ⋯ keeps only rare things (1.55.09).
- Projects' "+ New project" is a pill top left (1.55.10).
- Scans, Contracts and Batch Book search boxes use the shared style with ✕ (1.55.11).
- Day Planner has a ⋯ top right for reset and clear (1.55.12).
- Selection bar keys A, D, Ctrl+Enter everywhere; the Day Planner's bar gained Archive (1.55.13).
- Esc leaves the Add items box, then the page; back buttons show Esc (1.55.15).
- Contact cards: long names wrap, "From ..." is a link (1.55.16).
- Recipe cards all the same height, photos cropped square (1.55.17).
- Find Things: life areas and groups get their own ⋯ (1.56.00); the life areas are a filter bar of underlined tabs like Brain Dump's and Tasks' (1.57.01).
- Find Things' life areas and groups are managed in the same sheet as Brain Dump's types (1.57.03), now one Life areas / groups sheet with groups indented and no ⋯ beside group names (1.58.00).
- Choosing several cards by press and hold works in Find Things, Brain Dump, Contacts and Batch Book (1.56.00); every card shows its ⠿ on hover, Find Things' boxes included (1.57.00); the ⠿ is top left on every card grid, always shown on touch screens (1.57.04); a selected card shows the same accent ring everywhere, and holding a card on a phone never starts text selection (1.58.14).
- Swiping sideways on a phone goes back from every opened thing, not just projects (1.57.05).
- An open box's Add items moved from under the contents to the top, as Tasks and Lists (1.57.06), as one line in line with the things with a faint cube, just "Add" (1.57.07, 1.57.08).
- A long box keeps its back and search bar and its whole lid in view as it scrolls, as an open list does (1.57.09, 1.58.07); a project's head and progress now stay in view too (1.58.02).
- Find Things' box cards list their contents as running text after small cubes, 👁 Spacing sizes the boxes, the dashed + New box tiles are gone (1.58.01).
- The whole top of the page stays in view while scrolling on Find Things (1.58.01), Tasks, Projects and Contacts (1.58.03).
- A box's things can be moved to another box from the selection bar (1.56.01), and are held and moved as tasks are (1.58.04).
- The update banner and toasts stack above the selection bar instead of under it (1.58.12).
- Day Planner: a task's pills go under a long name together, no lone 📝 on its own line (1.58.15). A task whose only pills are its markers (📝 in Compact, 📎 in every spacing) keeps them at the far end of its line, the name wrapping before them; More and ✓ Close float just before them, never on them, so 📎 always opens the files (1.62.04).
- What's new after an update lists each version's changes with Show me (1.59.00); every version adds a line.
- Key labels sit in the middle of every button that shows a key, Windows included (1.60.02).
- Day Planner: Esc closes a task's full panel however it was opened (1.60.04).
- A tapped task or list item shows its whole name, wrapping onto more lines (Day Planner already did; Tasks, project tasks and Lists 1.60.49); resting, Tasks and Lists keep one line, the Day Planner two.
- Medium and Extended spacing show every task's whole name and note, wrapping (Tasks, projects, Lists, Day Planner, 1.60.54); Compact keeps one line.
- Brain Dump notes: → Task, Plan it and → Find Things moved from the card into its ⋯, and into the selection bar's Move ▸ (1.57.00).
- Filter bars are all underlined tabs: Contacts' Recent | Directory | Cases, Scans' kinds, Contracts' views and Tidied's areas moved from pills to the shared bar (1.58.10).
- Lists page: Lists | Templates (| Shared with me) are underlined tabs in a sticky top instead of plain-text headings, with one + New pill for the tab shown; on phones, Lists', Scans' and Contracts' Share, 👁 and ⋯ stay on the first line (Scans' and Contracts' search goes under them) (1.59.01).
- Find Things on phones: Share, 👁 and ⋯ stay on the first line with + New box; the other + New pills slide sideways (1.59.02).
- Lists page: list and template cards are chosen by press and hold (selection bar: Colour, Archive, Delete), dragged by their ⠿ into any order, and open with Find Things' zoom; shared lists zoom but aren't chosen or dragged, as shared recipes (1.60.00).
- Lists: chosen items can be cut (Cut X or Ctrl+X) and pasted into any list (📋 Paste in its top bar while something is cut, Ctrl+V); two or more chosen lists can be combined into the first one (1.61.49).
- Intended, not changing: Brain Dump notes edit from their text only, with no More or Done; list items go straight to the panel.
