# Release notes by version, for tools/release.py. Add NOTES['x.y.zz'] = [F(...), B(...)] for each new version,
# and its What's new entry (with Show me) to WHATS_NEW in app/js/whatsnew.js.
# Feature: a short sentence, then how to find it or how it works. Bug: how it showed; " Fixed." is added.
F = lambda s: f'- **Feature** {s}'
B = lambda s: f'- **Bug** {s} Fixed.'

NOTES = {
'1.0.00': [
  F('First numbered version. Everything built before this point is included: Brain Dump (quick notes that can become tasks, plans, contacts or stored things while staying linked), Tasks (Now, Next, Later, projects, energy levels, estimates), the Day Planner (a paper-style day with a timed schedule, tasks and notes), Lists with templates, Find Things (places, boxes and things with photos), Contacts and Cases, one notes editor everywhere, History with undo for any change, Archive and Bin, backups, and end-to-end encrypted sync through a self-hosted server.'),
  F('The version number shows at the top of Settings and at the end of the laptop top bar.'),
],
'1.0.01': [F('Sheets on touch screens have no close button and a thicker handle: pull the handle down, tap outside or press Esc to close.')],
'1.0.02': [F('The view menu button is an eye (👁) rather than a cog.')],
'1.0.03': [F('The version shows quietly at the end of the laptop top bar instead of inside the sync status.')],
'1.0.04': [B('On an empty Tasks page the + sat off-centre in its circle.')],
'1.0.05': [F('The Inbox list in Tasks is called Task Dump by default. It can be renamed in Settings → Your words → Dictionary.')],
'1.1.00': [F('The Dictionary covers phrases too: hints, prompts and explanations, one line each, with a reset. Settings → Your words → Dictionary.')],
'1.1.01': [F('Each Dictionary entry shows its hint in small grey text under it.')],
'1.1.02': [F("Backups include this device's own preferences (text size, spacing, looks)."), F('The Dictionary has an introduction at the top and its hints are in italics.')],
'1.1.03': [F('The blue theme is called Glass. Settings → Appearance.')],
'1.1.04': [F('No sheet has a close button any more; every sheet closes the same way (handle, tap outside, Esc).')],
'1.1.05': [F('Settings → Appearance → Text size: each choice is shown at its own size.')],
'1.1.06': [F('Tasks: "Add note" appears under a task while editing it in place; the list tabs fit on one line.')],
'1.1.07': [F('Notes line up with their titles; titles and notes are edited in place in plain style.')],
'1.1.08': [F('Updates install fresh files, are checked for when the app comes back to the screen, and can be checked by hand: Settings → Check for updates.')],
'1.1.09': [F('Day Planner: empty lines are plain typing lines, with no placeholder dots or rounded boxes.')],
'1.1.10': [F('Day Planner: an empty slot lights up when hovered instead of showing a +.')],
'1.1.11': [F('Glass theme: task notes are in italics, slightly smaller and fainter.')],
'1.1.12': [F('Ctrl+Enter (⌘+Enter) closes a full-screen note, the same as Done.')],
'1.1.13': [B('Settings: time fields overflowed their column on iPhone and fields had different heights.')],
'1.1.14': [B('The Day Planner item panel did not fit on iPhone.'), F('Resize bars on touch screens appear only when an item is open; tick boxes are drawn by the app so they look the same everywhere.')],
'1.1.15': [F('"Estimated time" is one name for a task\'s estimate in both Tasks and the Day Planner.')],
'1.1.17': [F('Day Planner: a scheduled item grows while it is being edited. Notes look the same in every area.')],
'1.2.00': [F("Brain Dump notes can be shared (the note's ⋯ → Share / Copy)."), F("Task notes show according to the page's spacing (Compact, Medium, Expanded).")],
'1.2.01': [F('Wide Day Planner: more room between and beside its two columns.')],
'1.2.02': [F('Day Planner: more room under the section headings.')],
'1.2.03': [B('The iPhone bottom bar sat too high.')],
'1.3.00': [F('Search everything: one box over notes, tasks, plan items, contacts, cases, things, boxes and lists. In the laptop top bar (Ctrl+K or /), and at the top of More on a phone.')],
'1.3.01': [F('Day Planner: Day focus and Energy share one line, with hand-drawn double underlines.')],
'1.3.02': [F('Energy lines up with the Tasks column on wide screens and wraps to the left on phones.')],
'1.3.03': [F("Day Planner Tasks use schedule-style ruled lines with hover, plus empty lines to write on.")],
'1.3.05': [F("Day Planner: tick boxes sit in the margin; the day's Notes have no box and show their toolbar only while writing.")],
'1.3.06': [F('Day Planner: drag handles are hidden until the line is hovered.')],
'1.3.07': [F("The day's Notes are written on ruled lines.")],
'1.3.08': [F('Ctrl+Enter leaves any note, saving it.')],
'1.3.09': [F('Top bar: a round search button that opens on click; the areas refit around it.')],
'1.3.10': [F('Opening search in the top bar makes room for it instead of covering the areas.')],
'1.3.11': [F('Day Planner: the "New task" hint is much fainter.')],
'1.3.12': [F('"Add note" appears under new and edited lines everywhere; the Tasks page is on ruled lines.')],
'1.3.13': [F('Tasks page: the ruled lines start where the text starts.')],
'1.3.14': [F('Tasks page: ruled paper runs through the tasks too, so everything lines up.')],
'1.3.15': [F('"New task" hints are italic and faint.')],
'1.3.16': [F('Ticking and unticking are recorded in History; the Tasks panel is set in to line up with the text.')],
'1.3.17': [B("The cursor jumped while writing notes: arrow keys changed the day, notes were replaced mid-typing, and a note could be lost when changing day.")],
'1.3.18': [F('Day Planner: done items are equally faint, and housekeeping links sit in a footer. Tasks: the lists are plain text tabs.')],
'1.3.19': [B("Day Planner: \"Add note\" and the pills didn't line up with the item's text.")],
'1.3.20': [F('The link pull-down (📞 / 📝 in a note) follows the Glass and Dark themes.')],
'1.3.21': [B('The ↗ Make menu in a note stayed open after leaving the note.')],
'1.3.22': [F("The ↗ Make menu uses the toolbar's shade.")],
'1.3.23': [F('Hover and writing shades are fainter and the same on every ruled line.')],
'1.3.24': [F('One ⚡ energy picker everywhere, with ✕ to clear; the small ⚡ pill in the Day Planner opens it.')],
'1.4.00': [F("The day's Energy shows only the chosen level plus a few words about how you feel; 👁 sits on the right on phones.")],
'1.4.01': [B('Day Planner: Housekeeping was not at the bottom on a wide screen.')],
'1.4.02': [F('Tasks: Esc on an empty "New task" line closes it.')],
'1.4.03': [F("The day's Energy chooser is boxed like the Tasks pop-up and floats under the words.")],
'1.4.04': [F('Day Planner: the "New task" line has "Add note" and pills like the Tasks page; More opens the full panel.')],
'1.4.05': [F('Day Planner Tasks: an open task and its panel form one rounded box, as on the Tasks page.')],
'1.4.06': [F('Every drag handle is ⠿ and shows when the pointer is anywhere on its line.')],
'1.4.07': [B("Day Planner Tasks: the red margin line stopped at an open panel.")],
'1.5.00': [F('Glass-style dropdown lists, joined to their pill, for every dropdown on a laptop.')],
'1.5.01': [B("Day focus and Energy didn't line up on a narrow screen.")],
'1.5.02': [F("Energy moves under Day focus when the two don't fit side by side.")],
'1.5.03': [F('Wide screen: Day focus and Energy take half the width each.')],
'1.5.04': [F('⋯ buttons show only on hover; each thing in Find Things has a cube in front of it.')],
'1.5.05': [B("Panel buttons didn't wrap at some widths.")],
'1.5.06': [F("Find Things: a thing's cube is its drag handle.")],
'1.5.07': [F("Find Things: a thing's panel is one tidy box.")],
'1.5.08': [F("Moving a task brought into the Day Planner to another day moves its Plan for day too.")],
'1.5.09': [F("Day Planner: the Day pill is gone; \"Move to another day\" is in the item's panel.")],
'1.5.10': [F('Brain Dump cards: main actions as buttons (→ Task, Plan it, → Find Things), the rest under ⋯.')],
'1.5.11': [B('Tasks page: the "New task" line was spaced differently from the other lines.')],
'1.5.12': [F('Day Planner Tasks: pills line up; tabbing away closes them.')],
'1.5.13': [F('Day Planner Tasks: the tick box sits further from the red line.')],
'1.5.14': [F('Day Planner: "Bring in from tasks" is quiet text in the Tasks heading.')],
'1.5.15': [F('Tasks: a 📝 marks a note in Compact spacing; otherwise the note shows under the pills.')],
'1.5.16': [F('Day Planner notes follow the spacing setting; Brain Dump note text is smaller.')],
'1.5.17': [B('Day Planner: ‹ and › were not centred in their round buttons.'), F('"Bring in from tasks" has a green arrow.')],
'1.5.18': [F('Tasks lists can be reordered; compact line heights; Settings → Appearance → Show hints (off at first).')],
'1.5.19': [F('Very wide screens: Day focus and Energy sit beside the date.')],
'1.5.20': [F('Brain Dump: search and the type filters stay at the top while scrolling through notes.')],
'1.5.21': [F('Brain Dump: each note has a soft pastel tint.')],
'1.6.00': [F('👁 → Look: Original, Multicolour or Alternate shading, per page on each device. Brain Dump notes can be given a colour (⋯ → Colour…).')],
'1.6.01': [F('Alternate shading Look on Tasks and the Day Planner.')],
'1.6.02': [F('Find Things: Look options and colours for boxes and things.')],
'1.6.03': [F('Lists: Look options and a colour per list.')],
'1.6.04': [F('Contacts: a grid of cards with spacing, colours and shading options.')],
'1.6.05': [F("Brain Dump cards carry on from where the title stops instead of repeating it.")],
'1.6.06': [F('After a sync, the page updates in place, keeping what is open and where it was scrolled to. Looks are included in backups.')],
'1.6.07': [B('Phones: the Energy prompt was cut off and the Tasks tabs did not fit.')],
'1.6.08': [F("Every item panel has the same row of actions: Close … Colour, Archive, Delete.")],
'1.6.09': [F('Manual ordering merges cleanly across devices: reordering on two devices at once keeps both.')],
'1.7.00': [F('Sync sends text ahead of files, so a big photo never holds up the plan; a file still on its way shows "still arriving" with its size.'), F('Settings → Sync shows the sync state, what is waiting, when it last tried and finished, the server connection, and a three-word Data code for comparing devices (same words, same data).')],
'1.7.01': [F('Sync runs every 30 seconds while the app is on screen, retries soon after a failure, and gives up on a stuck request after 20 seconds. Settings shows the connection quality and a green ✓ when everything is on the server.')],
'1.8.00': [F("Task comments: any task can collect dated comments about what happened. \"Add a comment…\" in the task's panel; each comment's ⋯ has Edit and Delete. A task and its Day Planner copy share comments. Search finds tasks by their comments.")],
'1.8.01': [F("A comment's ⋯ can turn it into a sub-task or a plan for today, attach files, or set a day to check back (the task comes back on the Day Planner that day)."), F('After ticking a task, the Done message has a Comment button for a closing comment.'), F("Brain Dump: a note's ⋯ can add it to a task as a comment. Contacts: a logged call can also go on one of the contact's open tasks. A case's timeline shows its tasks' comments.")],
'1.8.02': [F("The notes toolbar shows what's on where the cursor is (bold, italic, cross out, lists look pressed)."), F('Five text sizes in notes: smaller, normal, a bit bigger, big and biggest (Aa for the full toolbar, then A⁻ / A⁺, which grey out at the ends).')],
'1.8.03': [B('Pop-up menus (colours, energy, a comment\'s ⋯) opened off the bottom of the screen, e.g. the colour picker from the selection bar.')],
'1.8.04': [F('Dragging a file over the app shows where it can be dropped; dropping it somewhere that can\'t take it says so. Day Planner rows accept dropped files.')],
'1.8.05': [B('A Brain Dump card showed an empty line under the title when the title was the whole first line.')],
'1.8.06': [B('Typing "- " sometimes stayed a dash instead of becoming a bullet when typed quickly or by a phone keyboard, and a note could show two text sizes after lines were joined.')],
'1.8.07': [B('After a sync, the Brain Dump page did not update while the cursor was in the New note box, so a note made on another device only appeared after refreshing.')],
'1.8.08': [F('Settings → Brain Dump types can be reordered by dragging their grips.')],
'1.8.09': [F('Emptying a note or an item\'s name (e.g. select all and cut) and leaving it asks "Did you mean to save an empty note?": Yes deletes it with Undo, No keeps it. List, box, project and case names are put back instead.')],
'1.8.10': [B("A comment's ⋯ menu squashed its words into round pills.")],
'1.8.11': [F('"Aim to finish" is called Target end date.'), B("Plan for day and Target end date picked from the pills under a task were not always saved, and Target end date in the task's panel never saved.")],
'1.8.12': [F("Setting a task's Plan for day puts it on that day in the Day Planner; changing the date moves it, removing the date takes it off. \"Add to today\" and \"Remove date\" sit under Plan for day in the panel; \"Put on today's plan\" is gone."), F('Moving a task to another list says "Transferred to Next" (or Now, Later…).')],
'1.8.13': [F('Sub-tasks show under their task in Now, Next and Later (indented, ↳, smaller), travel with it when dragged, and a ticked sub-task stays until its task is ticked; then the family goes to Done together.')],
'1.8.14': [F('Ctrl+Enter in the "Add note" line under a task or plan item saves it and closes the pills.')],
'1.8.15': [F('Spacing (👁): Medium shows one line of a task\'s note; Expanded shows the whole note, dates and time in words, and small pictures of attached photos.')],
'1.8.16': [F("The pills under a task only show what's set; clicking one opens the task's editing pills.")],
'1.8.17': [B('On the New task line, picking a Plan for day or Target end date did not light up the pill or show the date.')],
'1.8.18': [F("Brain Dump: a note's ⋯ has \"Add as comment to task…\" and \"Append to task note…\", both with a task picker (search, grouped by list, in Tasks order, Cancel).")],
'1.8.19': [B("Brain Dump cards didn't show crossed-out, bold or italic text in the title or in Compact spacing. Every place that shows a note now draws it the same way.")],
'1.8.20': [B("Day Planner: the day's Notes drifted off the ruled lines after bullet lines.")],
'1.8.21': [B('Brain Dump (Compact spacing): pressing → Task, Plan it or → Find Things while writing in a note closed it without doing anything.')],
'1.8.22': [B('Inside Brain Dump cards and task panels, typing "- " never became a bullet.')],
'1.8.23': [F('Pasting a screenshot or file into a note attaches it to the note, like dropping it on.')],
'1.8.24': [B('⋯ menus near the bottom of the screen (e.g. on a Brain Dump card) opened off screen.')],
'1.8.25': [F('Brain Dump: every note has an Archive button beside its ⋯; Delete stays in the ⋯.')],
'1.9.00': [F('Themes: Settings → Appearance is a dropdown with a preview of each theme. Glass – Default (plain fonts, handwriting kept for the Day Planner title and labels), Glass – Fancy (handwriting throughout), Dark, Light and Auto.')],
'1.9.01': [F('Brain Dump: 👁 and ⋯ sit on the search line, which stays at the top when scrolling. Every page\'s ⋯ says "Show Archive" / "Show Bin".')],
'1.9.02': [B('Dragging a file over a Day Planner item spanning several slots outlined only its first slot.')],
'1.9.03': [F('The Brain Dump New note box shows its toolbar only once you click or type in it. In full-screen writing the toolbar always shows.')],
'1.10.00': [F('Recurring tasks: "Repeats" in a task\'s panel (every day, weekday, week, 2 weeks, month, year, or every N days, weeks, months or years). Ticking one makes the next, with its sub-tasks unticked; unticking takes it back. Settings → Day Planner → "Recurring tasks go on the Day Planner on their day" (on at first).')],
'1.10.01': [F('Settings → Navigation has its drag grips on the left, like every other list.')],
'1.10.02': [F("Settings → Brain Dump types: grips show only when a row is hovered.")],
'1.11.00': [F("Undo that remembers: in any note, Ctrl+Z steps back through this visit's changes and then through the note's earlier saved versions, even ones made days ago or on another device; Ctrl+Y goes forward. 🕘 in the full toolbar (Aa) lists earlier versions to restore one. Settings → Notes → Keep note history for (30 days, 90 days, 1 year or forever).")],
'1.11.01': [F("Tasks: dragging a task over the middle of another previews it indented under that task; letting go makes it a sub-task at the end. Sub-tasks can be reordered by dragging.")],
}
NOTES['1.11.02'] = [B("A comment's ⋯ menu had a box round every item and could sit under the page's scrollbar; it now looks like the glass dropdown lists.")]
NOTES['1.11.03'] = [
  F('Tasks (Now, Next, Later): drag a sub-task out between two tasks and it becomes a task of its own; drag a task among another task\'s sub-tasks, onto a task, or sideways to the right to make it a sub-task.'),
  B("The sub-task arrow sat above the middle of the text, and Alternate shading ran into the margin past the ruled lines."),
]
NOTES['1.11.04'] = [
  B('While writing a new Brain Dump note, clicking a "This is a:" type only brought the page back from dimmed; a second click was needed to pick it.'),
  F('Brain Dump: "+ New" at the end of "This is a:" adds a type of note and picks it. The ⋯ at the end of the type filters (under "Your notes") opens Brain Dump types to add, rename, reorder or remove them, the same as Settings → Your words.'),
]
NOTES['1.11.05'] = [
  F("Day Planner: a scheduled item's open panel and the item form one rounded box, like the Tasks page's."),
  F('Day Planner with 👁 → Look → Alternate shading: an item spanning several slots has one even shade instead of stripes.'),
]
NOTES['1.11.06'] = [
  B('A task could end up on two days in the Day Planner (after changing its Plan for day, or bringing it in from another day).'),
  B('⋯ menus near the bottom of the screen flashed open downwards before moving above their button.'),
  F('Sub-tasks go three levels deep at most (a task, its sub-tasks, and theirs); dragging deeper says so.'),
]
NOTES['1.11.07'] = [
  F('Tasks: sub-tasks hang from their task by fine lines (down from under its tick box and across), and every row keeps its drag grip in the same column, so selecting by swiping down the grips works across tasks and sub-tasks.'),
  F('Tasks: sub-tasks are the same size as tasks, and the New task line is as tall as a task row, in every spacing.'),
  B('Pressing Esc on a half-typed new task threw the text away; it now adds the task and stops editing.'),
  B('Dragging a task sideways drew a thin blue line with a hidden "sub-item" label through it; with Alternate shading, a sub-task\'s shading started above its ruled line.'),
]
NOTES['1.11.08'] = [F("Tasks: clicking a task's note edits it right there, under the title (it saves as you type; Esc or clicking away finishes). The full panel is still under ⋯ / More.")]
NOTES['1.11.09'] = [
  B('Tasks: a task with sub-tasks sat slightly further right than the tasks around it.'),
  B('Tasks: drifting right while dragging a task towards another, and just missing it, still made it a sub-task. Dropping onto the middle of a task (the dotted outline) does that; sideways now takes a clear move.'),
  B('Brain Dump in Compact spacing: Plan it and → Find Things squeezed their choices into the small square; the note now fills the page while they are open (Esc or clicking outside goes back).'),
  B("Brain Dump: a note's Plan it choices stayed attached after going back into the note."),
]
NOTES['1.11.10'] = [
  B('Picking a task (Add as comment to task…, Append to task note…) listed Task Dump last instead of first, as on the Tasks page.'),
  B("Pressing a note's attached picture while writing in the note closed the note, and a picture opened in a new tab. It now opens over the page (click or Esc to close) and the note stays open."),
]
NOTES['1.12.00'] = [F('Tasks: ticking a task off a list no longer makes it vanish at once. It stays, crossed out, fading away while the "Done" message (with Undo) shows, then the tasks below slide up into its place.')]
NOTES['1.13.00'] = [
  F('Brain Dump: saving a new note (Save or Ctrl+Enter) makes it pulse in the list below for a few seconds, while you carry on writing the next one.'),
  B("Brain Dump: pressing a note's ⋯ while writing in it closed the note instead of opening the menu."),
]
NOTES['1.14.00'] = [
  F("Brain Dump: Plan it and → Find Things open a small pop-up by the button. The note stays as it is, still open for writing if it was; Esc or clicking elsewhere closes the pop-up."),
  F("Day Planner: clicking an item's note edits it right there, under the title, instead of opening the item's panel."),
  B('Day Planner with Alternate shading: the line next to an item spanning several slots could have the same shade as the item.'),
]
NOTES['1.14.01'] = [B("Tasks: ticking a task with sub-tasks faded the task but its sub-tasks vanished at the end instead of fading with it.")]
NOTES['1.15.00'] = [
  F("Tasks: pressing Enter while editing a task's name saves it and opens a new line just below, at the same level: a new sub-task under the same task, or a new task. Enter again adds it and opens the next; Esc or leaving it empty drops the line."),
  F("Tasks: a sub-task's ruled line, Alternate shading, and its pills and \"Add note\" line while editing start where its text starts, clear of the lines joining it to its task. Those lines are fainter."),
]
NOTES['1.15.01'] = [B('Tasks: the "New sub-task" line opened by Enter was drawn out of place (tick box on its own line, text at the far left).')]
NOTES['1.15.02'] = [
  B("Tasks (and Lists): Tab in an item's name sometimes indented it and sometimes jumped to its note. It now always indents (Shift+Tab outdents), and says why when it can't; the cursor stays where it was in the name."),
  F("Tasks: Shift+Tab in a task's note (under its name) goes back to the name; Tab moves on as usual."),
]
NOTES['1.15.03'] = [B('Tasks: in a narrower window, the pills and "Add note" line under a task being edited (and under the New task line) started to the left of the task\'s text. They now line up with it at any width, sub-tasks included.')]
NOTES['1.16.00'] = [
  B("Clicking away from a half-typed New task line (Tasks and the Day Planner) kept the text but didn't add the task. It's now added, as Enter would."),
  F('Tasks: on a New task line (at the bottom, or the one Enter opens under a task), "- " at the start makes it a sub-task straight away (with Undo), and Tab / Shift+Tab move it in and out a level. ↑ / ↓ move between its name and its "Add note" line.'),
  F("Tasks: task text sits a little in from the edge of its Alternate-shading band, with its pills and \"Add note\" lined up; the highlight while editing a name starts where the band does."),
  B("Tasks in Expanded spacing: a ruled line ran along the top edge of an open task's panel."),
]
NOTES['1.17.00'] = [
  F("Attached files open in a viewer over the page, with a ✕ to close (or Esc, or a click on the dark background). With several files, ← / → (the arrows at the sides, or a swipe on a phone) move between them, stopping at the first and last. A PDF or text file shows as a document card with Open, which opens it in a new page."),
  F("Brain Dump in Compact spacing: pressing a note's 📎 count opens the viewer, and a note open for writing shows its files. Tasks: the small pictures in Expanded spacing and the 📎 pill open the viewer too."),
  B("Pressing a note's 📎 count in Compact spacing did nothing, and while writing in the note it closed the note."),
]
NOTES['1.17.01'] = [
  F("Item panels have visible structure: Comments and Details each sit in a light box with a heading, More is a bar with an arrow that is plainly clickable, and Close, Archive, Delete sit in a shaded footer along the bottom. Tasks, the Day Planner, Lists and Find Things panels all match."),
  B("Tasks: in a task's panel, Plan for day sat higher than the fields beside it because Add to today / Remove date hung underneath it. They are now small Today and ✕ buttons on the label line."),
]
NOTES['1.17.02'] = [
  F("Tasks: the pills under a task show just their values in every spacing (📅 Tue 8 Jan, ⏱ 60 min); the icons say what they are, and hovering gives the words."),
  F("Tasks in Compact spacing: on a laptop-wide window the pills sit at the far right of the task's line; on a phone or a narrow window only the task's text shows (plus the ▾ that folds its sub-tasks)."),
]
NOTES['1.17.03'] = [
  F("Item panels (Tasks, Day Planner, Lists, Find Things) stay open when you click elsewhere on the page; they close with Close, ⋯ again or Esc. Close is a green pill with a tick."),
  F("Phones: an open task's full panel uses the whole width of the screen, still in place among the tasks."),
]
NOTES['1.17.04'] = [
  F("With rows selected by their ⠿ (the selection bar showing), the Delete or Backspace key does what the bar's Delete does, with Undo in the message. It works in Tasks, Lists, Find Things, Brain Dump, Contacts, the Day Planner and the Archive; never while typing, and never \"Delete forever\"."),
]
NOTES['1.17.05'] = [
  F("Tasks: when the New task line at the bottom becomes a sub-task (\"- \" or Tab), the faint L joining it to its task is drawn straight away, carried down from the rows above; Shift+Tab or Undo takes it away again."),
]
NOTES['1.17.06'] = [
  F("Tasks and the Day Planner: ↑ / ↓ while editing walk through the list. In a name, ↓ goes to its end, then into its note (or \"Add note\"); from the note's last line, ↓ goes to the next task's name, and on down to the New task line and its note. ↑ walks back the same way (note → end of the name → start of the name → the task above's note). Moving saves what you leave, as clicking away does. In the Day Planner this works within the Schedule, and within the Tasks down to its New task line."),
]
NOTES['1.18.00'] = [
  F("Keyboard: ← / → move between a page's tabs (Tasks: Task Dump, Now, Next, Later, Done; Contacts: Recent, Directory, Cases; Find Things' life areas; Archive / Bin), and Ctrl+← / Ctrl+→ move between areas in the navigation's order, Settings last. Only when nothing is being typed and no menu, pop-up or panel is open; the Day Planner keeps ← / → for its days, and Alt+← / → stay the browser's Back and Forward."),
]
NOTES['1.18.01'] = [
  B("Full-screen writing: clicking the note's header (or its frame) took the cursor out of the note, so the writing area turned darker until the pointer went back over it."),
]
NOTES['1.18.02'] = [
  B("A task repeating every month (or year) from the 29th, 30th or 31st moved to the 28th after February and stayed there. It now falls on the last day of shorter months and goes back to its own day after; moving one's date by hand makes the new day the one it keeps."),
]
NOTES['1.18.03'] = [
  B("Day Planner: at some window widths the browser logged a \"ResizeObserver loop\" notice (nothing visible went wrong)."),
]
NOTES['1.19.00'] = [
  F("Task comments link like notes: typing 📞 or 📝 (or pressing the small 📞 📝 that show beside the box while you write a comment) opens the same search and puts a link in; phone numbers and emails become links to contacts when the comment is saved (Undo takes them back); web addresses in a comment can be clicked."),
]
NOTES['1.20.00'] = [
  F("Scans: the Scans area works. Scan takes a photo on a phone (or picks photos and PDFs on a laptop, or drop them on the page) and saves it straight away as e.g. \"Receipt 26 Sep 14:32\"; big photos are made smaller to save space. Each scan opens to set its kind (receipt, warranty, letter, ID, other), expiry date, a letter's date and what it says, a note, more pages, and a contact, case or task it's filed with. Scans show newest first as cards, with kind filters and search; an expiry date coming up is highlighted, and \"Remind me 3 months before it expires\" adds a task. Scans are in search, Archive & Bin, a case's timeline and a contact's Connected list, and sync and back up like attached files."),
]
NOTES['1.21.00'] = [
  F("Contracts: the Contracts area works. On a laptop, a table of your contracts (click a heading to sort) with what each costs, what that comes to in a year, and when it renews (orange within 60 days, red if it's passed), plus the year's total for everything current, by kind; on a phone, cards by kind. Current / Renewing soon / Ended / All along the top, and search. Each contract has its status, kind, provider, reference (hidden as dots until you tap it, with a copy button), what it covers, cost and how often, how it's paid, start, renewal and end dates, notice, whether it renews by itself, the provider's phone (tap to call), website and contact, your own extra details (e.g. Excess), files, a note, and \"Remind me N days before it renews\", which adds a task. \"Renew or switch…\" ends it and starts the next one from its renewal date, keeping the history."),
  F("Scans: → Contract starts a contract from a scan (e.g. a warranty) and files the scan with it."),
]
NOTES['1.21.01'] = [
  F("Scans: an ID (passport, driving licence) shows blurred on its card and page until you tap it, for anyone looking over your shoulder."),
]
NOTES['1.21.02'] = [
  F("Brain Dump: a note's colour can only be picked while 👁 → Look is Multicolour (the only Look that shows it): the dot on a card, ⋯ → Colour…, the colour swatch on the writing toolbar and the selection bar's Colour… are hidden otherwise."),
]
NOTES['1.21.03'] = [
  B("iPhone: pasting a screenshot into a note (e.g. a task's) left the page dimmed with nothing tappable, not even the message, until the app was closed and reopened. The note now stays open while its files row shows the picture, and messages (with their Undo) show above a full-screen note."),
]
NOTES['1.21.04'] = [
  B("Accepting a new version (\"A new version of Sift is ready · Reload\") while writing in a full-screen note reloaded the page before the note was saved, losing what had been typed. The reload now waits for the note to save."),
  B("In a full-screen note, ↓ at the end of the text moved the cursor out of the note to the next task or item. It now stays in the note."),
]
NOTES['1.21.05'] = [
  F("Day Planner: a scheduled item's note saves as you type, like Brain Dump notes (before, only when you left it), and Esc keeps what you typed instead of throwing it away."),
]
NOTES['1.21.06'] = [
  F("Every note (Lists, Find Things, Contacts, Scans and Contracts too) saves as you type, and at once when you leave it, change page or switch away from the app."),
]
NOTES['1.21.07'] = [
  F("Esc always leaves what you're working on and keeps it, one step per press: a name, field or note is saved (\"Saved · Undo\") and left, and the next Esc closes the panel around it; a list, contact, case, scan or contract page goes back to its list; ⋯ and 👁 menus close. Brain Dump's New note: Esc stops writing and the page is no longer dimmed."),
  B("Esc threw typing away in several places: the Day Planner's New task line and an empty Schedule line, a Brain Dump note being edited, a half-written comment, and a note under a task being edited."),
]
NOTES['1.22.00'] = [
  F("Browsing with the keyboard. With nothing being edited, ↓ and Enter get going: in Tasks and the Day Planner ↓ edits the first entry and Enter starts a new one. In Brain Dump, Lists, Find Things, Contacts, Scans and Contracts ↓ goes into the search box, then onto the items: the one you're on is outlined, ← / → go to the previous / next, ↑ / ↓ to the one above / below, Enter opens it (a note opens for editing, cursor at the end), and Esc steps back out, one level at a time."),
]
NOTES['1.22.01'] = [
  F("Archive and Bin is in the navigation, called Tidied (rename it in Settings → Your words → Dictionary), just before Settings; move it like any other area in Settings → Navigation. It's no longer a card in Settings."),
  F("↓ on an empty list (e.g. an empty Tasks tab) starts a new entry, as Enter does."),
]
NOTES['1.22.02'] = [
  F("Brain Dump: from Search your notes, ↑ goes up into New note."),
]
NOTES['1.22.03'] = [
  F("The outline showing which item you're on when browsing with the keyboard sits inside the item, clear of its neighbours."),
]
NOTES['1.22.04'] = [
  F("Alt+Enter goes one level in: while writing in any note it opens it full screen (Esc comes back out), and when browsing, Alt+Enter opens the outlined note straight into full screen."),
]
NOTES['1.22.05'] = [
  F("Esc takes the cursor off a button, link or filter reached with Tab (the browser's outline goes), so ↓ and the arrows work on the page again."),
]
NOTES['1.22.06'] = [
  F("Brain Dump, browsing with the keyboard: the filter bar (All, Thought, Idea…) is a stop between Search your notes and the notes. ↓ from the search box highlights the filter showing, ← / → switch filter straight away (at either end the filter flashes and nothing changes), ↓ goes on to the notes and ↑ from their top row comes back to the filters. With nothing selected, ← / → go straight to the filters. Esc in Search your notes goes back to having nothing selected."),
]
NOTES['1.22.07'] = [
  F("A new app icon: a prism splitting light. An iPhone keeps the old picture on the Home Screen: open Sift in Safari, Share → Add to Home Screen, turn sync on in the new one (Settings → Sync, your Data code) and let everything arrive, then remove the old one. Android and laptop installs pick up the new icon by themselves within a day or so."),
]
NOTES['1.22.08'] = [
  F("A file still arriving through sync is labelled \"name (size) · still arriving on this device through sync\"."),
]
NOTES['1.22.09'] = [
  B("Day Planner: just after it opened, the page's spacing changed and its paper could show yellow for a moment before turning to the chosen paper."),
]
NOTES['1.22.11'] = [
  F("Esc in Search your notes leaves the box and keeps the search; a second Esc clears it and all the notes show again. The same in the other areas' search boxes."),
]
NOTES['1.22.12'] = [
  B("Brain Dump: on a phone, the ⋯ at the end of the note types under Your notes (to add, rename or remove types) could sit off the right-hand edge of the screen."),
]
NOTES['1.23.00'] = [
  F("Brain Dump: keys for the note outlined while browsing with the keyboard. C colour (← / → and Enter to pick), T make it a task, P Plan it, A archive, D delete (Undo in the message), * pin or unpin. Ctrl+V attaches a picture or file from the clipboard; Ctrl+C copies the whole note with formatting, with Copy markdown instead in the message."),
]
NOTES['1.23.01'] = [
  F('An empty value in History and the Quantity box in Find Things show a plain dash.'),
]
NOTES['1.23.02'] = [
  F('The server guide (server/README.md) starts with how accounts and passwords work: creating the first account, adding another person, changing or recovering a password, and removing an account.'),
]
NOTES['1.23.03'] = [
  F('Settings, Sync: the server address and email typed in stay on this device, even before signing in, until they are cleared.'),
  F('Settings, Sync: says whether the server was found, whether it is taking new accounts (the only time Create account shows), and if it can\'t be reached, the likely reasons.'),
  F('Settings, Sync: one Get the certificate button. In the iPhone Home Screen app it copies the address to paste into Safari, instead of opening a blank page. The steps say that the certificate has to be switched on under Certificate Trust Settings.'),
]
NOTES['1.23.04'] = [
  B("Brain Dump: in Plan it on a laptop, picking an Estimated time closed the pop-up without planning."),
  F("Brain Dump: Plan it brings the rest of the note (everything after its first line) into the planned item's note."),
]
NOTES['1.23.05'] = [
  B('Batch Book: its page said "Coming in phase 1, step 9", which only made sense in the build plan. It now says "Coming soon."'),
]
NOTES['1.23.06'] = [
  B('Dates: September was "Sept" in some places and "Sep" in others, and some dates were in the browser\'s order (Sep 27) rather than the app\'s (27 Sep). Every short date now reads the same way, e.g. "Sun 27 Sep".'),
]
NOTES['1.23.07'] = [
  B('Scans and Contracts: dragging a file over the page showed the hint meant for notes ("Drop onto a note or item to attach it"). On Scans it now says the file will be saved as a new scan (or added as pages to the scan that is open); on a contract\'s page it says it will be added to the contract\'s files, and dropping there does that.'),
]
NOTES['1.23.08'] = [
  B('Task comments: a contact or note linked with 📞 or 📝 while writing a comment showed as [name](sift:...) in the box until the comment was saved. It now shows just its name while writing, and is still a link once saved.'),
]
NOTES['1.23.09'] = [
  B('Sync server: one request with a badly written address could stop the server until it restarted.'),
  B('Sync server: the limit of 10 wrong sign-in tries per address could be dodged behind Apache by sending a made-up address header. It now uses the address the web server adds, and old failed tries are cleared.'),
  F('Sync server: sign-in and account requests are limited to 64 KB, and a wrong email takes as long to answer as a wrong password.'),
  F('Sync server: `install.sh proxy` installs the server without Caddy, for a machine that already runs Apache, nginx or ISPConfig. server/README.md explains the web server settings.'),
]
NOTES['1.23.10'] = [
  F("The page check (development only) goes through the Scans and Contracts filters and opens the first scan's and contract's own page. What it couldn't try because there was nothing there yet is listed under skipped."),
]
NOTES['1.23.11'] = [
  B('An app several versions behind showed "A new version of Sift is ready" again straight after Reload was pressed, once for each version in between. One press now goes straight to the newest version.'),
]
NOTES['1.23.12'] = [
  B('Tasks: editing a task\'s note in place (clicking it, or ↓ from the task\'s name) opened the full notes editor with its toolbar, and in Compact spacing as a dimmed panel on the right. It is now plain text under the task\'s name, the same in every spacing and at any width; ↓ on its last line goes on to the next task, ↑ on its first line back to the name, and Alt+Enter opens the task\'s panel.'),
  B('Tasks: in Medium and Expanded spacing a task\'s note started a little left of the task\'s name.'),
]
NOTES['1.23.13'] = [
  F("Tasks: a task's note edited in place (click it, or ↓ from the task's name) keeps the notes editor's keys again: Ctrl+B, Ctrl+I, \"- \" for a bullet, Alt+Enter for full screen, Ctrl+Enter or Esc to finish. It still has no toolbar and doesn't dim the page, in every spacing and on a phone."),
]
NOTES['1.23.14'] = [
  B('Sync: moving a device from one sync server to another (Settings → Sync, create an account or sign in on the new server) uploaded nothing, because the new server stopped at the old server\'s record numbers. Everything on the device is now uploaded to the new server.'),
]
NOTES['1.23.15'] = [
  B('Sync: after creating an account, the notes already on the device were uploaded only once "Start syncing" was pressed under the recovery code. Leaving that screen another way meant they never went up. Everything on the device is now queued for upload as soon as the account is made (or on signing in).'),
]
NOTES['1.24.00'] = [
  F('Ctrl+. (⌘+. on a Mac) makes the line the cursor is on a bullet, or plain text again if it already is one, from anywhere in the line: the same as typing "- " at its start. In any note, full screen or not, and in the Markdown view.'),
]
NOTES['1.25.00'] = [
  F('Day Planner: when a day (today or later) has more planned than it holds, a note under the date says so, e.g. "That\'s 11h of plan for a 10h day." Timed items count their time, the rest their estimated time; done and let-go items don\'t count. It can be turned off in Settings, Day Planner.'),
]
NOTES['1.26.00'] = [
  F('Day Planner: once a day is over (an earlier day, or today after the day\'s end), a line under the date says what got done, e.g. "You did 6 things today." It counts what was done, never what wasn\'t. It can be turned off in Settings, Day Planner, Nudges.'),
]
NOTES['1.26.01'] = [
  B('Tasks: a note typed before the task was added (the New task line\'s "Add note"), or in "Add note" under a task that had none, was plain text: "- " didn\'t make a bullet until the note was opened again, and Ctrl+B and the other note keys did nothing. They are the notes editor now, as a task\'s note is. In the New task line\'s note, Enter is a new line and Ctrl+Enter adds the task.'),
  B("Tasks: a task's note being edited looked the same as the task's name. It now looks as it does when not being edited: smaller and fainter (in italics in the Glass look)."),
]
NOTES['1.26.02'] = [
  F('Settings, Sync: the server is checked again on leaving the Server field, with Check again, and every 12 seconds while it can\'t be reached or isn\'t taking new accounts, so Create account appears once new accounts are allowed.'),
]
NOTES['1.26.03'] = [
  B('On a phone, opening More put the cursor in Search everything, so the keyboard came up and covered the bottom of the list. Tap the box to search.'),
]

NOTES['1.26.04'] = [
  B('On an iPhone, tapping into a note or a small text box zoomed the page in. Text you type into is now big enough on touch screens that the page stays put.'),
]

NOTES['1.26.05'] = [
  B('On a phone, the page no longer zooms with two fingers, like an app. For bigger text, use Text size in Settings.'),
]

NOTES['1.26.06'] = [
  F('Tasks in Compact spacing: the 📝 and the pills sit just after the task\'s name, not at the far right. A long name ends in "…" so they still show.'),
]

NOTES['1.26.07'] = [
  F('Tasks: a note being written in place (no toolbar) has a small "Note editor" button under it, which opens the note full screen with its toolbar. ↑ and ↓ go past it as before.'),
  B('Tasks: a note opened full screen from being written in place (Alt+Enter) was pushed to the right on a phone and kept its small italic text.'),
]

NOTES['1.26.08'] = [
  B('On an iPhone, tapping Plan for day opened the date picker and it closed at once, planning the task for today. Dates are now saved when the picker is closed.'),
  B('A task\'s Plan for day couldn\'t be removed on an iPhone. There is now a Remove button next to it (in the pills and in the task\'s panel), and Reset in the iPhone picker empties it.'),
  B('On a laptop, Clear in a date picker in Tasks wasn\'t saved until you left the date, so it still showed Today.'),
]

NOTES['1.26.09'] = [
  F('Tasks: the New task line shows "Add note" and the pills only once you start typing the task\'s name, and puts them away again if the name is emptied.'),
]

NOTES['1.26.10'] = [
  F('Tasks: the button under a note written in place is now a real button, "Fullscreen note editor", on its own line at the right.'),
]

NOTES['1.27.00'] = [
  F('Tasks: a Layout section in the 👁 view menu, with four switches for trying out layouts (all off keeps Tasks as it was): New task line at the top (↓ and Enter at the top of the page then start typing a new task), Start typing a new task on arriving, New tasks added at the top, and Show margin (a red margin like the Day Planner\'s, every tick box in it, sub-tasks indented to its right and joined to their task by the ruled lines).'),
]

NOTES['1.27.01'] = [
  F('Tasks: 👁 → Layout → Highlight item when added. When on, a task just added pulses yellow, as a task you were sent to by a link does.'),
]

NOTES['1.27.02'] = [
  F('Tasks: with 👁 → Layout → Highlight item when added, a new task pulses once in a soft blue (not the bright yellow used to point something out), and the list scrolls to it if it was added out of view.'),
]

NOTES['1.27.03'] = [
  F('Tasks with 👁 → Layout → Show margin: the margin and the tasks right of it sit a little further right (more on a laptop than on a phone).'),
]

NOTES['1.27.04'] = [
  F('Tasks: 👁 → Layout → Hide pills behind More. While editing a task, or typing a new one, only a small More pill shows, at the right of the name, so the line doesn\'t grow; More shows Add note and the pills (and More…, for the whole panel). "More goes straight to the full panel" (with it on) opens the panel at once instead.'),
  F('Tasks: 👁 → Layout → Show additional lines when list is empty (on to start with). Untick it and an empty list shows just the New task line, without the ruled lines under it.'),
]

NOTES['1.28.00'] = [
  F('Tasks: 👁 → Layout → Lined paper layout (on to start with). Untick it for the look of earlier versions: New task a rounded box at the top with an Add button (Enter adds), and each task a shaded rounded card, its sub-tasks inside the same card. The keyboard works as with the lined paper. Without it, New task line at the top, Show margin and the extra lines under an empty list don\'t apply (greyed out).'),
  F('Tasks: the pulse on a task just added (Highlight item when added) is a thinner, deeper blue.'),
]

NOTES['1.28.01'] = [
  B('Tasks with Hide pills behind More: after pressing More on a task, leaving it and coming back still showed its pills instead of just More.'),
]

NOTES['1.28.02'] = [
  F('Tasks without the lined paper: a small gap under each task card, in Compact spacing too.'),
]

NOTES['1.29.00'] = [
  F('Tasks, 👁 → Layout: switches that go with another (New task line at the top, Show margin and the extra lines under Lined Paper; More goes straight to the full panel under Hide pills behind More) show under it, joined by a line, only while it is ticked. Renamed: Lined Paper, New tasks appear at top, Highlight task when added.'),
  F('Tasks: new starting choices (on a device where the Layout switches were never changed): no lined paper, start typing a new task on arriving, new tasks at the top, highlight a task when added, pills behind More.'),
  F('Tasks: a task\'s sub-tasks slide open and closed when its ▾ 1/2 is pressed.'),
  F('Tasks: a task ticked off shows "⏳ Transferring to Done list" while it fades (untick it to keep it).'),
  F('Tasks: Shift+Enter presses More (with Hide pills behind More), shown on the pill.'),
]

NOTES['1.30.00'] = [
  F('A Share pill (like the Day Planner\'s) on Brain Dump, Tasks, Lists, Places, Contacts, Scans and Contracts, left of 👁 and ⋯: copies what the page shows as plain text, rich text or for WhatsApp.'),
  F('Keys with nothing picked and nothing being typed in: V opens 👁, S opens Share, . (full stop) opens the page\'s ⋯. Esc closes it again.'),
  F('Ctrl+Space ticks or unticks the item being edited or picked (tasks, list items, the Day Planner).'),
  F('Day Planner: 👁 moves up, right of Share. The down-day line ("Sunday is a down day...") sits under Day Focus and Energy.'),
  F('Tasks with Hide pills behind More: More (Shift+Enter) also shows the task\'s note, and Enter in the name then goes into it (or into Add note).'),
  F('Tasks: ↑ / ↓ in a task\'s name go straight to the task above / below.'),
  F('Tasks: Add note keeps its size and its faint "Add note" once clicked, until you type.'),
  B('Tasks in Compact spacing: going into a note squashed the task\'s name to nothing.'),
]

NOTES['1.30.01'] = [
  F('Tasks without the lined paper: 15px between the New task box and the tasks under it.'),
]

NOTES['1.30.02'] = [
  F('Date pills (Plan for day, Target end date and others): no Remove pill after a set date; the date picker clears it.'),
]

NOTES['1.30.03'] = [
  B('Day Planner on a wide screen: the down-day line ("Sunday is a down day...") dropped to the bottom, under the schedule.'),
]

NOTES['1.31.00'] = [
  F('Sharing between accounts on the same sync server. A list (👥 Share on the list), a note (⋯ → Share with someone) or the Day Planner (Share menu: this day, this week or the whole diary) can be shared by the other person\'s sign-in email. They get an invitation and accept it in the same area; after that you both see and change it. Things shared with you stay apart from your own: Lists has a Shared with me section, Brain Dump a filter for each person, and the Day Planner\'s Share menu shows their day, with a note saying whose it is. The person who shared can remove someone or stop sharing (it stays theirs); anyone it\'s shared with can leave. Needs the updated server.'),
]

NOTES['1.32.00'] = [
  F('Day Planner 👁 menu, Layout: switches for Achievements, Day focus and Energy (all on to start with). Achievements is a line under Day focus and Energy, labelled the same way, once anything is done: "Three and counting", then bigger praise from 6 and from 11, and it says so when everything is done. It replaces "You did 6 things".'),
  F('Day Planner nudges (the ▶ at the current time, the evening section, reminders) moved from Settings to the Day Planner 👁 menu.'),
  F('👁 view settings on every page sync between devices of the same kind: phones with phones, computers with computers. The latest change wins. "Keep this device\'s view separate", at the bottom of each 👁 menu, keeps one device to itself.'),
]

NOTES['1.32.01'] = [
  F('Day Planner 👁 menu, Layout: "Show \"Today\" or \"In 5 days\" under the date" (on to start with).'),
]

NOTES['1.32.02'] = [
  F('Day Planner 👁 menu, Layout: Achievements starts switched off.'),
]

NOTES['1.32.03'] = [
  B('Day Planner: the "unfinished from earlier days" box sat a little indented, not lined up with the down-day box above it.'),
]

NOTES['1.32.04'] = [
  F('Sharing keeps one copy: something shared lives only in its share on the server, not in your own records as well, and goes back into your own records if you stop sharing it.'),
]

NOTES['1.32.05'] = [
  F('Day Planner 👁 menu, Layout: "Show unfinished items from earlier days" (off to start with).'),
]
NOTES['1.32.06'] = [
  B('On a laptop, the top bar\'s More menu stayed open after clicking somewhere else on the page, and was half greyed out when Brain Dump dimmed the page.'),
]

NOTES['1.32.07'] = [
  F('Brain Dump: the New note box stays while you look at notes someone shares with you. What you write there is your own note: saving it goes back to All and lights the new note up.'),
]

NOTES['1.32.08'] = [
  F('Day Planner, Glass paper on the blue and dark themes: the Schedule, Tasks and Notes titles are pastel yellow again, as in the older build.'),
]

NOTES['1.32.09'] = [
  F('Day Planner, Glass themes (Default and Fancy): the Schedule times are in the handwriting again, as in the older build.'),
]

NOTES['1.33.00'] = [
  F('Custom theme: choose Custom in Settings → Appearance to set your own fonts and colours, section by section (Whole app, Top and bottom bars, Brain Dump, Tasks, Day Planner, Lists and the rest). It starts from the theme you were using, so nothing changes until you pick something. Fonts include the handwriting used for Schedule times on the Sift test site. "Change fonts and colours" under the theme opens it again.'),
]
NOTES['1.34.00'] = [
  F('Custom theme is a visual editor: each section (Whole app, the bars, Brain Dump, Tasks, the Day Planner and the rest) is shown as a sample page. Point at anything and it is outlined; press it to change its colour or font. Everything is also listed under "Everything in …".'),
  F('Custom theme colours can be see-through, and the Whole app background sets how frosted the panels look.'),
  F('Custom theme font lists show each font in its own lettering.'),
  F('Custom theme: a colour that would make writing hard to read is put back, with a message saying which colour it went back to.'),
]
NOTES['1.34.01'] = [
  F('Ctrl+Z (⌘Z on a Mac) does what Undo on the message at the bottom does, while it shows. The Undo button says so. Once something is typed after it, Ctrl+Z undoes the typing instead.'),
]
NOTES['1.35.00'] = [
  F('A welcome the first time Sift is opened: see the tour now, put it on your to do list (a task with a ▶ Start the tour pill, ticked off when the tour is finished), or just use the app.'),
  F('The tour: a walk round Sift that has you try things for real (writing a note, turning it into a task, adding a task, getting around), and shows sharing, the Day Planner, lists, search and undo. Laptops get the keyboard shortcuts; phones get taps. Settings → Take the tour starts it again.'),
]
NOTES['1.35.01'] = [
  F('The tour carries on where it was left, and has End tour early on every step: the "Take the tour of Sift" task then waits on Now, highlighted, and its ▶ pill carries on. N and B go to the next and previous steps on a keyboard. Settings → Take the tour opens the welcome page; Reset the tour starts it from the beginning next time.'),
  F('The tour has more to say: keeping notes in order, choosing and moving several tasks with the actions bar, energy levels, dragging tasks onto a time, the day\'s notes, everything in 👁, copying and sharing a day (and switching to someone else\'s), transient and stored contacts, and themes. Keys are drawn as separate keys, and the page\'s place in the navigation is outlined.'),
]
NOTES['1.35.02'] = [
  F('"⤢ Fullscreen note editor" under a note shows its key, Alt+Enter.'),
]
NOTES['1.35.03'] = [
  F("Tasks: Shift+Enter in a task's name, or in New task, opens More and puts the cursor in the task's note, ready to write."),
]
NOTES['1.35.04'] = [
  F("The tour's note steps say what's different about notes in Sift: action buttons, formatting (or plain text), phone numbers and emails picked out as contacts, attaching screenshots and PDFs, undo back through earlier versions, and a new step: nothing typed is ever lost, even a note not saved yet."),
]
NOTES['1.35.05'] = [
  F("The tour's first step owns up: Tasks and the Day Planner are the best part (with an ice cream 🍦 on offer)."),
]
NOTES['1.35.06'] = [
  F("The tour covers sub-tasks and projects (drag a task onto another, or start it with \"- \"), says sharing a day literally lets you see someone else's Day Planner, and has a few Friends moments."),
]
NOTES['1.35.07'] = [
  F('On a phone, a sideways swipe does what ← and → do on a keyboard: Now, Next and Later in Tasks, the next or previous day in the Day Planner, the filters in Brain Dump. It no longer takes the browser back or forward a page (in Safari, from the screen\'s edge too).'),
  F('Settings: Navigation comes third, after Appearance.'),
]
NOTES['1.35.08'] = [
  F('The tour\'s "Never lose a note" step: when the rain starts to pour, and a lost cookie recipe.'),
]
NOTES['1.35.09'] = [
  F('The tour is a step shorter: "Tidy without filing" is gone.'),
]
NOTES['1.35.10'] = [
  F('The tour\'s "Never lose a note" step ends without the cookie recipe.'),
]
NOTES['1.35.11'] = [
  F("On a phone, a sideways swipe slides the page like a phone's own screens: the page slides away and the next list or day slides in (iOS 18 and later; before that the next one just slides in). With nothing further to go to, the page gives a small nudge."),
]
NOTES['1.35.12'] = [
  F("On a phone, swipe a task sideways, as in a phone's mail app: left shows ✓ Done and ⋯ More, right shows Delete. A swipe elsewhere on the page still changes list."),
]
NOTES['1.35.13'] = [
  F("On a phone, swipe an item in the Day Planner (in the plan or the day's tasks) as in Tasks: left for ✓ Done and ⋯ More, right for Delete."),
  F("Brain Dump: choosing a filter slides the notes across to it. On a phone, a side swipe no longer changes filter; the page just nudges."),
]
NOTES['1.35.14'] = [
  B("On a phone, closing a swiped task or Day Planner item (tapping it, or swiping it back) could start editing its name."),
]
NOTES['1.35.15'] = [
  B("Day Planner: Bring in from tasks (and Unfinished from earlier days) went off the side of the screen when a task's note had a long web address in it."),
]
NOTES['1.35.16'] = [
  F("Sliding to the next list or day moves only what changes: in Tasks the list (New task and the tabs stay), in Brain Dump the notes (the box, search and filters stay), in the Day Planner the day (its buttons stay). The underline under the tab or filter glides across to the new one."),
]
NOTES['1.35.17'] = [
  B("Swiping a task or a Day Planner item sideways: the whole block moves and its buttons fill the gap beside it, instead of showing under the text. In the Day Planner the time stays where it is, and Delete sits to the right of it."),
]
NOTES['1.35.18'] = [
  B("Swiping a task or a Day Planner item: its rounded corners go square next to the buttons, and the buttons are exactly as tall as it, so they meet edge to edge."),
]
NOTES['1.35.19'] = [
  B("Swiping a task or a Day Planner item: the item stays where it is, with its name still readable, and the buttons slide in over it from the side. In the Day Planner they never cover the time, and a day's task's tick box no longer jumps over its name."),
]
NOTES['1.35.20'] = [
  B("Sliding to the next list in Tasks: the underline under the tabs no longer flashes; it glides across, and the new tab pulses once, light blue (Brain Dump's filters too)."),
  B("Phones: a side swipe that starts on the bar of areas at the bottom no longer changes page."),
]
NOTES['1.35.21'] = [
  B("Day Planner on a phone: the day's buttons stay on one line on every paper (Share shows as its icon when there's no room for the word), so the 👁 menu no longer jumps down a line, or off the screen, when you change paper."),
]
NOTES['1.35.22'] = [
  B("Swiping a task or a Day Planner item: the buttons slide in over it, and once they reach its name the name moves along with them, so you can always see what you're about to delete or tick off."),
]
NOTES['1.35.23'] = [
  B("Swiping a task right: Delete opens right up to its name, over the grab bar, tick box and a sub-task's lines, then moves the name along."),
]
NOTES['1.35.24'] = [
  B("Sliding between lists in Tasks: the tab bar scrolls to keep the chosen tab (and the one past it) in view."),
  B("The tab you land on now rings once with a crisp thin light blue border instead of a glow, and swiping again quickly stops the last ring, so it never rings the wrong tab."),
]
NOTES['1.35.25'] = [
  B("Tasks, compact spacing: beside a task's name only its note (📝) shows, not its other pills, so there's room for the name; and while you edit a task, only its editing pills show, not the small ones as well."),
]
NOTES['1.35.26'] = [
  B("The tab you land on in Tasks, and the filter in Brain Dump, now flash once with a see-through yellow instead of a ring."),
]
NOTES['1.35.27'] = [
  B("The yellow flash on a tab or filter keeps its underline straight (only its top corners round)."),
]
NOTES['1.35.28'] = [
  B("The yellow flash on a tab or filter is a little brighter and quicker."),
]
NOTES['1.35.29'] = [
  B("Tasks: the fade at the right of the tab bar goes once it's scrolled to the last tab, so Done is shown clearly."),
]
NOTES['1.35.30'] = [
  B("Phones: the page no longer bounces up or down past its ends, so the top and bottom bars always stay put; and a sideways swipe to change page no longer moves the page up or down with it."),
]
NOTES['1.35.31'] = [
  F("Day Planner on a phone: tap an item once to get it ready. Drag it by any part of it to another time, or drag the bar at its bottom down to make it longer; tap it again to edit it. Stretching an item no longer opens it for editing instead."),
]
NOTES['1.35.32'] = [
  F("Tasks and the Day Planner: Ctrl+Enter (⌘+Enter on a Mac) in a task's or item's name ticks it done, and again unticks it. On a wide screen a ✓ Done chip beside More shows it."),
  B("Shortcuts shown on buttons draw each key in its own box (Shift, Enter), not one box for both."),
]
NOTES['1.35.33'] = [
  F("Day Planner tasks: the New task line is at the top; done tasks stay in view at the bottom, crossed out, after an empty line, instead of folding away under Done."),
]
NOTES['1.35.34'] = [
  F("The tour shows the ways to use tasks: one big list brought into each day, small things just for today, or both, or the Day Planner alone."),
]
NOTES['1.35.35'] = [
  B("Day Planner tasks: the empty line before the done tasks no longer shows a faint tick box."),
]
NOTES['1.35.36'] = [
  B("The tour's step on the day's tasks now makes clear they're this day's own list, separate from your main Tasks list, which it outlines in the bar."),
]
NOTES['1.35.37'] = [
  B("Day Planner tasks: the New task line is back under the tasks still to do (above the done ones)."),
]
NOTES['1.35.38'] = [
  B("Tasks: while you type a task's note in place, its pills (energy, time, dates, list) stay open instead of flashing and going."),
  B("On a computer, the Fullscreen note editor button sits on the note's own line."),
  F("Tasks on a computer: Shift+↑ / ↓ in a task's name stops editing and selects it and the task above / below; again, the selection grows or shrinks."),
  F("The selection bar says \"2 selected\", shows each button's keys, which work while things are selected (Ctrl+Enter Done, A Archive, D Delete, Tab / Shift+Tab Indent / Outdent), and only shows Indent or Outdent when some of the selection can go that way."),
  F("Tasks: Now, Next and Later sit behind one Move button that opens sideways (without the list you're looking at)."),
]
NOTES['1.35.39'] = [
  F("Tasks: press and hold anywhere on a task (finger or mouse) to drag it: a ripple spreads from where you press, then it lifts. Drag up or down (the others slide out of the way), onto another task to make it a sub-task, or sideways to indent or outdent (a bar shows where it will land). Holding a task no longer opens its panel. The ⠿ grab handle still selects several."),
]
NOTES['1.35.40'] = [
  B("Tasks, press and hold to drag: letting go on an iPhone no longer brings the keyboard up; holding while editing a task leaves the editing and drags it; dragging a task with sub-tasks shows their names (not \"on\")."),
  B("Tasks: dragging sideways no longer indents (drop onto a task to make a sub-task). A sub-task dragged down off the bottom of its group comes out of it: while dragging, the group closes off above it and it shows as a task of its own."),
  B("Tasks on a phone: tapping an empty part of the page no longer opens the New task line and the keyboard."),
  B("Phones: a swipe on a task can start on one of its small pills (e.g. the tour's ▶)."),
]
NOTES['1.35.41'] = [
  B("Tasks, press and hold to drag: the shading spreads from your finger to the edges of the task as it lifts, and stays until you let go."),
  B("Tasks on an iPhone: holding a task to drag it no longer brings the keyboard up (which also shifted the page under your finger); and arriving on Tasks no longer puts the cursor in New task on a phone."),
]
NOTES['1.35.42'] = [
  F("Tasks: while dragging a task, a blue dashed outline shows the gap it will drop into (as it does on a task it would drop onto), and the task has a slight twist, as in the Day Planner."),
  F("Day Planner: press and hold anywhere on an item (finger or mouse) to pick it up and drag it, with the same shading as Tasks. On a phone, a quick tap still gets an item ready to stretch."),
  B("The shading on a held task no longer pulses again each time the drop place changes."),
  F("Tasks: several marked done at once fade out with the \"Transferring to Done list\" note (one on each run of them), as one does."),
  B("The selection bar's ✕ shows Esc; choosing tasks with ⠿ takes the cursor out of New task, so the bar's keys work straight away."),
]
NOTES['1.35.43'] = [
  F("Ctrl+Z (⌘Z) when you're not typing undoes the last thing you did, even after its message has gone, and says what it undid. Ctrl+Y or Ctrl+Shift+Z (⌘⇧Z) redoes it. In a note or field, the keys are still its own."),
]
NOTES['1.35.44'] = [
  F("Day Planner: Google Calendar (👁 Show Google Calendar). Connect once; what's on shows above the schedule. Today and the next 7 days load by themselves, further days with Load, and Refresh fetches them again. Only your main calendar, only the days you look at, kept on this device. + Add to plan puts an event in the plan at its time (all-day ones in the day's tasks), its description as the note."),
  B("Tasks: dragging a sub-task out of its group shows the gap it will drop into as a separate rounded box again."),
]
NOTES['1.35.45'] = [
  B("Day Planner, Google Calendar: on a very wide screen it sits beside the date, focus and energy, above Tasks (while each line fits); otherwise it takes its own full-width row."),
  F("The tour shows Google Calendar in the Day Planner, with a made-up example day, and where to turn it on or off (👁)."),
]
NOTES['1.35.46'] = [
  B("Day Planner, Google Calendar: delete (or undo) an event you added to the plan and it shows + Add to plan again straight away, without reloading."),
]
NOTES['1.35.47'] = [
  B("Day Planner, Google Calendar: ↻ Refresh is a text link like Disconnect, which now has its own icon."),
]
NOTES['1.35.48'] = [
  B("The browser's password manager no longer fills your email into the search box: Sync's sign-in and password boxes are now forms of their own, so it fills those instead."),
]
NOTES['1.35.49'] = [
  F("Day Planner: the name of the section after the day ends (Evening plans) is in the same font as the Schedule times, in every theme, including a custom theme's Schedule times font."),
]
NOTES['1.35.50'] = [
  B("iPhone: pressing Done in a full-screen note showed the note's small inline editor for a moment before going back to the list."),
]
NOTES['1.36.00'] = [
  F('Batch Book: a recipe book that keeps every batch made from it. Recipes are grouped by type (Mead, Winemaking, Breadmaking, Cooking and your own), like chapters, with a filter per type and a search; turn the pages with the arrows, ← / → or a side swipe. A recipe has a type, details that depend on it (Batch volume for Mead or Winemaking, Serves for Cooking), photos, ingredients, a method and tasting notes. Ingredients can be typed one per line ("3268g honey, Asda Orange Blossom", "½ onion", "5 UK gallon water"); amounts use units grouped by weight, volume and count, with UK and US cups, pints and gallons, and scale ×½ to ×3. In the method, {salt} shows the salt with its amount, {1/2 salt} half of it and {salt|a pinch} your own words.'),
  F('Batch Book: Make this starts a batch (Batch #5 and so on) with its own summary, goals and final ABV worked out from the gravity readings, a gravity log with a chart, the recipe as made, a diary and a tasting diary, each entry with photos. It starts with a stock check: one ingredient at a time, got it or need to buy, then what is needed goes on a new list for the batch or on a list you already have.'),
]
NOTES['1.37.00'] = [
  F('Batch Book: recipes and batches are written on the Day Planner\'s papers (Notebook, Techie, Dot journal, Minimal, Glass), with ruled lines and a margin: amounts, step numbers and dates sit in the margin. 👁 picks the paper and turns the lines and margin on or off.'),
  F('Batch Book: your own sections instead of fixed types, with two to start from. ✎ beside the sections (or Edit sections) names them and sets each one\'s emoji, colour, the details its recipes start with and whether its batches have gravity readings. Tags on a recipe sort it further; the sections switch with ← / → like other areas.'),
  F('Batch Book: the method is now steps, written straight on the lines (Enter starts the next one), each with its own photos. Result photos: the first is the recipe\'s picture, shown at the top and on its card.'),
  F('Batch Book: Make this makes the batch its own copy of the recipe, step photos included, to scale (×½, ×2 or any amount), change or swap ingredients and change steps without touching the recipe. The stock check waits until you press Check stock on the batch.'),
]

NOTES['1.38.00'] = [
  F('Batch Book: sections are now books, one tab each, switched with ← / →, a side swipe, or the keyboard browsing other areas have (↓ from the search box onto the tabs, then onto the recipes).'),
  F('Batch Book: drag recipe cards around like Brain Dump notes (hold ⠿). Dropped under another book\'s heading, a recipe moves to that book; select several and Move to sends them to a book at once.'),
  F('Batch Book: Make this is at the top of a recipe. The batch opens straight away, and each ingredient has ✓ In stock and 🛒 Add to list. The first Add to list makes a list for the batch, or pick a list you have; pressing again takes it back off.'),
  F('Batch Book is in the tour.'),
]

NOTES['1.39.00'] = [
  F('Batch Book: the books are a filter bar like Brain Dump\'s, on one line that scrolls sideways, each with its emoji and colour. The bar at the top stays put while you scroll, and each book\'s name and line stay at the top while you scroll through its recipes (with one book picked too).'),
  F('Batch Book: each recipe card has Make and a More menu: copy to clipboard, share, duplicate, print, its own colour, move to another book, archive and delete.'),
  F('Batch Book: share a recipe with someone on your sync server, the same way as lists and notes (by sign-in email; they accept; it shows under Shared with me). Its batches, diary and readings are shared too; photos aren\'t yet.'),
  F('Batch Book: the batches list filters by status (planned, on the go, done), and its rows look like Tasks\' (see-through glass, each in its batch\'s colour).'),
  F('Phones: a side swipe in Batch Book slides only the recipes or batches, and at the first or last book it gives a nudge instead of sliding to the same page.'),
]

NOTES['1.40.00'] = [
  F('Batch Book: pin recipes like Brain Dump notes (☆ on a card, or select several): pinned ones come first in their book, and ★ Pinned in the bar shows them all.'),
  F('Batch Book: ⋯ at the end of the books bar adds, renames, reorders and removes books, as in Brain Dump.'),
]

NOTES['1.40.01'] = [
  B('Batch Book: scrolling down, the next book\'s heading slid over the one above it instead of pushing it up and out, and headings had a background even when not stuck at the top (now see-through, with glass only while stuck).'),
]

NOTES['1.40.02'] = [
  F('Batch Book: press and hold a recipe card to select it; the bar comes up, and then a single press on other cards adds them or takes them out. Esc (or ✕) ends it.'),
]

NOTES['1.41.00'] = [
  F('Batch Book: the batches list is spaced like Tasks, and batches drag into your own order (hold ⠿), or select several to change their status or delete them.'),
  F('Batch Book: a sort menu beside All / Planned / On the go / Done: newest first, oldest first, by name, or Custom, which it switches to by itself when you drag a batch.'),
]

NOTES['1.41.01'] = [
  F('Batch Book: on a phone, press and hold anywhere on a batch to drag it, as with tasks: the others move out of the way and the dotted space shows where it will go.'),
]

NOTES['1.41.02'] = [
  F('Batch Book: in the batches list, press a batch\'s status (Planned, On the go, Done) to change it there and then.'),
]

NOTES['1.41.03'] = [
  B('Batch Book: a batch opened from the batches list now goes back to the batches list with Esc or the back button, not to its recipe.'),
]

NOTES['1.42.00'] = [
  F('Batch Book: a new batch is named after its recipe and the day it was started (like "Mead 28 Sep 2026") instead of "Batch #2". Change the whole name at the top of the batch. Older batches show their recipe and date until you rename them.'),
  B('Batch Book: recipe and batch names at the top of the page are big again on phones.'),
]

NOTES['1.42.01'] = [
  B('Batch Book: a batch\'s recipe heading now just says "Recipe".'),
]

NOTES['1.43.00'] = [
  F('Batch Book: ingredients are written straight on the lines. Press an amount or an ingredient to change it (put a note after a comma, like "honey, local"), type a new one on the last line, or empty one to remove it. Edit still offers units, reordering and pasting a whole list.'),
  F('Batch Book: the ingredients margin is wider, so amounts and units fit.'),
]

NOTES['1.43.01'] = [
  F('Batch Book: no more Edit button for ingredients: change them right on the lines. Type a unit with the amount (like "2 tsp"), and paste a whole list on the last line to add every ingredient at once.'),
]

NOTES['1.43.02'] = [
  F('Batch Book: scale a recipe or a batch to a third (×⅓) as well as a half.'),
]

NOTES['1.44.00'] = [
  F('Batch Book: tasting notes live on each batch (its tasting diary), not on the recipe. A recipe\'s old tasting notes move to its latest batch, or to the first batch you make.'),
]

NOTES['1.44.01'] = [
  F('Batch Book: new batches are named "Recipe - date" (like "Mead - 28 Sep 2026"), and batches named earlier today get the dash too.'),
  F('Batch Book: the first Add to list on a batch creates its shopping list, named after the batch, and says so. Next to the list: "Open the shopping list" and Share, to share it with another sift user.'),
]

NOTES['1.44.02'] = [
  B('Batch Book: the Planned / On the go / Done menu on a batch uses the normal font instead of squashed letters.'),
]

NOTES['1.44.03'] = [
  F('Batch Book: batch statuses have little pictures: 📝 Planned, 🫧 On the go, ✅ Done.'),
]

NOTES['1.45.00'] = [
  F('Batch Book: the Batches button is now a Recipes | Batches switch at the right of the books bar, just before ⋯.'),
]

NOTES['1.45.01'] = [
  B('Batch Book: a book\'s heading stuck at the top now joins the glass bar above it (same glass, no gap, a thin line in the book\'s colour) instead of sitting in its own dark block.'),
]

NOTES['1.45.02'] = [
  B('Batch Book: ingredients and steps share one margin down the page. It moves right a little when an amount needs the room, but only so far.'),
]

NOTES['1.46.00'] = [
  F('Batch Book: import recipes as text. ⋯ → Import recipes, then paste or choose a text file: each recipe starts with "# Name", then Book, Tags and details, its ingredients and its method. Recipes kept elsewhere (notes, photos of cards, websites) can be turned into that text by any AI chat: "Copy instructions for an AI chat" copies what to ask it. Books not set up yet are added.'),
]

NOTES['1.46.01'] = [
  F('Batch Book: in the books editor (Edit books), drag a book by the ⠿ on its left to change the order; the books bar follows once saved.'),
]

NOTES['1.46.02'] = [
  F('Batch Book: "Batches have readings" in the books editor, with the kinds of reading that book\'s batches take (like Gravity, Temperature). On a batch, Readings has a + button for each kind; gravity keeps its OG/SG/FG, chart and ABV, other kinds take what you type (like 21°C). Existing readings stay as gravity.'),
]

NOTES['1.47.00'] = [
  F('Batch Book: a brand new Batch Book starts with books for Cooking, Baking, Cocktails, Soups and Brewing, and eight example recipes to try or delete, including the Aviation and borscht. An empty Batch Book also offers "Add some example recipes". Nothing is added to a book that already has recipes.'),
]

NOTES['1.47.01'] = [
  F('Batch Book: the example recipes include a crusty no-knead white loaf in Baking.'),
]

NOTES['1.47.02'] = [
  F('Batch Book: the Recipes | Batches switch looks like the rest of the books bar (tabs, not pills).'),
  F('Batch Book: a brand new account made on this device gets the example recipes too. Accounts that already existed never do.'),
]

NOTES['1.47.03'] = [
  F('Batch Book: a new Batch Book\'s books are 🍳 Cooking, 🥣 Soups, 🥖 Baking, 🍸 Cocktails and 🍷 Fermentations (with gravity readings), in that order.'),
]

NOTES['1.48.00'] = [
  F('Batch Book: once, on each account, the books go back to 🍳 Cooking, 🥣 Soups, 🥖 Baking, 🍸 Cocktails and 🍷 Fermentations and the example recipes are added (a book of your own with recipes in it stays). It waits until the device has synced, so they only arrive once.'),
]
NOTES['1.49.00'] = [
  F("Batch Book: the starter recipes are now eight of Mat's own (Borscht, Pad Kra Pao, Chicken Green Curry, Bun Cha, Smoked Salmon Pirozhki, Quick Baguette, Aviation, Disaronno Sour). Books that had the earlier examples swap them over once; an example you've made a batch of stays."),
  F('Batch Book import: steps can point at ingredients in curly brackets, e.g. {1/2 butter}, and one not in the list is added to it. Recipes already in the book are skipped. The AI instructions ask for this too.'),
]
NOTES['1.49.01'] = [F("Batch Book: the Borscht starter has Mat's own photo. Books that already had the starters get it too.")]
NOTES['1.49.02'] = [F("Batch Book: Borscht (now spelt that way) has a second photo, of the broth being made.")]
NOTES['1.49.03'] = [F("Batch Book: the Chicken Green Curry starter has Mat's own photo.")]
NOTES['1.49.04'] = [F("Batch Book: two new starters with Mat's photos, Hot Toddy in Cocktails and Pampushki (garlic bread rolls) in Baking. Books that already have the starters get them too.")]
NOTES['1.49.05'] = [F("Batch Book: a new starter, Mat's Coloured Sticky Rice with Mango, with his photo.")]
NOTES['1.49.06'] = [F("Batch Book: a new starter, Anna's Christmas Cake, in Baking with her photo.")]
NOTES['1.49.07'] = [F("Batch Book: a new starter, Mat's Cranberry Sauce (with a splash of port), in Cooking with his photo.")]
NOTES['1.49.08'] = [F("Batch Book: a new photo for the Chicken Green Curry starter.")]
NOTES['1.49.09'] = [F("Batch Book: new books start with the 7 starter recipes that have photos: Borscht, Chicken Green Curry, Pampushki, Christmas Cake, Coloured Sticky Rice with Mango, Cranberry Sauce and Hot Toddy.")]
NOTES['1.49.10'] = [F('Batch Book: while recipes or batches are selected, Shift and click selects every one from the last one you picked to this one (e.g. to delete a run of them).')]
NOTES['1.49.11'] = [
  B("Batch Book: the starter recipes could be added more than once (each device added its own copy before syncing). They now have fixed ids, so extra adds merge into one."),
  F("Batch Book: once per account, the whole book is cleared (recipes, batches, diary entries and their photos) and starts again with the 7 starters, as Mat asked."),
]
NOTES['1.49.12'] = [B('Batch Book: an ingredient like "3 cloves" on its own was read as 3 of the unit clove with no ingredient. It is now 3 cloves (the spice); "3 cloves garlic" still means garlic. Recipes and batches that already had it are fixed once.')]
NOTES['1.49.13'] = [F('Batch Book: no big photo across the top of a recipe or batch. The first result photo is still its picture on the cards, and all of them are under Result photos.')]
NOTES['1.49.14'] = [F("Batch Book: Coloured Sticky Rice with Mango is no longer a starter recipe. A book that got it and hasn't changed it or made a batch of it loses it once.")]
NOTES['1.49.15'] = [F('Batch Book: a recipe\'s or batch\'s photos are a strip across the top, with Add photos and × to remove right there. The first is its picture on the cards.')]
NOTES['1.49.16'] = [F('Tasks: the New task line is always at the top of the list. The 👁 "New task line at the top" switch is gone.'), B('Tasks: a task carried by press and hold showed the tasks under it through itself, and dropped onto another task it covered that task\'s name. It now hides what it passes over, and over a task it shows where it will go: just under that task and its sub-tasks, with room made for it. Aiming at a task\'s name, even one with pills under it, now drops onto it.')]
NOTES['1.49.17'] = [F('Tasks: More… is always the way to a task\'s full panel. On the New task line too: More, then More… adds the task and opens its panel, as for a task already there. The pills under a task being edited, and under New task, are one tidy row (just icons on a phone until something is set), and full screen for a note is a small ⤢ at the right of its line.')]
NOTES['1.49.18'] = [B('Batch Book: the grey hint words in empty lines (Next step, Another ingredient and the rest) were white on the Notebook, Dot journal and Minimal papers with a dark theme. They now follow the paper\'s own ink, as do the status pills. Every Batch Book text colour was checked on every paper and theme.')]
NOTES['1.50.00'] = [F('Lists: an open list works like Tasks. Press and hold an item to move it (the others slide out of the way); drop it onto another item to make it a sub-item, or drag a sub-item down off the end of its group to take it out. On a phone, swipe an item left for More and Tick, right for Delete. Items are cards, or lined paper with 👁 → Lined Paper (and Show margin), with sub-items joined by fine lines and ▾ to fold them away. The new item line is at the top; Enter in an item\'s name opens a new line under it, ↑ / ↓ move between items, Shift+Enter goes into its note. The name, progress, Reset ticks and Hide ticked stay at the top while the items scroll, and with ticked items hidden, one ticked fades away.'), B('Lists: emptying an item\'s name gave an error instead of asking whether to delete it.')]
NOTES['1.50.01'] = [B('Batch Book: an ingredient written with your own words in a step, like {hot chicken stock|hot stock}, showed only the words and not the amount. It now shows "200ml hot stock", scaled with the recipe; own words that already say how much, like "a bit of salt" or "3 small potatoes", show as written.'), B('Batch Book: counted amounts said "3 clove garlic"; they now say "3 cloves garlic".')]
NOTES['1.50.02'] = [F('Batch Book: a new Batch Book starts empty, with just its books. The example recipes (with photos) are added only when asked: Add some example recipes in an empty book, Add example recipes in the ⋯ menu, or Settings > Batch Book. Adding them again never makes a second copy, and brings back any you deleted.')]
NOTES['1.50.03'] = [B('Batch Book: an empty step (from Enter, then leaving it) stayed as "Empty step" and could not be removed. Leaving a step empty now removes it, and Backspace in an empty step removes it and goes back to the step above.')]
NOTES['1.51.00'] = [F('Batch Book: a batch\'s tasting notes are one note on the lined paper, like the Day Planner\'s notes: the toolbar shows once you tap into it, the rest of the page dims, and on a phone it opens full screen. Earlier dated tastings join the note with their dates, and their photos go to the batch\'s photos.')]
NOTES['1.51.01'] = [F('Batch Book: photos are added and removed in Photos at the bottom of a recipe or batch again. At the top they only show small, to look at, and nothing shows there when there are none.')]
NOTES['1.51.02'] = [F('Batch Book: ↑ and ↓ move from line to line in a recipe or batch, as in Tasks and the Day Planner: name, description, details, ingredients, steps (line by line in a long one), readings and diary. Enter moves on from an amount to its ingredient and then to the next line, and Backspace in an empty last line goes up. The line being written in has no box around it, just a light tint, like writing on the paper.'), F('Tasks, Lists and Day Planner: ↑ and ↓ in a note that wraps onto several lines now move line by line before going to the next item.')]
NOTES['1.51.03'] = [B('Tasks and Lists, lined paper: the new task (or new item) line is always the height of one plain line, even when the tasks under it have notes or pills.')]
NOTES['1.51.04'] = [B('The blue background\'s light in the top corners now fades out smoothly, with no visible edge where it ends. It is just as bright at the corner as before.')]
NOTES['1.51.05'] = [B('Tasks and Lists, lined paper: editing a task or item lights its whole line once, the same as the new task line, instead of the line plus a second shade on the name.')]
NOTES['1.51.06'] = [F('Tasks, lined paper: the extra empty ruled lines under an empty list are gone, and so is their option (Show additional lines when list is empty).')]
NOTES['1.51.07'] = [F('Tasks and Lists: dragging an item with sub-items (or several selected) carries the real rows, tick boxes and all, as one pane of frosted glass instead of plain coloured blocks. Cards get a faint light along their top edge, and on lined paper the rows of an open list now touch like Tasks rows.')]
NOTES['1.51.08'] = [B('Tasks and Lists: a drag could get stuck after lifting (the dashed box stayed and the row did not follow until the next touch). A lifted row now follows the finger wherever its touch goes, and a drag whose end never arrived is put down before the next one starts.')]
NOTES['1.51.09'] = [B('Tasks and Lists: dragging an item up onto another one (to make it a sub-item) stopped following the finger and jumped back below it. The item now always follows the finger, and the item it will go under gets a dashed outline.')]
NOTES['1.51.10'] = [F('Tasks and Lists, lined paper: the ruled lines run the full width, as on real paper, past the margin and under the tick boxes.')]
NOTES['1.51.11'] = [B('Tasks and Lists: dragging is back to how it placed items before 1.49.16 (the middle third of an item means "under it"), and while an item is over another one to go under it, no empty gap is left in the list: the dashed outline is the only thing saying where it goes.'), B('Ctrl+Z undoes the last thing done even with the cursor in the New task line (or any box nothing has been typed in yet); before, it did nothing there.'), F('The ripple when pressing and holding an item starts only once the press is a hold, fading in as it spreads, so a quick tap into an item shows nothing.')]
NOTES['1.51.12'] = [F("Tasks, a task's full panel: the details that have been filled in (time needed, dates, repeats, priority and so on) look switched on, lit up like a chosen pill, so what's set stands out from what isn't.")]
NOTES['1.51.13'] = [B('Notes: a note whose title is shortened from a long first line no longer shows a capital second letter ("Ruby class" showed as "RUby class"). Only the first letter is made a capital, as intended.')]
NOTES['1.51.14'] = [B('Tasks and Lists: the first press and hold after opening the page works again. A sync arriving just then redrew the list under the finger; now it waits until the item is let go.'), B('Dragging an item back down after holding it over another no longer makes the item below jump down and back up.'), F('Carried items, alone or in a group, are see-through glass: what they pass over shows through, lightly frosted, and in Chrome slightly bent as through real glass.'), F('The press and hold ripple starts straight away again, as in 1.36.')]
NOTES['1.51.15'] = [F('Pressing and holding an item sends rings out from your finger like ripples on water, each with a bright crest, bending what they pass over (most in Chrome). The shading under them is lighter.')]
NOTES['1.51.16'] = [F('Carried items are the see-through blue of 1.36 again, now frosted (and in Chrome still slightly bent), and the press and hold shading is that same colour. The water rings are faint and soft.')]
NOTES['1.51.17'] = [F('Carried items are a little more see-through, and lines under them stay straight: the glass only frosts and, in Chrome, splits colours a little at edges. A carried group is one block of glass with one edge round the outside. The water rings are softer and fainter.')]
NOTES['1.51.18'] = [F('A lifted item turns its slight tilt in smoothly, and when let go it glides into its place and straightens, rather than snapping.')]
NOTES['1.51.19'] = [B('Tasks and Lists: an item dragged and put back where it was no longer says "Moved" with Undo, and adds nothing to undo.')]
NOTES['1.51.20'] = [F('Picking an item up gives it a springy wobble: it swings past its tilt, back and again, settling at the tilt. Putting it down, it wobbles straight the same way.')]
NOTES['1.51.21'] = [F('Carried items are less blue and more see-through; the press and hold shading and its rings match.')]
NOTES['1.51.22'] = [F('Carried items look a little more like glass: more frosted, a brighter edge, and (in Chrome) a little more colour split, while staying light and see-through.')]
NOTES['1.51.23'] = [B('Tasks and Lists: the dashed outline of where a carried item will land stays the item\'s own height once it moves (it had grown taller, over the rows around it, from the item\'s tilt).')]
NOTES['1.51.24'] = [B("Phones: in the full-screen note editor, the formatting toolbar sits under the note's name and Done, so iPhone Safari's own floating ↑ ↓ ✓ bar (iOS 26) no longer covers it.")]
NOTES['1.51.25'] = [B("Phones: the full-screen note editor's toolbar is back at the bottom by the keyboard; on iPhones with iOS 26 it sits just above Safari's own floating ↑ ↓ ✓ bar, so that no longer covers it.")]
NOTES['1.51.26'] = [F("Day Planner, Bring in from tasks: ✓ Did it ticks off a task that's already done (with Undo, and a closing comment if you like), next to Claim for today.")]
NOTES['1.51.27'] = [F("Batch Book: lots of tags no longer fill the top of the page. They sit on one line that scrolls sideways (a chosen tag comes first), and All ▾ drops them all down over the recipes.")]
NOTES['1.51.28'] = [F("Batch Book: 📖 Recipes / 🧪 Batches sit up by the search, so on a phone the books have the whole line under it.")]
NOTES['1.51.29'] = [B("Day Planner, Bring in from tasks: For today (or the day's name) at the top, and a task already in the day shows 📅 Today, its words in the middle of the pill.")]
NOTES['1.51.30'] = [B("Day Planner, Unfinished from earlier days: → Bring to today (or the day's name, never \"this day\"), and Bring the rest to today; Bring in from tasks says the day's name too.")]
NOTES['1.51.31'] = [F("Day Planner: Bring in from tasks and Unfinished from earlier days are cleaner: one line per task with a few muted words and just Claim (or Bring to today), ✓ Did it and Archive (or Let it go); no notes, no Now / Next / Later. What's in the day's plan already is counted in a green strip at the top instead of offered again.")]
NOTES['1.51.32'] = [B("Day Planner, Unfinished from earlier days: no old time under an item; brought to today it's untimed anyway.")]
NOTES['1.51.33'] = [B("iPhone and iPad: a side swipe starting at the screen's edge no longer goes back or forward a page in Sift on the Home Screen (it was only stopped in Safari).")]
NOTES['1.51.34'] = [B("Day Planner, Bring in from tasks and Unfinished from earlier days: each one is in its own box again; 🗑 Delete sits in the box's top corner, away from the other buttons; and the buttons for everything at once are a box of their own (All 2 at once), so nothing wraps.")]
NOTES['1.51.35'] = [B("Day Planner: Bring in from tasks and Unfinished from earlier days open without a blue focus ring on their first button (the green strip, or a 🗑).")]
NOTES['1.51.36'] = [B("A long link or unbroken word wraps inside its box instead of running off the side: a task's pills and note while you edit it, Where things are's items and notes, and Batch Book's ingredient picks (with …).")]
NOTES['1.51.37'] = [F("Web addresses in your text (https://…, www.…, or example.com/page) show as links in notes and Batch Book steps. The first tap or click on one, there or in a title or name, asks: Open ↗ or Edit text. While you're writing in it, a tap just moves the cursor (Ctrl/⌘ + click still opens it).")]
NOTES['1.51.38'] = [B("Day Planner, Tasks: a task's name comes first. A short name keeps its pills beside it; a longer one has them on the line under it, and a name over two lines shows two, fading at the end (all of it while you're writing in it). On a computer, ⋯ shows over the end of the line instead of taking room from the name.")]
NOTES['1.51.39'] = [F("Moving things: Esc while dragging puts it back where it was, and nothing is saved (Tasks, Lists, Find Things, Contacts, Brain Dump, Batch Book, the Day Planner's moving and stretching, orders in Settings)."), B("A press let go of just off the list no longer picks the row up a moment later with nothing held; a drag whose release was missed puts the row back. Phones: a finger held in the text you're typing in moves the cursor as usual, instead of lifting the row; and a row being edited doesn't swipe, so its pills slide freely.")]
NOTES['1.51.40'] = [F('Sift has an About page and a privacy policy, linked at the top of Settings. Google Calendar asks only to read your events (not your calendar settings); the first Connect after this asks Google again.')]
NOTES['1.51.41'] = [F("Tasks and the Day Planner: clicking into a task's note shows its quick edit pills under it too, in every spacing (as Shift+Enter does), and the note isn't shown a second time. Tasks, Compact spacing on a computer: a task's 📝 stays just after its name while you edit the name, and pressing it goes into the note."), B("Tasks: after Add note, one press on More… or a pill is enough (it took two). Shift+Enter after changing a task's name no longer loses the note it opens. Alt+Enter in a name opens its panel and leaves the cursor in the name however you got there, so Alt+Enter again closes it. With lined paper on a computer, an open task's panel spans the whole row, tick box included.")]
NOTES['1.51.42'] = [F("Every message at the bottom has a small ring at its start that runs down over the time it stays, so you can see how long is left to press Undo.")]
NOTES['1.51.43'] = [F("Ticking something off is happier: a gentle wave runs along it, its letters and pills bobbing as it passes, a soft blue light going with it and a line drawn through its name, then it fades a little and folds away (Tasks, and the Day Planner's tasks; a scheduled item stays in its time, crossed out). Several ticked at once go one after another. The tick box stays still, so you can untick it.")]
NOTES['1.51.44'] = [F("Tasks, editing a task in place: More sits at the far right of the task's line, where ⋯ was (no ⋯ while editing), with ✓ Done before it on a laptop. Pressed, it stays in the same place as More (full), which opens the full panel, and More… is no longer at the end of the pills. Pressing a bare part of the line right of the name puts the cursor at the end of the name. In Compact spacing the 📝 sits a little further from the name."), B('On iPhone, the row of pills under a task being edited could be pushed up and down a little as well as sideways.')]
NOTES['1.51.45'] = [F("Contacts: + New contact is a button at the top left, as in Contracts and Batch Book (+ New case on the Cases tab), rather than in the ⋯ menu. On a phone the tabs sit under it.")]
NOTES['1.51.46'] = [F("Tasks: a Tasks | Projects switch at the top left, as Batch Book's Recipes | Batches, instead of Projects being in the ⋯ menu. Projects shows each project and + New project; a project's page goes back with ‹ Projects. All tasks is the All tab after Done. On a phone the list tabs sit under the switch.")]
NOTES['1.51.47'] = [F("Tasks have no ⋯ button any more. A task's full panel is its More pill, then More (full), which now shows its shortcut: Shift+Enter in the task's name, pressed a second time (on a phone, swiping the task still offers More too).")]
NOTES['1.51.48'] = [F("Tasks, with a mouse: the ⋯ is back as a More button, shown only while the pointer is over a task you're not editing; it opens the task's full panel.")]
NOTES['1.51.49'] = [F("Tasks, with a mouse: the More shown on hover now does what More does while editing: it goes into the task's name with its pills and note showing, and More (full) there opens the full panel.")]
NOTES['1.52.00'] = [F("Tasks, a project's page looks like an open list: ‹ Projects, a colour dot to change its colour, its name, then its progress, ⚑ Aim date and + Milestone. At the end: Pause, Mark finished, Archive project and Delete project (its tasks and milestones go with it, and come back with it from Archive or the Bin). Finished projects move under Finished on the Projects page; paused ones show Paused. Each milestone heading has a ⋯: Rename (and aim date), Done, move up or down, Delete (its tasks stay, under No milestone).")]
NOTES['1.53.00'] = [F("Share a project with someone on your sync server: open it in Tasks, Projects and press 👥 Share. Once they accept (under Shared with me on their Projects page), you both see and change its tasks and milestones: add, tick, rename, move. A task moved out of the project leaves it for both of you. Their card says who shared it; Leave takes it off their devices. Tasks that aren't in a project stay private.")]
NOTES['1.53.01'] = [B("Day Planner schedule: a long name comes first, its pills on the line under it (starting under the name), two lines at most with the rest fading out; a short name keeps its pills beside it. A name of exactly two lines no longer fades.")]
NOTES['1.54.00'] = [F("Tasks: move tasks into a project. Choose several (their ⠿), then Move ▸ Project… in the bar at the bottom: your projects open as pills just above it (the choice stays until you pick one), with No project and + New project. Sub-tasks go with them. One task on its own: while editing it, the 📁 Project pill does the same.")]
NOTES['1.54.01'] = [F('Tasks: Show / hide done is gone from the ⋯ menu. It only ever worked on the All tab and a project\'s page, which have their own Show done button at the end; Done has its own tab.')]
NOTES['1.54.02'] = [F("Tasks (projects too) and the Day Planner's tasks: one place at the far right of a task's line goes More, then More (full), then ✓ Close once its panel is open, so the same spot takes you in and back out. All three are green. The panel's footer starts with + Sub-task (Tasks) and no longer has Close. Day Planner: the ⋯ is a More on hover that goes into the task with its pills, and More (full) is at the end of its first line instead of at the end of the pills."), B("On iPhone, after putting the keyboard away with its ✓, a task stayed being edited (its More still showing) and a tap below it went straight back into it.")]
NOTES['1.54.03'] = [B("On iPhone, tapping outside a task being edited didn't stop editing it: the cursor and keyboard stayed in it (only the keyboard's ✓ worked). A tap on the name's own line off the text no longer keeps you in it on a phone either (that's for a mouse).")]
NOTES['1.54.04'] = [F("Tasks: a task is either on a list (Task Dump, Now, Next, Later) or in a project, not both. Moving it into a project takes it off its list, and moving it onto a list (Move, its List pill or panel) takes it out of its project, sub-tasks with it. All still shows everything.")]
NOTES['1.54.05'] = [F("Projects: a side swipe (or ← / →) on a project's page goes back to Projects, and on Projects goes back to Tasks, with the Tasks or Projects pill pulsing where you land. A milestone's ⋯ is now a clear button beside its name, and the name itself opens the same menu (Rename, Done, Delete).")]
NOTES['1.54.06'] = [F("Tasks: Move ▸ Project… (and a task's 📁 Project pill) now lists projects others share with you too, marked 👥 with their name. Moving tasks into one takes them (sub-tasks too) out of your own tasks and into their project, where you both see them. Undo brings them back. A task's photos and comments don't move with it yet.")]
NOTES['1.54.07'] = [F("Tasks: a task's Project choice in its full panel also lists projects shared with you (under 👥 Shared with me), and picking one moves the task into that project, as Move ▸ Project… does.")]
NOTES['1.54.08'] = [F("Shared projects: comments on their tasks are shared too, so everyone in the project sees them (the ones written before this go up once). Moving tasks into a project someone shares with you takes their comments along. Photos don't travel between accounts yet.")]
NOTES['1.54.09'] = [F("Sharing: no more yellow \"shared this with you\" notice. Something shared with you (a project, list, note, recipe or someone's day) shows 👥 in its title instead, as it does for the person who shared it. Tap it to see who shared it and when, who else has it, and to Leave. For the person who shared it, 👥 still opens the Share sheet (now on a shared recipe's page too).")]
NOTES['1.54.10'] = [F("Lists and Find Things' things work like Tasks: the ⋯ is a green More on hover that goes into the item; while editing, More sits at the far right of its line (Lists: More, Shift+Enter, straight to its note and files; Find Things: More (full), its Quantity pill staying under it); with the panel open that place is ✓ Close, and the panel's footer no longer has Close. With a mouse, clicking anywhere on an item's line, right of where its text starts, goes into the text at its end (Tasks, Lists, Find Things, the Day Planner), in every spacing.")]
NOTES['1.54.11'] = [F("Find Things: an open box looks like a box. The top (label, name, where it lives, notes) is a lid in the box's colour, the label is a black embossed strip like an old labelling machine's, and the contents sit sunk inside it.")]
NOTES['1.55.00'] = [F("Sharing: photos and files on shared things are shared too: on a shared project's tasks and their comments, on shared lists, notes and recipes. Ones added before go up once. Moving tasks into a project someone shares with you takes their photos along. Needs the sync server updated first.")]
NOTES['1.55.01'] = [F("Lists: the green More that shows when you hover over an item opens its panel (note and files) straight away. To edit the item's text, click its line.")]
NOTES['1.55.02'] = [F("With a mouse, the wheel over any row that scrolls sideways (filter bars, tabs, pill rows) scrolls that row. At its end the page scrolls as usual.")]
NOTES['1.55.03'] = [B("Batch Book: a recipe card's ⋯ menu near the top or bottom of the screen ran up under the books bar and got mixed up with it. A ⋯ menu now always stays clear of the top bar and any bar stuck at the top, and scrolls if it's taller than the room it has.")]
NOTES['1.55.04'] = [F("Green means open or close: a note's full-screen ⤢ button is green like More and ✓ Close, and so is Done in full screen.")]
NOTES['1.55.05'] = [F("Tasks and the Day Planner: Shift+Enter while writing a task's note in quick edit (or in Add note) opens its full panel, as it does from the task's name, and what was typed in the note is kept.")]
NOTES['1.55.06'] = [B("Tasks and Projects: a task ticked off got its wave and folded away, but its name didn't fade first (only its pills did).")]
NOTES['1.55.07'] = [F("An open list and a box in Find Things take the arrow keys like Tasks: ↓ starts editing (the Add items line at the top of a list, a box's first thing), ↑ / ↓ move from item to item while editing, and Shift+↑ / ↓ select items. No blue browsing box there any more; it stays for pages of cards.")]
NOTES['1.55.08'] = [B("A list's colour now shows the way a project's does, whatever the Look: a coloured edge along the top of its card, down the left of the open list's head, and its progress bar in its colour. Before, it only showed with Look: Multicolour.")]
NOTES['1.55.09'] = [F('Find Things: "+ New box", "+ New group" and "+ New life area" are buttons at the top left, like New in the other areas. "+ New box" asks which group it goes in. The ⋯ menu keeps only the rarely used things: Rename life area, Import, Export and Show Archive or Bin.')]
NOTES['1.55.10'] = [F('Tasks > Projects: "+ New project" is a button at the top left, beside Tasks | Projects, like New in the other areas, instead of a dashed square at the end of the projects.')]
NOTES['1.55.11'] = [F('Scans, Contracts and Batch Book: the search box looks like the one in Brain Dump and Find Things, with a ✕ to clear it while there\'s text.')]
NOTES['1.55.12'] = [F('Day Planner: a ⋯ menu at the top right, like the other areas, holds Reset this week to this page\'s paper, Reset all pages to today\'s paper and Clear this day…. The "Housekeeping:" line at the bottom of the day is gone.')]
NOTES['1.55.13'] = [F('Every selection bar takes the same keys as Tasks, shown on its buttons: A Archive, D Delete, Ctrl+Enter Done (Tick in Lists). The Day Planner\'s bar has Archive too.')]
NOTES['1.55.14'] = [F("A note's green full-screen ⤢ button shows its key, Alt+Enter, on the note's toolbar (Brain Dump's new note, a note being edited, and every other note with a toolbar). Once full screen it shows Esc, and so does Done.")]
NOTES['1.55.15'] = [F('Esc on an open list, project or box: the first Esc leaves the Add items box (adding what\'s typed), the next goes back. The back button shows Esc while nothing is being typed, on every opened page Esc goes back from.')]
NOTES['1.55.16'] = [B('Contacts: a long email or web address in a card\'s name ran over into the next card, the "From ..." line showed its link as raw text instead of a tappable link, and "What was this?" showed on contacts that already had words with their number. A task\'s or Day Planner item\'s 📝 hover text showed links the same raw way.')]
NOTES['1.55.17'] = [B("Batch Book: recipe cards were different heights, following their photo's shape. Every card is now the same height, with its photo cropped to a square. A tall photo on a Scans card no longer makes the card taller either.")]
NOTES['1.56.00'] = [
  F('Find Things: choose several boxes by pressing and holding one, then tapping more (Esc or the bar\'s ✕ stops), or with Shift+arrows while browsing boxes with the keyboard. The bar moves them to another group, colours, archives (A) or deletes (D) them.'),
  F('Find Things: the life areas look like the other switches (Tasks | Projects), with a ⋯ after them to rename, move or delete the one shown. Each group has a ⋯ by its name to rename it, move it up or down, or delete it. Deleting one with boxes in it asks first, and it goes to the Bin with everything in it, to be put back together.'),
  F('Press and hold to select now works on Brain Dump notes and Contacts too, as on Batch Book\'s recipes; Shift+arrows select while browsing their cards.'),
]
NOTES['1.56.01'] = [F('Find Things: in a box, the selection bar has Move to box… to put the chosen things (with their sub-items) into another box, at its end. Tap the cube by a thing to choose it; Undo puts them back.')]
NOTES['1.56.02'] = [F("Ticking something off is more of a moment, the same in Tasks, Projects, the Day Planner and Lists: the tick box springs and sends out a ring, the letters hop higher as the wave passes, the light is brighter and the line through is bolder, then it fades and folds away. Lists now get the wave too.")]
NOTES['1.57.00'] = [
  F('Brain Dump: a note\'s → Task, Plan it and → Find Things are in its ⋯ menu instead of pills along the bottom, which keeps Archive and ⋯. With notes chosen (press and hold one), the bar\'s Move ▸ opens out to → Tasks, Plan it… and → Find Things… for all of them.'),
  F('Find Things: each box shows a ⠿ in its corner on hover (as Batch Book\'s cards do); clicking it chooses the box.'),
]
NOTES['1.57.01'] = [F('Find Things: the life areas are a filter bar of underlined tabs, like Brain Dump\'s and Tasks\', with the ⋯ at its end; ← / → switch between them.')]
NOTES['1.57.02'] = [B("Key hints on buttons (Alt Enter on a note's full-screen ⤢, Ctrl Enter on Save, Esc on ‹ Lists and the rest) sat a little low in their pill. They're centred now, everywhere.")]
NOTES['1.57.03'] = [F('Find Things: the ⋯ after the life areas, and the ⋯ by each group\'s name, open the same sheet as Brain Dump\'s types: add, rename, drag to reorder or remove life areas or groups.')]
NOTES['1.57.04'] = [F('Find Things boxes and Contacts cards: the ⠿ now sits in the top left corner, as on Batch Book\'s recipe cards, with the name moved over to make room. On a computer it shows when you point at the card; on a phone it is always there.')]
NOTES['1.57.05'] = [F('On a phone, swiping sideways on an open box goes back to the boxes, as swiping on a project goes back to Projects. The same swipe goes back from an open list, contact, case, recipe, batch, scan or contract.')]
NOTES['1.57.06'] = [F('Find Things: in an open box, Add items is now at the top of the contents, as in Tasks and Lists, with an Add button beside it.')]
NOTES['1.57.07'] = [F('Find Things: an open box\'s Add items is a single line in line with the things in it, with a faint cube on its left, instead of a box.')]
NOTES['1.57.08'] = [F('Find Things: the line at the top of an open box now just says Add (change it in Settings, Your words).')]
NOTES['1.57.09'] = [F('Find Things: scrolling down a long box keeps its top in view: the back button, the search and the lid with its label stay at the top of the screen.')]
NOTES['1.58.00'] = [F('Find Things: the ⋯ at the end of the life areas bar opens one Life areas / groups sheet, with each life area\'s groups indented under it. Hold and drag to move them, drop one onto a life area (or press Tab) to make it a group there, and drag it back out (or Shift+Tab) to make it a life area. The ⋯ beside each group name has gone.')]
NOTES['1.58.01'] = [F('Find Things: box cards list what is inside as running text, each thing after a small cube, so many more fit; 👁 Spacing now makes the boxes smaller (Tight) or bigger (Loose); + Add item on each box is bigger and always there; the dashed + New box tiles are gone (use + New box at the top); the whole top of the page (+ New, search, life areas) stays in view while scrolling.')]
NOTES['1.58.02'] = [F('Find Things: an open box keeps all of its top in view (label, where it lives, notes), and only its things scroll. Notes shows once the box has one: + Add note. A box can have a photo: + Add photo on the lid, or drop one on it. The top is tighter on phones.'), F('Tasks: a project\'s top (name, progress, + Milestone) stays in view as its tasks scroll, as an open list\'s does.')]
NOTES['1.58.03'] = [F('Tasks, Projects and Contacts: the top of the page (+ New, the tabs, 👁 and ⋯) stays in view while scrolling, as in Find Things and Batch Book.')]
NOTES['1.58.04'] = [F('Find Things: things in an open box move as tasks do: press and hold anywhere on one and drag it; drop it onto another to put it inside. A thing\'s quantity (×3) now sits on the left, before its name.')]
NOTES['1.58.05'] = [F('Find Things: a box\'s Notes example now reads "e.g. Clear 9-litre box".')]
NOTES['1.58.06'] = [F('Day Planner: More on a task goes straight to its full panel, with no row of pills under the name first, and the panel no longer has start and end times (drag it onto the schedule instead). More no longer covers the task\'s time pill.')]
NOTES['1.58.07'] = [B('Find Things: scrolling an open box on a phone, the lid slid part way under the search bar before stopping, and turned darker once it stuck.')]
NOTES['1.58.08'] = [B('On iPhone, typing near the bottom of a long page (a new task, a list or a box) slid the pinned top off the screen and left the bottom tabs floating above the keyboard. The top now stays and the tabs hide while the keyboard is up.')]
NOTES['1.58.09'] = [F('Day Planner schedule: a task edits as in Tasks. More shows its note, ready to change, and its Energy and time pills under the name, then More (full) opens the full panel. Its own time and note pills are hidden while it is being edited. Tasks under Tasks still go straight to the full panel.')]
NOTES['1.58.10'] = [F("Contacts' Recent, Directory and Cases are underlined tabs on their own row, like Tasks' and Brain Dump's filters, instead of pills. Scans' kinds, Contracts' views and Tidied's areas are the same underlined tabs.")]
NOTES['1.58.11'] = [B('Day Planner: on a task with a note, More covered its time or 📝 pill, whatever the Spacing.')]
NOTES['1.58.12'] = [B('The "A new version of Sift is ready" banner sat underneath a selection bar, and toasts such as Undo could sit on top of the banner. They now stack: selection bar, then the banner above it, then toasts above both, in every area.')]
NOTES['1.58.13'] = [B('Brain Dump: a note starting with a link (to a task, note or contact) showed part of the link as raw text under its title, like "e](sift:tasks/…)". A case\'s notes and comments in Contacts showed links the same way.')]
NOTES['1.58.14'] = [B('Brain Dump on iPhone: pressing and holding a note started text selection (Copy / Look Up menu and a stray "Make contact" pill). Holding a card now only selects it, in Brain Dump, Contacts, Find Things boxes and Recipes.'), B('A selected card now shows a clear accent ring, the same as Batch Book, in Brain Dump, Contacts, Find Things boxes and Recipes.')]
NOTES['1.58.15'] = [B('Day Planner, Tight spacing: a task\'s 📝 no longer drops onto a line of its own under a longer name. Its pills stay together, beside the name or all under it.')]
NOTES['1.59.00'] = [F("What's new: after pressing Reload on \"A new version of Sift is ready\", a sheet lists what changed since the version you had, one line each, with Show me to go to it and make it pulse. Close it (Esc, tap outside) or Save to Brain Dump for later. Settings: Show update info turns it off; What's new shows it again.")]
NOTES['1.59.01'] = [F("Lists page: Lists and Templates (and Shared with me) are underlined tabs at the top that stay in view, like Tasks' and Contacts', instead of plain headings. The + New pill makes whichever the tab shows."), B("On an iPhone, Scans' and Contracts' 👁 and ⋯ dropped onto a line of their own, and Lists' ⋯ did too. They stay on the first line now, with Scans' and Contracts' search under it.")]
NOTES['1.59.02'] = [F('Find Things on a phone: Share, 👁 and ⋯ stay on the first line with + New box, as in Scans and Contracts; + New group and + New life area slide sideways beside it.')]
NOTES['1.59.03'] = [F('New app icon: a hand sifting golden sand under a rainbow, on the iPhone Home Screen, when installed, in the browser tab and on the About and Privacy pages. An iPhone keeps the old icon until Sift is removed from the Home Screen and added again.')]
NOTES['1.60.00'] = [F('Lists page: list and template cards work like Find Things\' boxes and Batch Book\'s recipes. Press and hold a card to choose it (then tap others to add them) for Colour, Archive or Delete; hold its ⠿ to drag it into any order; opening a list zooms out of its card and going back shrinks it in again. Lists shared with you zoom open too.')]
NOTES['1.60.01'] = [F('Day Planner: typing a new task on the schedule, or on the New task line, shows More at the right as soon as you type, as in Tasks (Shift+Enter does the same). On the schedule it adds the task and shows its note and pills; under Tasks it opens the full panel. More now sits in the middle of the line, inside its edge.')]
NOTES['1.60.02'] = [B("On Windows the key labels on buttons (Alt Enter on a note's full screen button, Ctrl Enter on Save, Esc on back and Close buttons, the selection bar's keys) sat below the middle of the button; every button showing a key now centres its text, icon and keys.")]
NOTES['1.60.03'] = [F('Day Planner: a task on the schedule has Time and Until again in its full panel, to set an exact start and end. Tasks not yet on the schedule still get their time by being dragged onto it.')]
NOTES['1.60.04'] = [B('Day Planner: Esc closes a task\'s full panel again after opening it with More (full) or More.')]
NOTES['1.60.05'] = [F("Day Planner: ↓ Bring items in (where Bring in from tasks was) gathers everything waiting for the day in one sheet: From Tasks, Earlier days (unfinished items) and Google Calendar. The boxes above the schedule are gone; a small number on the button says how much is waiting. Not today takes anything out of the way for that day only. A calendar event goes onto the schedule at its time or into the day's tasks. Google Calendar is connected from the sheet, and Calendars chooses which of your calendars show. A down day's reminder is in the sheet, and a down day says so under the date.")]
NOTES['1.60.06'] = [F("What's new: each update is headed with the date and time it went live, and ‹ Older and Newer › (or ← / →) step back and forward through every update there has been. Settings, What's new opens on the newest update.")]
NOTES['1.60.07'] = [F("Pages with attached photos and files redraw faster: each file is looked up once, not on every redraw.")]
NOTES['1.60.08'] = [B("Alt+Enter opens a note full screen whenever its ⤢ button shows Alt Enter, wherever the cursor is (a task's name, a button, nowhere), not only from inside the note. The hint only shows where the key will do that: on a row with no panel open, Alt+Enter still opens the panel, and no note shows the hint.")]
NOTES['1.60.09'] = [B('Day Planner: in Bring items in, ticking a calendar on or off under Calendars no longer swaps the events for "Calendar not loaded" for a moment and shifts the sheet about; the events stay (faded) while fetched again, after the ticking stops. The list of calendars kept on the device also stays on show if fetching it fails.')]
NOTES['1.60.10'] = [F("Updates download about 380 KB less: the 192 and 512 app icons are no longer fetched again with every update, only when adding Sift to a home screen.")]
NOTES['1.60.11'] = [B('Day Planner: Achievements no longer ends with a full stop ("Five and counting", "Everything has been achieved so far").')]
NOTES['1.60.12'] = [B('Settings: "Erase all data on this device" is now "Erase everything stored at" followed by the web address, and it and its confirmation say plainly that only this web address in this browser is erased: Sift at any other address (the live app, a test copy), in another browser or on another device keeps its data.')]
NOTES['1.60.13'] = [F("Settings, Sync: Sign in, Create account, Set new password and Change password are the forms' own submit buttons, so browsers (Safari, Chrome, Edge, Firefox) offer to save the email and password and fill them in next time; Chrome and Edge are asked directly after it works. Enter in the password box signs in.")]
NOTES['1.60.14'] = [F("The tour is now a choice of short, hands-on tours: Get your life in order (Tasks and projects, the Getting Things Done way: capture first, sort later), Write it all down (Brain Dump, and why it beats Apple Notes and Notepad), Plan your day on paper (Day Planner), and quick ones for your digital filing cabinet, your Recipe Archive, Lists, Find Things, Projects, the keyboard and making Sift yours. Most steps have a Try it: the tour notices when you've done it and moves on. While a tour runs, Sift is filled with example things (notes with photos and categories of their own, tasks, a project, Day Planner items, lists, boxes, receipts, recipes and more), fetched only when a tour starts, kept on the device only (never synced, never in History) and cleared away when it ends, however it ends; anything made by hand stays, and the Tasks tour has you tidy away its practice tasks. Projects and the keyboard tour can be saved to your Next list for later. Settings, Take the tour opens the choice; Reset the tours starts them all afresh.")]
NOTES['1.60.17'] = [F("Tasks: ticked-off tasks move to the Archive by themselves after 30 days (Settings → Tasks: 1 week to 90 days, or never), so Done only shows the last month. A project's tasks stay with the project."), F("Tasks: a new task is always highlighted, and on a computer the cursor is always in New task on arriving; the two 👁 switches for these have gone. Tasks starts on Tight spacing for anyone who hasn't picked one.")]
NOTES['1.60.27'] = [F("The new tours (see 1.60.14) and the Tasks changes (see 1.60.17), released together.")]
NOTES['1.60.28'] = [F("Tours: drag a tour card by its top row, and it stays where you put it for that step. On a phone the first step of the Tasks tour opens the keyboard with the cursor in New task, and says to tap ✓ (or Done) on the keyboard rather than Add. A tour saved for later says it's on your Next list, which flashes, and that it can be moved to Now or Later.")]
NOTES['1.60.30'] = [F("Selection bars: an opened Move (Tasks, Brain Dump), Move to or Status (Batch Book) and the buttons it opens share one shaded pill, so it's clear they came out of it. On a phone the bar slides along so all of them show.")]
NOTES['1.60.29'] = [F("Tasks tour: the step about a task's green More button says it only appears once a task is tapped (on a computer, pointed at). The Repeating tasks step is gone; the Tips step now explains repeating tasks, with Put the bins out every week as the example.")]
NOTES['1.60.31'] = [F("Tasks tour, Sort a couple and Tidy up your practice tasks: the tour card sits low, just above the Selections bar, so the list shows above it. Once a task is chosen the Selections bar is outlined in yellow with a Selections bar label and arrow. Sort a couple shows one thing to do at a time and says the bar scrolls sideways to show Now, Next and Later; Tidy up says to drag the bar to reach Delete at its end.")]
NOTES['1.60.32'] = [F("Tours: the Tasks tour's Done step outlines the Done tab snugly (no longer over the tabs either side), and a tab row that scrolls sideways brings the tab into view. The Projects step, the last on a phone, sits at the bottom of the screen. End tour early is a proper button on every step; a step offering a tour for later puts Save for later and Skip on their own row, above Back and End tour early.")]
NOTES['1.60.33'] = [F("Tours: the View settings steps in the Tasks, Brain Dump and Day Planner tours no longer open the View menu for you. The card first points at the View button (the eye) and asks you to tap it; once the menu is open it points at what to try, with the View button outlined in dashes (the dashed outline that spanned the whole Tasks list is gone). The Tasks spacing step is rewritten: it is about your task list and the three spacings in View. The tour card keeps clear of an open View or ⋯ menu instead of covering it, and a menu you opened stays open if the page is redrawn under it.")]
NOTES['1.60.34'] = [F("Tours: the tour card is placed as low as it can go on every step, just above where the Selections bar is (or will be), centred on a phone and to the right with a keyboard, so what the step points at shows above it; the page scrolls what it points at clear of the card. When the low place would cover an open View or ⋯ menu, the card goes under, over or beside it instead.")]
NOTES['1.60.35'] = [F("Tours on a phone: the steps where you type (Tasks: Add a task and the Task Dump step; Brain Dump: Empty your head; Day Planner: Day focus) no longer put the cursor in the box, so the keyboard doesn't open over the tour card at the bottom of the screen. The card says to tap the box first; with a keyboard and mouse the cursor still goes straight there.")]
NOTES['1.60.36'] = [F('The privacy policy and About page describe Google Calendar as it is now: Bring items in, and the calendars you choose.')]
NOTES['1.60.40'] = [F("Projects: a task in a shared project can be given to anyone sharing the project. The People choice in the task's panel (under More) lists them first, by name (you as Me), then your contacts, and the task shows 👥 and their name for everyone sharing it.")]
NOTES['1.60.41'] = [B("Settings: when the browser filled in a saved password or address, a keyboard shortcut handler hit an error. Shortcut keys now ignore those fill-ins.")]
NOTES['1.60.42'] = [B("Projects: the view menu at the top of an open project drew underneath the project's name bar (and its Shared with pill). Any menu open in a page's top bar now lifts that bar above the other bars on the page, in every area.")]
NOTES['1.60.44'] = [F("Sharing: set your name (first name, last name, and a username unique on your sync server; all optional) under Settings, Sync, Your name. It's asked for the first time you share something or accept an invitation, with Carry on to skip. People sharing with you see your first name (with your last name if two of them share a first name), else your username, else the start of your email as before."), F("Sync server: stores the names and keeps usernames unique (needs the server updating).")]
NOTES['1.60.43'] = [F("Projects: a task in a shared project can have an Owner, anyone sharing the project or nobody (anyone can do it), changed by anyone as often as needed. Whoever is given a task by someone else sees a notice in that project until they dismiss it."), F("Tasks: Waiting on, under More in a task's panel: Other, then any typed name (a person, or a business like HMRC). It marks the task as Waiting, and the name is kept on the task so everyone sharing it sees it."), F("Tasks and projects: the owner and waiting on show as pills on the task's own line in every spacing, compact included.")]
NOTES['1.60.45'] = [F("Projects: a shared project's tasks can be filtered by whose they are (Everyone, Mine, each person's, Nobody's) with a filter bar under its name, ordered with someone's first, and grouped by People instead of Milestones from the 👁 menu (This project). Dropping a task under a person's name gives it to them. These choices are each person's own, kept per project."), F("Projects: in a shared project, clicking into a task then More shows a 👤 Who pill (its owner) instead of Energy; Energy stays in the full panel.")]
NOTES['1.60.46'] = [B("Projects: the 👤 owner pill on a task showed only part of the name in compact spacing and on phones; the name now always shows in full, and the Waiting on pill shortens first.")]
NOTES['1.60.47'] = [F("Projects: the Selections bar in a shared project has Assign to…, giving every chosen task to one person sharing the project, or to nobody (anyone can do it).")]
NOTES['1.60.48'] = [F("Projects: the Selections bar inside a project drops Move ▸ (Now, Next, Later, Project…), so tasks stay in their project; one in the wrong project moves from its panel's List or Project choice. Tasks' own lists keep Move ▸.")]
NOTES['1.60.49'] = [F("Selections bars everywhere: ✕ (clear the selection) is at the start of the bar, before the count."), B("A new selection sometimes showed the Selections bar still scrolled along from last time, hiding its first buttons; it now always starts from the left.")]
NOTES['1.60.50'] = [B("Tasks, project tasks and Lists: on a phone a long task or item name was cut off, even when tapped or in quick edit. Tapped, its whole name now shows, wrapping onto more lines; in the list it stays on one line.")]
NOTES['1.60.51'] = [F("Selections bars: Assign to… and Move ▸ Project… open a small list above the button, one choice per line (↑ / ↓ move, Enter picks), in place of a second row of pills under the bar.")]
NOTES['1.60.52'] = [B("Projects: tapping a milestone's name opened its menu, as its ⋯ does. Only ⋯ opens it now.")]
NOTES['1.60.53'] = [B("Projects: dragging a milestone's name could drop it between another milestone's name and its tasks, moving those tasks into the dragged milestone. A milestone now moves with all its tasks and only drops between milestones (or at the end); other headings can't be dragged.")]
NOTES['1.60.54'] = [F("Tasks, projects, Lists and the Day Planner: in Medium and Extended spacing every task's whole name and note show, wrapping onto more lines. Compact keeps one line per task.")]
NOTES['1.60.55'] = [F("Day Planner, Compact spacing: a task's 📝 stays on its line at the far right instead of dropping under a long name, so tasks take less height.")]
NOTES['1.60.56'] = [B("Tasks: on the New task line, Shift+Enter to add a note drew a ruled line between the name and the note. The line now sits under the note and pills, as when editing a task, in Compact, Medium and Extended spacing.")]
NOTES['1.60.58'] = [F("Day Planner: ticking off a task in the Tasks list also puts it on the schedule, crossed out, at the time it was ticked (on that day only), so the schedule shows what was actually done. Any number can share one time slot, each on its own line with its time; one ticked during an item spanning several slots shows under that item's name. Untick it there to put it back in Tasks. On by default; 👁, Layout, Show ticked-off tasks on the schedule switches it off.")]
NOTES['1.60.57'] = [F("Day Planner and Tasks: a time typed anywhere in a new task's name (11.55, 11:55, 1155h, 3pm, a range such as 11.55-12.30, 11:55 -> 12:30 or 3-4pm) is spotted, and the message after adding it asks whether to use it. Set time gives the task that start (and end) time on the day, and takes the time out of its name; from Tasks the task goes on its planned day's Day Planner, or today's. Nothing changes without Set time. A time at the very start of a Day Planner line still sets it straight away, as before.")]
NOTES['1.60.59'] = [
    F("Day Planner: Advanced (the link under the day's tasks) shows the day's tasks as cases, each with its tick, note, comments and files on show, To do above Done, the day's schedule as a list on the right, and Share with choices of what goes in (comments, notes, files added with their times, the schedule)."),
    F("Day Planner and Advanced: ticked-off tasks can be dragged to reorder them among the done ones, or back into the tasks to untick them; dragging a task among the done ones ticks it off. Done ones can be chosen for the Selections bar, which offers Not done."),
    F("Day Planner, Bring items in: Move, don't copy takes claimed tasks out of Tasks and their project. Advanced has Keep only here, which does the same for tasks already brought in; their comments and files move with them."),
    F("Deleting a task with a linked copy (Tasks and the Day Planner) asks whether to delete it everywhere or only there. Taking a task out of a project shared with someone always gets a second, red warning."),
]
NOTES['1.60.60'] = [F("Day Planner and Advanced: Make unique on the Selections bar (and Advanced's ⋯) keeps only the day's copy of tasks brought in from Tasks or a project; the original goes to the Bin and its comments and files move across. It was there before only as Keep only here, and only for linked tasks, so it was easy to miss.")]
NOTES['1.60.61'] = [F("Day Planner, Advanced: More beside a task (its ⋯, or Shift+Enter in its name) opens the Day Planner's own full panel under the row, with its details, energy, note, files, comments and actions; Esc or ✓ Close puts it away. The Day Planner's panel also has Make unique for tasks brought in from Tasks or a project.")]
NOTES['1.60.62'] = [F("Open as case: one task full screen, like a support case. Its details come first (status, opened and closed times, project, day, owner, people and the rest, each with when it last changed), then its note and files, then its whole history in time order: opened, put on a day, ticked and unticked, comments with their photos and files, let go, archived, and edits made on this device. Comments and photos can be added there, and it can be closed as done. At the bottom of a task's full panel (More) in Advanced, the Day Planner and Tasks. ‹ Back or Esc goes back.")]
NOTES['1.60.63'] = [F("View case: in Advanced a View case button beside each task's name (in place of More) opens the task on a screen of its own, with its own address, so ‹ Back and Esc return to Advanced. The page now shows the name, note and status first (with ✓ Mark case done, renamed from Close so it isn't mistaken for leaving), then the history, then the other details. Open as case in the full panels is now View case too.")]
NOTES['1.60.64'] = [F("Day Planner, Advanced, Share: choose the order, Not done first (as before) or Done first; remembered on this device.")]
NOTES['1.60.65'] = [F("View case: Add a comment and 📎 moved to the top of the page, under the name and note; the history now runs newest first, so what was just added is at the top.")]
NOTES['1.60.66'] = [
    F("View case: Working time (first comment to closed) and Open time (created to closed) show with the status; open cases show the time so far."),
    F("Advanced, Share: a Time taken choice (Working time, Open time, Both, None), in every format. Copy as rich text is now a ticket report: a header band with the date and counts, shaded section headings, each case with an Open or Closed label, its times and its comments, in plain tables that paste into Outlook, Word and Teams."),
]
NOTES['1.60.67'] = [F("Day Planner, Advanced: a ticket-queue layout, with counts at the top, column heads, To do and Done group bars, a status badge and Updated time on each row, and the schedule as a card on the right. Nothing about how it works has changed.")]
NOTES['1.60.69'] = [B("Lists and Tasks on a phone: an item dragged onto another (its dashed outline showing) could land underneath it instead of inside it, when the finger shifted slightly as it let go.")]
NOTES['1.60.68'] = [F("View case restyled to match Advanced's ticket queue: status label, Mark case done beside the name, time tiles, and cards for the description with Add a comment, the history grouped by day, and the details as a list.")]
NOTES['1.60.70'] = [B("Lists and Find Things: opening or closing a card at the moment the tab or app went into the background could raise an error.")]
NOTES['1.60.72'] = [F("Tasks: the New task line writes like a pad. After Enter, the task goes in under the line and a fresh line opens just under it, so tasks typed one after another stay in that order down the page, and Tab makes the next one a sub-task. Advanced's New task keeps typed order too. A 👁 Layout switch, Write like a pad (on), turns it off.")]
NOTES['1.60.73'] = [B("Tasks on iPhone: holding a finger on the list could start a text selection that spread blue blocks over every row. Rows can't be text-selected now; typing in a task's name or note still selects as usual.")]
NOTES['1.60.74'] = [B("iPhone: the bar of areas at the bottom, tabs and buttons can't be text-selected, and a text selection left on the page no longer stops a hold-and-drag in Tasks and Lists, such as dragging a task onto another to make it a sub-task.")]
NOTES['1.60.75'] = [F("Picture and file viewer: a Share button (top left) hands the file itself to the device's share sheet (iPhone, Android, Windows' Share); where a browser can't share files, it saves a copy instead. Everywhere the viewer opens: Brain Dump, Tasks, the Day Planner, lists, Find Things and Scans.")]
NOTES['1.60.71'] = [B("Tasks and Projects: a ticked task faded out, then came back into the list for up to a minute even with done tasks hidden.")]
NOTES['1.60.76'] = [B("Day Planner: editing a task in the Tasks list beside the schedule squeezed its name into a strip as narrow as one letter, because its More button's Shift and Enter key boxes took the room.")]
NOTES['1.60.81'] = [F("PDFs: a preview of the first page (made on the device with pdf.js, bundled in app/vendor and fetched once) shows in place of the file chip wherever files are attached, marked PDF and its page count, and in the viewer above Open. Scans: a scan's card shows it and counts the PDF's pages; its text goes into Text on it and search, and a PDF with no text layer has its first page read like a photo. PDFs added before get their preview the next time Scans is opened.")]
NOTES['1.60.80'] = [
    F("Scans: camera photos are cut to the edges of the page and straightened (perspective corrected) before the scanned look; when no clear page edge is found the whole photo is kept. On the device, no library. 👁, Layout turns it off."),
    F("Scans: the text on photographed pages is read on the device with Tesseract (bundled in app/vendor, English; about 7 MB fetched once from Sift's own site, kept between updates). It shows under Pages as Text on it, with Copy, and Scans' search and Sift's search find words in it. 👁, Layout turns it off."),
]
NOTES['1.60.79'] = [F("Scans: photos taken with the camera (Scan on a phone, or + Page) get a scanned look: grey, the paper's uneven light and shadows evened out so it shows white and the writing dark. Done on the device. On by default; 👁, Layout turns it off.")]
NOTES['1.60.77'] = [B("Keyboard browsing: going back up with the up arrow left the outlined box, note or card hidden under the bar at the top of the page (Find Things, and the other areas with a bar that stays put).")]
NOTES['1.60.78'] = [B("Day Planner, Advanced: Shift with the up or down arrow in Add a comment started choosing tasks; now it selects the typed text, and tasks are chosen only from the grab bars on the left. Esc lets go of chosen tasks, as in Tasks.")]
NOTES['1.60.83'] = [F("Scans: which scans' pages stay on this device is now each device's choice. A scan's Keep on this device (beside Pages, with sync on) and 👁, Layout, Keep every scan's pages on this device (on). Pages not kept aren't fetched by sync, leave the device once they're on the server, show ☁ Server on their card, and are fetched again when opened.")]
NOTES['1.60.82'] = [F("Tasks, Lists, Find Things and the Day Planner (its Tasks and Advanced): with the cursor in a name or note, Shift+Alt with the up or down arrow moves the task or item up or down the list, with its sub-tasks or sub-items, and the cursor stays where it was. A sub-task moves among its parent's sub-tasks and never out of them.")]
NOTES['1.60.84'] = [F("Tasks, Lists, Find Things and the Day Planner: a task or item moved with Shift+Alt and the up or down arrow pulses yellow once where it lands, with its sub-tasks or sub-items.")]
NOTES['1.60.87'] = [F("Scans: the scanned look is in colour by default: the paper's own colour is made white and its shadows evened out, with coloured print kept. 👁, Layout, In black and white (under the scanned look, off) gives the black and white look of 1.60.79.")]
NOTES['1.60.86'] = [F("Scans: a Photos button beside Scan picks photos already taken (photo library or files) and gives them the same treatment as camera scans: cut to the page's edges and straightened, the scanned look, and their text read. A scan's page has From photos beside + Page for the next page. ⋯, Add from files still keeps files as they are.")]
NOTES['1.60.85'] = [F("Contacts, cases: photos and documents can be attached to a case (Files, Attach photos or documents, or drop them on the case), and show in its Timeline. Add note is gone; Log it has a Note kind for plain notes. Log it has a When field that follows the time now until changed, with Now to put it back, and the edit button beside any logged entry (on a case or a contact) changes its date, time, kind and words, or deletes it.")]
NOTES['1.60.88'] = [F("Contacts is now called Contacts and Cases (Settings, Your words can still change it). On a case, New entry is its own box, laid out for phones, with Attach: photos and documents go on that entry, so letters keep their dates and order. Saved entries show their files and the edit button adds or removes them; files dropped on an entry go on it. + Task for this case moved to the bottom of the case. A contact's Log works the same.")]
NOTES['1.60.89'] = [F("Contacts and Cases: the open case is redesigned. Back (‹ Cases) is top left with nothing above it, the name is a heading with its status, opened date and reference, and the page runs New entry, Photos and documents, Timeline, Details. The Timeline is a graphic one: each event's emoji in a circle on a line down the left, the event in a callout starting with its date, and month markers. An open contact also loses the + New and tabs above it.")]
NOTES['1.60.90'] = [B("Filter bars that scroll sideways (Batch Book's books, its status and tags, Brain Dump's types, Tasks' tabs, Find Things' life areas and the others) went back to their start when a tab was tapped, taking the chosen tab out of view. They now keep where they were scrolled to, and bring the chosen tab into view if it's off either end.")]
NOTES['1.60.91'] = [F("Contacts and Cases: the Recent, Directory and Cases tabs are bigger, each with its own colour and emoji, as Batch Book's book tabs.")]
NOTES['1.60.92'] = [F("Contacts and Cases: the open case is redesigned. A case card with its status colour down the side, the name as a heading, a big status button with a menu (the status pills at the bottom are gone), days open, entries and time since the last, and references and people as chips. New entry has big kind tiles, Received or Sent (instead of They contacted me or I contacted them), a When button showing Now, a camera button and Attach, all the same size. Share and a menu at the top right; Share copies the case's Timeline.")]
NOTES['1.60.93'] = [B("Dragging a card by its handle (Batch Book's recipes, the Lists page's cards, Brain Dump's notes) left it behind the pointer, moving at half the speed. It now stays under the pointer, the other cards slide aside both ways, and a dashed outline shows the gap it will drop into, as in lists.")]
NOTES['1.60.94'] = [F("Contacts and Cases, Cases: a details table (resizable, sortable and filterable columns, Opened first) is the new default; Open, Closed and All filters; 👁 Show cases as Details or Cards, cards in Batch Book's style that drag, and drop under Closed to close a case. Contacts' Recent cards drag into your own order.")]
NOTES['1.60.95'] = [B("Dragging a card straight sideways (Batch Book's recipes, the Lists page's cards, Brain Dump's notes) didn't open a gap or move the next card, so it went back where it was; it only worked after dragging down a little first. Cards now go by where the dragged card's middle is, not the pointer. A Batch Book recipe could also be dragged above its book's title.")]
NOTES['1.60.96'] = [F("Printing: Day Planner, Share, Print this day… opens a Print screen with a live preview. The day sheet has the schedule (hours to choose, half-hour lines, timed items and Google Calendar events), the day's tasks with ticked ones crossed out, a chosen number of blank lines to add more, Day focus and the three Energy levels, and a blank Notes space across the page. One day, three or a week (a page each), A5, A4, A3 or Letter, Colour or Black and white; the choices are kept for next time. Advanced's Share sheet has 🖨 Print… for its day report.")]
NOTES['1.60.97'] = [F("Batch Book: 👁 Spacing changes the recipe cards. Tight: smaller cards with just the picture and name, more on screen (two across on a phone). Medium, the default: picture, name and description, no tags or Made line. Loose: everything, as before. Make, the star and the menu stay on every card.")]
NOTES['1.60.98'] = [F("Printing: an open case's Share, Print… prints a case report: status, opened date and days open, references, people, summary, and the Timeline oldest or newest first, with or without times, tasks and comments. Photos and documents print as thumbnails in the Timeline, full size at the end, both, names only or not at all (PDFs as their first page). Black and white prints lines only, no blocks of colour, photos in grey. Every area's Share menu (Tasks, Brain Dump, Lists, Find Things, Contacts and Cases, Scans, Contracts) ends with Print…, the page's rows as a tidy list (only the chosen ones when some are chosen), and gains Copy to clipboard – Markdown.")]
NOTES['1.60.99'] = [F("Printing: an open list's 👥 Share is now a Share pill like the Day Planner's: Share with someone…, the copies, and Print…. A list prints with its name over a line in the list's colour, round ticks, notes under items and blank lines to add more, in two columns, one column or as pocket cards (four copies to a page); ticked items left out, at the end or in place; Black and white has no colour at all. An open project's Share works the same way, printing its tasks under the project's name.")]
NOTES['1.61.00'] = [F("Printing: an open scan has a Share pill: Share the file… (the phone's share sheet, or saved where sharing files isn't possible), Copy the text on it, copies as plain text, rich text, WhatsApp or Markdown (its kind, dates, what it says and the text read on it), and Print…. Scans print in colour, grey or black and white, with Contrast and Lightness, one or two to a page, every page of a PDF, with the title and date at the top and the text read on it on a page of its own if wanted.")]
NOTES['1.61.01'] = [F("Batch Book printing: an open recipe or batch has a Share pill with 👥 Share with someone… (your own recipes), copies as plain text, rich text, WhatsApp or Markdown (at the scale shown), Print… and 🏷 Print labels…. Print… prints the whole recipe, ingredients beside or above the method, scaled by ×⅓ to ×10 or any amount typed (1.25, 750/1000), with its picture, details and lines for notes; a recipe can print every recipe in its book, short ones two or three to a page with a dashed line to cut along, or one per page. A batch prints its own recipe with its readings, diary and tasting notes. Print labels… prints labels on the usual A4 sheets (63 × 38 mm, 21 to a sheet; 99 × 67 mm, 8; 99 × 139 mm, 4): name, book and batch, description, date made, ABV and OG → FG, main ingredients, Made and Use by lines and a line of your own, how many and which label to start at, in the book's colour or black and white. A card's ⋯ Print… opens the same Print screen.")]
NOTES['1.61.02'] = [F("Brain Dump: a note's ⋯ menu has 🖨 Print…, the note on its own: its title big, when it was written (or not), its pictures small, big or left out, lines to write more, in the note's colour or black and white, A5 to A3 or Letter. Its copies are now the same four as every Share menu: plain text, rich text, WhatsApp (bold and crossed-out kept in WhatsApp's own marks) and Markdown, with Share with someone… and Share… above them.")]
NOTES['1.61.05'] = [F("Batch Book: a recipe's tags are picked from a Tags dropdown at the far right of the books bar (All tags shows every recipe again), instead of a row of tag pills under it, so the recipes start higher up the page. The books' ⋯ moves to the end of the books, scrolling with them; Edit books is still in the page's ⋯ menu.")]
NOTES['1.61.04'] = [F("Keyboard browsing works the same in every area, as in Brain Dump. Every filter row is a stop between the search box and the items: Scans' kinds, Contracts' Current / Ended, the Lists page's Lists / Templates, Contacts' Recent / Directory / Cases and then Open / Closed / All, and Archive and Bin's tabs, areas and filters (↓ from the search box, ← / → to switch, ↓ on to the items, ↑ back up). Contacts' Directory browses its categories. Archive and Bin can be browsed, and Shift+arrows choose rows there. In Tasks, the Day Planner, an open list and a box, Esc out of a name leaves that row highlighted: ↑ / ↓ move on, Enter edits it again, Shift+↑ / ↓ choose rows, Esc once more stops; ← / → still change tabs and days.")]
NOTES['1.61.06'] = [B("Sticky bars (Batch Book, Tasks, Brain Dump, Find Things, Contacts, an open list or box): starting to scroll, the bar slid up a few pixels with the page and then jumped back down into place, and the reverse scrolling back to the top. The gap above the bar was only added once it stuck; it's now always there, so the bar glides into place.")]
NOTES['1.61.07'] = [F("Printing: the Print screen has Share as 🖼 Picture and 📄 PDF under the choices. Either makes the printout as it shows in the preview, colours, photos and layout (a scan in black and white too), on this device. On a phone it opens the share sheet with the file, so it goes to WhatsApp or anywhere as an attachment; a picture is every page one under another, a PDF has proper pages, a long printout cut between its lines rather than through them. On a computer the file is saved, and a picture is also copied, to paste into a chat. It needs the internet once, the first time, then works offline.")]
NOTES['1.61.08'] = [F("Sharing: Share as picture and PDF moved from the Print screen into the Share menus, as 🖼 Share as picture… and 📄 Share as PDF… under Print… (also in the Day Planner's Share and a note's ⋯). Each opens the same screen as Print, with the same choices and preview, ending in a Share button instead of Print. Printouts with photos (a recipe or batch, a case report, a note) have a Photo size choice: Small, Medium, Large or Extra large.")]
NOTES['1.61.03'] = [F("Sharing: an open contact and an open contract now have the Share pill like every other open thing: copies as plain text, rich text, WhatsApp or Markdown (a contact's about line, details and notes; a contract's details and note), and Print…, a tidy sheet with its details in two columns, then a contact's notes, log, cases and tasks, or a contract's note and the names of its files, with lines for notes. A contract's reference prints hidden (last four only) unless The reference in full is ticked.")]
NOTES['1.61.09'] = [F("Batch Book: an open recipe's batches (at the bottom) each have a Delete pill (Undo in the message), and can be chosen with their ⠿ (or press and hold) to delete several at once from the selection bar, as in the Batches list. The recipe's scale has ×4 (×⅓, ×½, ×1, ×2, ×3, ×4), and a batch's scale buttons have ×4 too.")]
NOTES['1.61.10'] = [F("Batch Book: batch rows (an open recipe's batches and the Batches list) are one box each, as a task in Tasks, with the ⠿ for choosing inside it on the left. On a recipe, each batch's Delete is a red pill with white words, always at the right end of the row beside its status, with the name wrapping in the space left."), B("Batch Book: + New recipe, then leaving it without filling anything in, kept an empty New recipe.")]
NOTES['1.61.11'] = [F("Batch Book: + New recipe puts the recipe first in its book (it went last, out of sight). 👁 has Sort: Your order (the order they're dragged into, the default), Newest first, Oldest first, A to Z, Most made, Made lately. Each book keeps its own: on a book's tab it sorts that book, on All every book. Pinned recipes stay first. Dragging a recipe in a book sorted another way switches that book to Your order, keeping the order shown.")]
NOTES['1.61.32'] = [B("Picture viewer: a portrait photo opened full screen (e.g. a Batch Book recipe photo) could run past the bottom of the screen, cutting it off. Each picture now sits in a box of the screen's size, so it always shows whole.")]
NOTES['1.61.47'] = [B("Follow along: a recipe or batch that couldn't be read for a moment when Follow along opened (after an update, or before it had synced) was dropped from what's being cooked for good. It now keeps its place and comes back once it can be read."), B("Sift's error reports: one error repeating could use up the day's reports, hiding others. Each message now reports at most 3 times per opening, 60 a day.")]
NOTES['1.61.51'] = [F("Tasks, lists and a box's things: choosing a row with sub-rows shows them chosen too (a lighter shade), and every action on the selection bar does them as well. Done in Tasks and Tick / Untick in a list now do the sub-items too, as Archive, Delete and Move already did.")]
NOTES['1.61.48'] = [F("Batch Book, Follow along: tapping an ingredient, in the ingredients list or highlighted in a step, opens a sheet with the whole ingredient line, its amount (scaled, and just the step's share when a step uses part of it) and the same amount in other measures: metric first, then ounces and pounds, or cups, fl oz, pints, quarts and gallons in both UK and US sizes, and °F and gas mark for oven temperatures. Measures that differ between the UK and the US (cups, fl oz, pints, quarts, gallons) have UK and US buttons by the amount, which change it on the recipe or batch.")]
NOTES['1.61.46'] = [F("Batch Book: steps reorder on recipes and batches, by dragging (hold the step or its ⠿) or Shift+Alt+Up / Down while writing one, with Undo. The ⠿ also chooses steps for the selection bar's Delete.")]
NOTES['1.61.45'] = [F("Batch Book import: the instructions for an AI chat list your own books, so it picks the best fit and only makes a new book when none fits.")]
NOTES['1.61.44'] = [F("Batch Book import: clearer instructions for an AI chat. One copyable Markdown box, a Time detail (signed by the AI when estimated), Source, buying tips kept out of Tasting notes, [?] for unreadable words in photos. Pasting the AI's whole reply, box markers included, now imports.")]
NOTES['1.61.43'] = [F("Batch Book: ×⅔ on the scale buttons (recipe, batch and Follow along): ×⅓, ×½, ×⅔, ×1, ×2, ×3, ×4.")]
NOTES['1.61.42'] = [B("iPhone and iPad: music from another app still stopped at the first tap in Sift. Taps no longer touch the sound at all; it is readied once, quietly and set to play alongside other apps, when a timer is started or tapped, then put to sleep until a beep.")]
NOTES['1.61.41'] = [B("Day Planner printout (and Share as picture or PDF): ticked-off tasks shown on the schedule (👁 done-on-plan) and items planned outside the printed hours were left off. They now show, ticked ones with a ✓ in front rather than crossed out.")]
NOTES['1.61.40'] = [B("iPad: after taking a screenshot (seen on the Print and Share screens) Sift could shrink to part of the screen with black beside it, and once back to full width the buttons near the top right (Share, 👁, ⋯, Bring items in) didn't answer taps. Sift now measures the screen again whenever its size changes or it comes back into view.")]
NOTES['1.61.39'] = [B("iPhone and iPad: since 1.61.25 the first tap in Sift stopped music playing from another app (YouTube Music and so on). Sift now plays alongside other apps and takes over the sound only while a timer is beeping; once it stops (finished, muted or removed) Sift lets go of the sound again.")]
NOTES['1.61.38'] = [B("Day Planner printout (and Share as picture or PDF): with Google Calendar connected, the preview stayed a blank white page and nothing could be printed or shared.")]
NOTES['1.61.37'] = [B("Print and Share screens on a phone: the preview was pushed off the top of the screen, so only a blank white page showed and the top couldn't be scrolled to."), B("Day Planner, Share as picture or Share as PDF: the screen could open as Print instead of Share.")]
NOTES['1.61.36'] = [F("Timers: ⏲ Set to… in the Change time box opens the timer wheel to set exactly how long is left; ↺ Revert still goes back to the first time."), F("Timers: ↺ Revert shows a message with Undo, in case it was tapped by mistake.")]
NOTES['1.61.35'] = [F("Timers: a finished timer beeps only on the device that started it and on any device that had Follow along open since it started; the others show it red without a sound."), B("Timers: a finished timer could keep beeping with Sift in the background (another app open, or the screen off), with no way to see it. In the background it now beeps for one minute, then Sift lets go of the sound.")]
NOTES['1.61.34'] = [F("Timers: a timer started from a step shows Step N · recipe in its menu's summary, with a Go to step N link that opens Follow along at that step."), F("Timers: the −5, −1, +1, +5 tiles, ↺ Revert and a new ↻ Restart (back to its first length from now, with Undo) sit together in one Change time box.")]
NOTES['1.61.33'] = [B("Day Planner printout (and Share as picture or PDF): Energy showed all three ⚡ choices with the chosen one ringed, and the date heading wrapped onto two lines on A4, A3 and Letter. Energy now shows only the day's own ⚡, ⚡⚡ or ⚡⚡⚡ right after the word, or nothing when it isn't set, leaving the line free to write on. The weekday and date heading is a little smaller and, with Sift · Day sheet, stays on one line on every paper size.")]
NOTES['1.61.31'] = [F("Batch Book, Follow along: the recipes being cooked, each one's step, ticks, scale and clock are synced across devices (settings.follow); which one is in front and Side by side stay per device. The ▶ Cooking pill shows on every device.")]
NOTES['1.61.30'] = [B("Phones: a tap at the very bottom of the bottom bar, just under a button (in the home-bar area), did nothing. Each button's tap area now reaches the bar's edges.")]
NOTES['1.61.29'] = [B("Phones: a box asking you to type something (e.g. Batch Book's + Add a detail) was left under the keyboard, the page scrolled about behind it and the box sometimes vanished. It now sits just above the keyboard.")]
NOTES['1.61.28'] = [F("Timers: a changed timer's menu shows ↺ Revert to (the time it would show unchanged, counting down live); tapping it goes back to that.")]
NOTES['1.61.27'] = [F("Timers: a timer's menu starts with a summary (time, name · recipe, \"Set for 10 min at 18:42\", and \"Changed +5 min\" with ↺ Revert).")]
NOTES['1.61.26'] = [F("Batch Book, Follow along: ⏱ Start the clock above the first step notes when the cook began; each recipe then shows \"Started 18:42 · 25 min\" by its title, and All done's time taken is from then.")]
NOTES['1.61.25'] = [B("Timers: the alarm sound could stay silent on iPhone and iPad; any tap now gets it ready (touchend or click, an 'interrupted' sound is restarted, and it plays past the silent switch where Safari allows)."), F("Timers: tiles in order −5, −1, +1, +5; under the time, what it was set for and the change, with ↺ Revert; menu items ▶ Follow recipe, Rename timer, Remove timer."), B("Timers: a finished timer turned blue while its menu was open; it stays red.")]
NOTES['1.61.24'] = [F("Batch Book, Follow along: the All done card is its own card under the last step, laid out as a report (time taken with ✎, switches for saving the time on the recipe and keeping a batch, photos and where they go). Nothing is saved until ✓ Finish, which says what it will do; Undo takes it all back.")]
NOTES['1.61.23'] = [F("Batch Book: the Cooking pill on the list is green with ▶ while something is cooking.")]
NOTES['1.61.22'] = [F("Follow along: a timer's menu has ➜ Move to another recipe (when two or more are open), for one started on the wrong one.")]
NOTES['1.61.21'] = [F("Timers: a timer that has run out shows 🔕 to silence it (it stays, counting how long it's been over), then ✕ to remove it, with Undo. The menu's time buttons are tiles (+5, +1, −1, −5 min) with ↺ Take back (what was added or taken off) under them, then Open its recipe."), B("Timers: tapping a timer lit up only its time, not the whole pill with its button.")]
NOTES['1.61.20'] = [F("Batch Book, Follow along: ticking the last step shows an All done card under it. It times the cook from when it was opened to the last tick (change it if you like) and saves it as the recipe's Time; Add a photo puts photos on the recipe or the batch; Save as a batch keeps this cook as a batch (at its scale, with the time, marked done); ✓ Finish puts it and its timers away, with Undo.")]
NOTES['1.61.19'] = [F("Timers: a countdown that has run out keeps counting how long it's been over, in brackets after 0:00 (\"0:00 (+2:35)\").")]
NOTES['1.61.18'] = [B("Batch Book, Follow along: tapping another recipe's tab (not side by side) stayed on the first recipe."), B("Batch Book, Follow along: a tapped tab only lit up round its name, not the whole pill."), B("Batch Book, Follow along: the small green ✓ sat below \"Step 3 of 9\" instead of beside it."), F("Batch Book, Follow along: the ⠿ drag bars are gone; drag a whole tab (or, side by side, a recipe's title) sideways only, with the others making way round a dotted gap.")]
NOTES['1.61.17'] = [B("Batch Book, Follow along: the \"A new version of Sift is ready\" banner was hidden while cooking. It shows there now, and Reload opens Follow along again as it was."), B("Batch Book, Follow along: on a touch screen ◫ Side by side only looked switched on after tapping somewhere else.")]
NOTES['1.61.16'] = [F("Batch Book, Follow along: recipe tabs drag by their ⠿ (and side by side, by the ⠿ on a recipe's title) to change the order; side by side shows the first tabs, outlined, and tapping one that isn't showing swaps it into the place of the one being cooked from."), F("Batch Book, Follow along: a ticked-off step has a small green ✓ beside its Step number (no longer a big one over the step), and putting a recipe away with ✕ has Undo."), F("Batch Book, Follow along: a recipe or batch that changes while it's open (on this device or another) is redrawn straight away, at the same step."), F("Batch Book: on a recipe or batch, ▶ Follow along is green, 🧪 Make this light blue and Share plain, so the three are easy to tell apart.")]
NOTES['1.61.15'] = [F("Batch Book, Follow along: steps can be ticked off. The green ✓ Done, next pill at the bottom right of the step in the middle puts a big green tick on its left and rolls on to the next step (Enter on a computer); ↺ Not done takes it back. The ticks stay until ✓ Finished cooking."), B("Batch Book, Follow along: on an iPad the page underneath could be scrolled into view and the buttons at the top right (+ Recipe, ✓ Finished cooking) stopped responding until the window was resized. It's now a page of its own, and closing it brings you back where you were."), F("Batch Book, Follow along: ◫ Side by side shows three recipes on an iPad Pro in landscape and four on a big screen; each recipe's name is bigger, underlined in its book's colour."), F("Batch Book, Follow along: + Recipe offers batches too, folded in a 🧪 Batches panel (newest first) that a search opens when a batch matches.")]
NOTES['1.61.14'] = [F("Batch Book: ▶ Follow along sits at the top of a recipe or batch, beside Make this. On the main page the Make pill under each card has gone: ▶ Follow along and 🧪 Make lead the card's ⋯ menu."), F("Batch Book, Follow along: ✓ Finished cooking clears the recipes and their timers without asking, with Undo in the message."), B("Batch Book, Follow along: a step that mentions more than one time (\"+5 mins … +10 more mins\") only offered a timer for the first; it now has a Start button for each different time."), B("Batch Book: a card's ⋯ menu opened underneath the search bar and the book tabs, so its top options couldn't be read or tapped.")]
NOTES['1.61.13'] = [B("Timers: the menu on a timer's time was a cramped row with no −5 min, and a step's Start timer button started a new copy on every tap, so Remove seemed to do nothing. It's now a vertical list (+5, +1, −1, −5 min, Choose several, Rename, Remove) under the timer, Remove has Undo, and the step button shows the timer already going."), F("Timers: press and hold a timer to choose several; the bar at the bottom adds or takes off time, pauses, carries on or removes them together (with Undo).")]
NOTES['1.61.12'] = [F("Batch Book: ▶ Follow along, by the Steps heading of a recipe or batch, opens it to cook from, full screen and read only. On a wide screen the ingredients (with the scale, ×⅓ to ×4) are on the left, the ones the step uses highlighted, and the steps roll past on the right: the step you're on big with its photo, the ones before and after smaller and fainter. On a phone the ingredients fold away at the top. It remembers which step you were on, and keeps the screen on."), F("Batch Book, Follow along: cook several at once. + Recipe adds another recipe or batch as a tab along the top; tap a tab (or swipe sideways on a phone) to switch. ◫ Side by side shows two or three at once on an iPad or computer. While any are open, Batch Book's main page has a 🍳 Cooking pill to get straight back in. ✕ on a tab puts one away, ✓ Finished cooking clears them all (and can stop their timers), and they clear by themselves after 3 days unopened."), F("Batch Book, Follow along: timers. ⏲ + Timer starts a countdown (hours, minutes and seconds on wheels, or 2, 5, 10, 15 or 30 minutes) or a stopwatch, as many as you like, each with a name. A step that mentions a wait (\"simmer for 15 minutes\") has a Start 15 min timer button. Pause, carry on, add or take off a minute, rename or remove one. Timers are saved and synced, so they carry on through closing Sift or on another device, and show at the bottom right of every page. A finished countdown turns red and beeps until it's stopped (while Sift is open). On an iPhone or iPad a shortcut can also set the Clock app's timer.")]
NOTES['1.61.49'] = [F("Lists: chosen items can be cut (Cut on the selection bar, X or Ctrl+X) and pasted into another list (📋 Paste in the open list, or Ctrl+V). They move with their sub-items, ticks, notes and files, and are also copied as plain lines (- for sub-items) to paste into Add items or another app."), F("Lists: two or more chosen lists can be combined (Combine lists on the selection bar): every item moves into the first list chosen and the others go to the Bin, with Undo.")]
NOTES['1.61.50'] = [F("Batch Book: Add to list on a batch puts things on a list you already have under one item named after the batch (the recipe name and date), with each ingredient as a sub-item. The item goes when nothing is left under it."), F("Batch Book: choosing another list for a batch's shopping removes the list made for that batch once nothing else is on it.")]
NOTES['1.61.52'] = [F("Tasks and Lists: 👁 has a Style choice at the top in place of the Lined Paper tick box, each style a small picture of its look: Cards (each task in its own rounded box, as before) and Lined paper, whose own Show margin and Alternate shading show under the choice while it's picked (Alternate shading is no longer offered for Cards). Tasks also has Minimal: flat rows close together on one faint panel with thin lines between them, New task a plain underlined line set apart above them, and new tasks always going at the top; in Compact spacing the rows are 38 pixels high with 15 pixel text. Spacing works with every style, and the choices you had carry over.")]
NOTES['1.61.53'] = [B("Lists: picking a Style or ticking a Layout option in 👁 closed the menu, because the page redraws; it now stays open, as in Tasks."), B("Projects: on an open project, 👁 and ⋯ sat straight after Tasks | Projects, since the hidden Share pill kept them from the right; they are at the far right again.")]
NOTES['1.61.54'] = [F("Tasks, Minimal style: in Compact spacing the rows are 33 pixels high with 14 pixel text in a lighter weight; the dividers are borders, so each is one even pixel at any zoom (they were drawn lines that could blur to two pixels); every row's grab handle shows faintly all the time; and a row's small marks (note, planned date, files, estimate, repeat, contact, case) are line drawings instead of coloured emoji.")]
NOTES['1.61.55'] = [F("Tasks, Minimal style: on a computer (900 pixels wide or more) the tasks are no wider than 960 pixels, on the left, so they're easier to read across. 👁 has Width on a computer under the Minimal tile: Full (as before), Wide (960, the usual) or Narrow (720). The New task line stays its own width above them.")]
NOTES['1.61.56'] = [F("Tasks, Minimal style: back to full width on a computer; Width on a computer (1.61.55) is taken out of 👁.")]
NOTES['1.61.58'] = [F("Batch Book import: house styles for the AI chat instructions. Built in: Exactly as written, and One thing at a time (prep from the ingredients becomes steps, timers set where waits start with After... on the next step, things cooking at once named, What I changed list). Your own in Settings, Batch Book, House styles."), F("Batch Book: Export recipes (page menu) saves every recipe as one Markdown file in the import format."), F("Batch Book: example and demo recipes rewritten in One thing at a time."), F("Batch Book: a time in a step starting After, When or Once offers no timer (its timer is on the step before).")]
NOTES['1.61.57'] = [B("Tasks, Minimal style: the line-drawn note mark after a task's name sat a little low (it followed the font's baseline, which differs on Windows); it is now centred on the row, as are the line-drawn marks in a task's pills.")]
NOTES['1.61.59'] = [F("Tasks: your own sections. ⋯ at the end of the section tabs opens Task sections, as Batch Book's Edit books: rename, drag to reorder, add or remove sections, and give each an icon (36 line drawings, plain or shaded, or any emoji) and a colour (a coloured section looks like a book in Batch Book). Done and All always come last and take an icon and colour only. Task Dump can be renamed but not removed. Removing a section moves its tasks to Task Dump, with Undo. The section names moved here from Settings, Dictionary (names already changed there carry over)."),
  F("Contracts and Scans: Remind me says the task goes to Later (Task Dump once Later is removed, which Task sections says when you remove it).")]
NOTES['1.61.60'] = [F("Tasks, Minimal style: the quick-edit pills are small and flat (grey until set), and the full task panel is compact: no boxed sections (thin lines between Notes, Comments, Details, More and the buttons), 28 pixel fields, small square-ish buttons, smaller notes text. Every style: a task's notes toolbar is one square bar joined to the top of the notes box, its buttons side by side without their own bubbles.")]
NOTES['1.61.61'] = [B("Tasks, Minimal style: a task dragged past the end of the list was cut off and could disappear, because the list hid anything outside its rounded edges; it now stays in view and drops back into place.")]
NOTES['1.61.62'] = [F("Tasks, Minimal style: square corners throughout; an open task's frame, the list's panel and the notes box with its toolbar were still rounded.")]
NOTES['1.61.63'] = [F("Batch Book: export a single recipe from its card's ⋯ or an open recipe's Share (⬇ Export recipe), as a file Import recipes reads back in.")]
NOTES['1.61.65'] = [F("Batch Book import: a recipe with the same name as one already there overwrites it (ingredients, method, notes, details), keeping its photos; Already here can leave them as they are instead. Undo restores them.")]
NOTES['1.61.66'] = [B("Task names on iPhone and iPad sat low with their bottoms cut off (a grown name's borders weren't counted)."), F("Minimal, Compact spacing: rows a little taller, a bit more on iPad.")]
NOTES['1.61.68'] = [F("Batch Book: example recipes already in a book get the One thing at a time method, unless their method was changed there; the AI instructions' example (Quick flatbreads) is in that style too.")]
NOTES['1.61.69'] = [B("Compact spacing on iPhone and iPad: an opened task's name dropped onto its own line below the tick box.")]
NOTES['1.61.70'] = [F("iPad: the window's measurements show at the bottom left for 20 seconds on opening and on coming back from another app, for #499.")]
NOTES['1.61.71'] = [F("Lists: the Minimal style (👁, Style). A list item's notes toolbar is joined to its notes box in every style, as on Tasks.")]
NOTES['1.61.72'] = [F("Tasks: ↑ from New task goes up to the section tabs, which flash so you see where the cursor went; ↓ from there goes back into New task.")]
NOTES['1.61.67'] = [F("Settings, This device: a Screen line with the window's measurements, to track down iPad buttons not answering taps after Split View (#499).")]
NOTES['1.61.73'] = [F("Batch Book: coming back from another area opens the same book, Recipes or Batches, the recipe or batch that was open and the same scroll point (kept per device).")]
NOTES['1.61.74'] = [B("The text cursor in New task and other lines inside rounded boxes had its top and bottom cut off.")]
NOTES['1.61.75'] = [F("New task and Add items are as tall as the rows under them in every style and spacing; a task's note mark is a line drawing everywhere, Day Planner too.")]
NOTES['1.61.79'] = [F("Sharing: the share sheet suggests people you've shared with before, by name (first and last name, or with their email, when two have the same first name): one or two as buttons under the email box, more as a list under it that narrows as you type, with ↑ ↓ and Enter.")]
NOTES['1.61.78'] = [F("Brain Dump has a Style choice in 👁: Cards (as before) or Minimal, flat square-edged rows with thin dividers like Minimal in Tasks; one line per note in Compact spacing.")]
NOTES['1.61.80'] = [F("Brain Dump, Minimal style: each note is its own square-edged box with a gap between, not joined rows.")]
NOTES['1.61.81'] = [F("Brain Dump, Minimal style: notes are a grid of equal square-edged boxes, 4 across on a computer, 3 on an iPad, 2 on a phone (Compact one more, Loose one fewer).")]
NOTES['1.61.82'] = [F("Brain Dump, Minimal style: notes look like square sheets of paper on the page (soft shadow, quiet controls); Multicolour makes each a coloured sheet.")]
NOTES['1.61.83'] = [B("Brain Dump, Minimal style: lines near the bottom of a long note were drawn on top of each other.")]
NOTES['1.61.84'] = [F("Brain Dump, Minimal style: a note opens straight to full screen to edit; Done or Esc goes back to the notes where you were.")]
NOTES['1.61.85'] = [F("Brain Dump, Minimal style: notes look like small Notepad windows: kind as a tab (underlined in the note's colour with Multicolour), clean text, Archive and ⋯ in a bottom bar.")]
NOTES['1.61.86'] = [F("Brain Dump, Minimal style: with Multicolour each note's writing area is lightly tinted with its own colour (tab strip and bottom bar plain).")]
NOTES['1.61.88'] = [F("Brain Dump, Cards style: notes in a row are the same height, Archive and ⋯ lined up along the bottom.")]
NOTES['1.61.89'] = [F("Brain Dump, Minimal style: a click beside a full-screen note saves and closes it, as Done does.")]
NOTES['1.61.90'] = [B("Brain Dump: a note's ⋯ menu was cut off by the note.")]
NOTES['1.61.93'] = [B("iPhone: a full-screen note and panels above the keyboard left a gap above Safari's ↑ ↓ ✓ bar, with the page showing through.")]
NOTES['1.61.94'] = [F('Attach takes Word documents (.docx, .doc), Excel, OpenDocument and RTF files. They show as a file chip; Open saves the file for its own app.')]
NOTES['1.61.95'] = [F('Scans: ✎ Edit beside Text on it corrects the text read on a scan; search and Copy use the corrected text, and Put back what was read undoes it.')]
NOTES['1.61.96'] = [F('Tasks (Compact spacing) and the Day Planner (every spacing): a task with files attached shows a 📎 line drawing on its line; press it to look at the files.')]
NOTES['1.61.97'] = [F('Pasting a picture (Ctrl+V, or Paste on an iPhone) while typing attaches it to what is being typed in: a task, project, list, list item, comment, case entry, the case itself, a Day Planner item or the day\'s Notes, a thing or a box in Find Things, a contract, or a Batch Book recipe, batch or step (photos only). Dropped files show a blue dashed box round exactly where they will go (a comment, a Timeline entry, a step), and a case\'s top card lights up + Add under Photos and documents. Projects, lists and the Day Planner\'s Notes can have files of their own. A note\'s toolbar has 📎 (left of ↗ Make) wherever its files can go.')]
NOTES['1.61.98'] = [B('Batch Book: a step mentioning an ingredient whose name starts with a number, such as {00 flour}, showed 0g of it instead of its amount.')]
NOTES['1.61.99'] = [F('Day Planner, Bring items in: one compact row per item in every tab, with short buttons (Claim, a tick, Archive, Skip) that never wrap, energy and notes on the same line, no start or aim dates, and the day in the heading. From Tasks shows each project as a panel that opens, with its number of tasks.')]
NOTES['1.62.35'] = [B("Phones: a sheet handle's grab area reached over the top of the box under it (e.g. More's search box), so a tap there was lost. It now stops short of it.")]
NOTES['1.62.24'] = [B("iPhone and iPad: after Sift had been put away for a while, saving or loading could fail until a reload (the device had closed its local storage). Sift now opens it again.")]
NOTES['1.62.25'] = [B('Day Planner: dragging a task with its full panel open drew the whole panel into the schedule, stretching the page under the pointer and landing it on the wrong time.')]
NOTES['1.62.26'] = [F('Lists: Hide ticked is remembered for each list when you leave and come back, and it\'s the same for everyone the list is shared with.')]
NOTES['1.62.27'] = [F('Help hints are now small callouts around the app, each with a ✕ that dismisses it for good. Settings, Appearance has Reset and show all help hints, and Hide all help hints, in place of Show hints.')]
NOTES['1.62.28'] = [F('Cases and Contacts are now separate areas in the menu. Cases opens straight on your cases, with no tabs. Contacts keeps Recent and Directory.')]
NOTES['1.62.29'] = [F('Cases: two more statuses, Planned and On hold, as well as Open, Waiting and Closed. Both count as not closed, so they show under Open.')]
NOTES['1.62.30'] = [F('Settings, Navigation: the items under More can now be put in your own order. It sets the order across the top on a computer, and in the More menu on a computer and a phone.')]
NOTES['1.62.31'] = [B('Follow along: a recipe it could not find on this device stayed hidden in the list, so ▶ Cooking did nothing or counted one that could not be seen. It now says so, with a way to put it away, and gives up after 3 days.'), F('Follow along: adding a recipe with + Recipe shows both side by side, where the screen has room.')]
NOTES['1.62.32'] = [B('Follow along, on iPad and iPhone: picking a recipe in + Recipe could close the list without adding it, if the keyboard going down moved the list under the finger.'), B("Follow along across devices: an older change arriving could undo one just made, and a recipe added on another device stayed hidden until Follow along was reopened.")]
NOTES['1.62.33'] = [F("Batch Book: share a whole book, or every book, with someone. Choose a book's tab, then ⋯, Share the book (on All: Share every book). They see its recipes and batches as you change them, including recipes added later, and can read, follow along, print and export them but not change them. ⧉ Copy to my Batch Book on any of them gives them their own copy to change and make batches from, linked back to the original. A shared book shows 👥 on its tab, and can't be renamed while shared."), F("Batch Book: a single shared recipe is now read-only for the person it's shared with too; they copy it to their own Batch Book to change it or make a batch.")]
NOTES['1.62.34'] = [F("Sharing, in every area: an invitation shows on a bar at the bottom (Accept, Decline, Not now) until it's answered, with no timeout. Accept and Decline have Undo; Accept has Take me there, which opens the shared thing and makes it pulse. Not now keeps it waiting in Shared with me."), F("Shared with me: one page (More, or Settings, Sync) with everything shared with you and by you. Invitations waiting, what you accepted (Take me there, Leave), what you declined (Accept again) and what you share."), F("Batch Book: a book someone shares with you is a tab of its own, in their colour, with Colour… (to give it yours) and ⧉ Copy this book to my Batch Book in ⋯. The Shared with me section at the bottom is gone."), F("Lists: lists shared with you sit with your own, marked 👥 with whose they are; the Shared with me tab is gone."), F("Batch Book: a batch's Add to list can put things on a list someone shares with you.")]
NOTES['1.62.00'] = [B('Day Planner Notes: the fifth ruled line was missing and a wider line sat further below the others; the lines are now evenly spaced.')]
NOTES['1.62.01'] = [F('Day Planner, Bring items in: headings, project panels, Done and the gaps between groups have their usual room again; only the item rows stay compact.')]
NOTES['1.62.02'] = [F('Contacts and Cases: Edit references and people is gone from an open case\'s menu; the Edit chip beside the references and people does the same job.')]
NOTES['1.62.03'] = [B('Tasks: after opening a contact or a case, going to Tasks could show only New task, with no Tasks | Projects, section tabs or menus until the page was reloaded. Fixed.')]
NOTES['1.62.04'] = [B('Day Planner: pointing at a task with only 📝 or 📎 beside it no longer puts More on top of them. More sits just before them, so pressing 📎 opens the files, and they stay on the name\'s line.')]
NOTES['1.62.05'] = [F('Day Planner, Advanced: a task can be left out of Advanced with Leave out on the Selections bar or Leave out of Advanced in its ⋯ panel. It stays in the Day Planner\'s Tasks. Left out at the bottom of Advanced, or the Day Planner\'s ⋯ panel, puts it back.')]
NOTES['1.62.06'] = [F('Day Planner: any item, on the schedule or in Tasks, can be removed from Advanced view with Remove from Advanced view in its ⋯ panel or on the Selections bar. It stays in the Day Planner, whose ⋯ panel has Add to Advanced view. This replaces Leave out and the Left out list.')]
NOTES['1.62.07'] = [F('Day Planner: To place is gone from the Selections bar. To take items off the schedule, drag them onto Tasks, or use Unallocate time in an item\'s ⋯ panel.')]
NOTES['1.62.08'] = [F('Comments: Share… in a comment\'s ⋯ menu sends its words to the share sheet, so on an iPad or iPhone they can go by AirDrop. Where there is no share sheet it copies them. View case has a Share… under each comment.')]
NOTES['1.62.09'] = [F('View case: History is now a timeline like a case under Contacts and Cases, and each comment has the ⋯ menu: Edit, Share…, Attach, Check back, Delete. The Share… button under each comment is gone.'), F('Comments: → Today\'s plan is gone from the ⋯ menu.')]
NOTES['1.62.10'] = [F('View case: the task\'s note is at the top. Paste or drop a file on the note to attach it to the case, on a comment to attach it to that comment, or on Add a comment to make a new comment.'), F('Day Planner, Advanced: a file dropped on a case, or pasted in its name or note, goes on the case; on its Add a comment line, it goes in as a comment.')]
NOTES['1.62.11'] = [B('Notes and comments: a numbered list with blank lines or words between its items showed every item as 1.'), F('Notes and comments: numbered items have a little space between them, with no blank line needed.')]
NOTES['1.62.12'] = [F('Day Planner, Advanced: its own 👁 View button, with a Style (Cards, Lined paper, Minimal) and Spacing, kept separately from Tasks. View case uses the same style.')]
NOTES['1.62.13'] = [F('Day Planner, Advanced: Minimal now matches Tasks: the ⠿ always shows and rows sit on one square panel. In Tight spacing each row is one line: a mark for its note, and its latest comment, or Add a comment while pointing at the row.')]
NOTES['1.62.14'] = [F('Day Planner, Advanced: Minimal\'s counts have colour and a background. The To do and Done pills beside each task are gone, as the headings already say.')]
NOTES['1.62.15'] = [F('View case, in Minimal: each comment is one line, its time then its words lined up, without the word Comment. Each item has a little more room.')]
NOTES['1.62.16'] = [F('Day Planner, Advanced: in Minimal and Lined paper, New task matches Tasks: a faint italic line with no box round it, even while typing.')]
NOTES['1.62.17'] = [B('Day Planner: pressing and holding a task moved its tick box over the name, drew the outline round the whole list, and carried the task well to the right of and below the pointer. It now shades its row for half a second, lifts from where it was with the pointer on the same spot, and a dashed outline shows where it would drop.'), F('Day Planner: View case is gone from a task\'s full panel.')]
NOTES['1.62.18'] = [F('Contacts and Cases: an open case sits in the middle of a wide window, as View case does, not against the left edge.')]
NOTES['1.62.19'] = [F('View case and a task\'s full panel, on a wide window: two columns. The note and comments at a readable width, with the details beside them. View case now fills the window, as Advanced\'s list does.')]
NOTES['1.62.20'] = [F('View case: click the note to edit it, or to add one. In Minimal, Add a comment is a plain line with no rounded box.')]
NOTES['1.62.21'] = [F('Day Planner, Advanced: Add a comment is now Add an update, and View case is back to one column in the middle of the page. Tasks: on a wide window a task\'s full panel keeps its fixed width and sits on the left.')]
NOTES['1.62.22'] = [B("iPad: the ⋯, Share and 👁 menus at the top right stopped opening after Split View or switching apps, until Sift was closed: the iPad could get stuck saying a keyboard covered the screen, and the menus opened out of sight under the top bar (#499).")]
NOTES['1.62.23'] = [F('Day Planner, Advanced and View case, in Minimal: no curved corners anywhere: tick boxes, buttons, pills, fields, panels, menus and sheets are all square.')]
NOTES['1.62.36'] = [F("Cases: a long entry in the Timeline, like a pasted email, shows its first few lines with More under it to read the rest; Less folds it again. A task's View case folds long comments in its History the same way.")]
NOTES['1.62.37'] = [F("Cases: adding to a case's references and people is one box (+ Reference or person, or ✎ Edit): type a reference, a name or a phone number and press Enter. It lists the people in Contacts it could be, then Add as a reference and Add as a new person, the likelier one first; a new person goes into Contacts too."), B("People with no name showed as (no name) when adding them to a case or a task, and as a blank on the case: they show the text or number they were made from.")]
NOTES['1.62.38'] = [F("Cases: every Timeline entry can have a one-line summary, typed above its words in New entry or added later with ✎. It shows in bold above the entry, so a long folded email reads at a glance, and in the cases list as the latest entry."), B("Cases: editing an entry with ✎ squashed a pasted email's lines onto one line.")]
NOTES['1.62.39'] = [B("Ticking something off in Compact spacing (Lists and Tasks): the name broke onto two lines while the line was drawn through it.")]
NOTES['1.62.40'] = [F("Lists: the how-to for adding items is now the grey prompt in the Add items box while you're in it, instead of a box underneath. It goes as soon as you type.")]
NOTES['1.62.41'] = [B("Brain dump: clicking a link (a contact, say) on a note's tile opened that instead of the note. A click anywhere on the tile now opens the note.")]
NOTES['1.62.42'] = [F("Brain dump: a note's photos and files are small thumbnails in its bottom bar, next to Archive, so the words get the whole tile."), B("Brain dump: clicking beside a note's photos didn't open the note. Anywhere on a tile that isn't a button now opens it.")]
NOTES['1.62.43'] = [B("Notes: italic on bold text (or bold on italic) showed underscores around the words instead of bold italic, and italicising part of a word did the same. Notes already saved that way show correctly, and every preview, title and copy now follows the same rules for bold, italic and cross out.")]
NOTES['1.62.44'] = [F("Day Planner: a task ticked off in the Tasks list now stays in Tasks only, crossed out as done, and no longer also appears on the schedule at the time it was ticked. 👁, Layout, Show ticked-off tasks on the schedule switches the old behaviour back on.")]
NOTES['1.62.45'] = [B("Day Planner, advanced view: ticking a task off broke its name onto a second line, over its note and View case, while the line was drawn through it.")]
NOTES['1.62.46'] = [B("Dropdowns in a pop-up box (Find Things, + New box, Which group, for one) opened cut off inside the box, so nothing could be picked from them.")]
