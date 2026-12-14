# Jiak99 user guide

For everyone who takes bookings or runs the day. Today that is the owner, on the owner's laptop.

*Version 1.2, 2026-12-14 (CHE 1.5 h; new zones for CHE and CHE+CT). Version 1.1, 2026-12-09 (30 people per zone). Please say what is unclear or wrong: the guide is improved from your feedback and updated
with every change you can see. The pictures use made-up sample data; dates show as your computer shows them (e.g. 04/12/2026).*

**The app is live (since early December 2026).** Everything you book, change or cancel in it shows in the real
`operations@` calendar in Outlook within a minute. There is no practice mode on the owner's laptop: to try
something out, check it, but don't press **Book**.

The app answers one question: **can we take this group, and where does it go?** It checks every enquiry against
the zones before anything is booked, plans each group's way through the zones, and keeps the Outlook calendar
up to date by itself.

**The one rule:** take bookings in the app. Outlook updates itself. Type into Outlook only when the app is down
(see [When the app is down](#10-when-the-app-is-down)).

**Opening the app:** on the owner's laptop, open **http://127.0.0.1:8000** in the browser (or use the desktop
shortcut). The menu at the top has five pages:

| Page | What it is for |
| --- | --- |
| **Check and book** | Check an enquiry, see what else fits, and book it |
| **Bookings** | Find, change or cancel a booking; mark a no-show |
| **Day plan** | One day: who is in which zone when, routes, closed times |
| **Calendar** | Six months at a glance: how busy each day is |
| **Settings** | A few business settings |

---

## Contents

1. [How the zones work](#1-how-the-zones-work)
2. [Check and book](#2-check-and-book)
3. [Bookings](#3-bookings)
4. [Day plan](#4-day-plan)
5. [Calendar](#5-calendar)
6. [Availability board](#6-availability-board)
7. [Settings](#7-settings)
8. [What Outlook shows](#8-what-outlook-shows)
9. [The yellow warning bar](#9-the-yellow-warning-bar)
10. [When the app is down](#10-when-the-app-is-down)
11. [Keeping the app running](#11-keeping-the-app-running)

---

## 1. How the zones work

Jiak99 has four zones. Each takes up to 30 people and has its own activity:

| Zone | Activity |
| --- | --- |
| **A** | Tour / Exhibit |
| **B** | Dining |
| **C** | Chef's Table / Dining |
| **D** | Sandart |

A group moves from zone to zone, 30 minutes at a time, back to back. The order it visits them is its
**route**, written as zone letters: `ABDC` means A first, then B, then D, then C. A letter twice means two
half-hours in that zone: `ADD` is A, then an hour in D; `DAD` is D, A, then D again. The app chooses the route.

| Ticket | Short name | Zones | Length |
| --- | --- | --- | --- |
| Tingkat Meals | **Tingkat** | one of B, C or D | 30 min |
| Classic Hawker Experience | **CHE** | A and D, plus one more of B, C or D (ABD, ACD or ADD) | 1.5 h |
| Classic Hawker Experience + Chef's Table | **CHE+CT** | A, plus B or C twice or one of each (ABB, ACC or ABC); no Sandart | 1.5 h |
| Premium Hawker Experience | **PHE** | A, B, C and D | 2 h |
| Premium Hawker Experience + Chef's Table | **PHE+CT** | A 30 min, B 1 h, C 1 h, D 30 min | 3 h |

The rules the app keeps to:

- **Open 09:00–21:00, every day.** Start times are on the hour and half hour, 09:00 to 20:30. A visit must end by
  21:00, so the latest start is 20:30 for Tingkat, 19:30 for CHE and CHE+CT, 19:00 for PHE and 18:00 for
  PHE+CT.
- **One group per zone at a time.** While a group is in a zone, nobody else can use that zone, even if the group
  is small. Spare seats are never sold to another group.
- **Groups over 30 are split** into equal sub-groups with the same start time and ticket, each with its own
  route: 31 → 16 + 15, 40 → 20 + 20, 61 → 21 + 20 + 20. Groups of 30 or fewer are never split. Adults and children
  each count as one person. The most for one booking is 120 people.
- **Bookings made before 9 December 2026** (when a zone took 25) keep their split, e.g. 26 → 13 + 13. If you
  change such a booking's date, time, ticket or number of people, it is checked again like a new booking and
  split by 30 (a group of 26 then becomes one group).
- **Bookings made before the longer CHE (December 2026) keep the old rules:** a CHE stays 1 h (A + one of B, C or
  D), and a CHE+CT keeps its Sandart (A + D + B or C). Outlook shows them with their old times. If you change such
  a booking's date, time, ticket or number of people (in the app or in Outlook), it is checked again like a new
  booking and gets the new rules: a CHE then lasts 1.5 h, and can start at 19:30 at the latest. Changing only the
  notes or customer details keeps the old rules.
- **Bookings from today up to six months ahead.**
- **No holds.** An enquiry is either booked or nothing is kept. There are no "soft blocks".

**Unsellable slots.** Sometimes a booking leaves a zone free for half an hour in a way that no other ticket
(apart from Tingkat) could ever use, for example a free B slot with no free A slot near it. The app calls this
**unsellable** and tries to avoid it. That is why it sometimes says "Fits, at a cost".

---

## 2. Check and book

Use this page whenever a customer asks. Nothing is booked until you press **Book** on the last step.

### Check an enquiry

1. Fill in **Date**, **Start**, **Ticket**, **Adults** and **Children**.
2. Press **Check**.

The answer appears under the form, in one of three colours:

| Answer | Meaning | What to do |
| --- | --- | --- |
| **Good fit** (green) | It fits and wastes nothing | Book it |
| **Fits, at a cost** (amber) | It fits, but leaves zone time nobody else can use | Book it, or offer one of the alternatives below it if the customer is flexible |
| **Not possible** (red) | It doesn't fit. The line under it says why, e.g. "Zones A and D are in use 10:00–11:30" | Offer an alternative |

![Check and book: a PHE for 12 at 10:00 is a "Good fit", with a Book this button](images/check-good-fit.png)


The line under the answer explains it, for example "Fits (route ADBC) with no unsellable slots" or "Fits, but
leaves B 20:00–20:30 unsellable". For a group over 30 it also shows the split, e.g. "Split into 2 groups:
20 + 20 people".

### Alternatives

Under the answer, up to three **Alternatives** that are better than what was asked, best first:

- **Another time**: the same ticket 30 or 60 minutes earlier or later;
- **A better ticket**: the same time with an upgrade (e.g. CHE → PHE). The app never suggests a downgrade, and
  never suggests Tingkat instead of another ticket;
- **Another day**: the same time and ticket on the nearest day that works (up to a week either side, see
  [Settings](#7-settings)).

Each shows what changes ("Start 11:00 instead of 10:30") and what it gains ("Fits with no unsellable slots").
Press its **Book** button to book that one instead.

!["Fits, at a cost" for a PHE+CT at 17:00, with three alternatives: half an hour earlier, an hour earlier, or the day before](images/check-at-a-cost.png)

!["Not possible" for a CHE+CT of 36 at 10:00 (two groups of 18 find no order of zones around the other groups), with alternatives](images/check-not-possible.png)


### Times that fit

Below the answer, **Times that fit** lists every start time that still works for this group on that day, ticket
by ticket. The ticket you asked for comes first. Click a time to check it.

To see only these times, leave **Start** empty and press **Check**. This is the quickest way to answer "when can
you take 30 people on Saturday?".

![Times that fit: every start time that works for 12 people on Fri 2026-12-04, ticket by ticket](images/check-times-that-fit.png)


### Book it

1. Press **Book this** (or **Book** next to an alternative).
2. Fill in the customer:
   - **Customer name** (needed): the name everyone will see in Outlook, e.g. "Tan family" or "ABC Travel";
   - **Phone**, **Email**, **Company** (optional);
   - **Notes** (optional): menu or set-meal choice, dietary needs, workshop item, tour operator, anything else.
   You can still change the number of adults and children here.
3. Press **Book**.

![The Book form filled in, with a small table pasted from Excel in Notes](images/book-form.png)


The page then shows **Booked** with the booking's reference. The Outlook event appears within a minute.

![Booked: the customer, date, ticket, people, contact, the notes table and the reference](images/booking-booked.png)


**Tables in Notes.** You can copy rows from Excel (or Google Sheets) and paste them into Notes, for example a
menu or a name list. They show as a neat table on the booking page and in the Outlook event. Ordinary text
lines stay as they are.

**"No longer fits".** The app checks again at the moment you press Book. If someone else booked that slot in
between, it says **No longer fits** and books nothing. Offer an alternative.

**Back to the check** returns to the answer without booking.

**Checking costs nothing.** Only **Book** stores anything or touches Outlook, so check as often as you like.

---

## 3. Bookings

### Find a booking

**Bookings** lists bookings day by day. Narrow the list with:

- **From** and **To** (leave To empty for "no end");
- **Customer or company**: part of a name is enough, e.g. "Tan";
- **Show**: **Confirmed** (the default) or **All** (including cancelled bookings and no-shows).

Press **Find**; **Reset** clears the filters. Click a customer's name to open the booking, or **Day plan** next
to a date to see that day.

**Bookings from before the app.** When the app took over the Outlook calendar (early December 2026), the future
bookings that were complete became app bookings: they are in this list, and their Outlook events kept the old text
below the line `── Before the app ──`. Earlier visits were kept as history for later figures; they aren't in this
list. Look them up in Outlook. Future entries the app couldn't read (no headcount or ticket, for example) are not
in the app: see [Sorting out a marked event](#sorting-out-a-marked-event).

![The Bookings list for one day: time, ticket, people, customer, status and an Edit link](images/bookings-list.png)


### The booking page

It shows the customer, date, time, ticket, people (and split, if any), the route, contact details, notes and
the reference. Its buttons:

| Button | What it does |
| --- | --- |
| **Edit** | Change anything: date, time, ticket, people, customer details, notes |
| **Cancel booking** | Cancels it, after asking you to confirm |
| **Mark no-show** | Appears once the start time has passed: the group didn't come |

Only confirmed bookings can be changed.

### Change a booking

1. Open the booking and press **Edit**.
2. Change what you need and press **Save changes**.

A new date, time, ticket or number of people is **checked again**, like a new booking. If it doesn't fit, the
page says **The change doesn't fit**, nothing is changed, and it shows alternatives: press **Use this** to fill
one into the form, then **Save changes**. Changes to the customer details or notes only are always saved.

**Back without saving** leaves the booking as it was.

### Cancel a booking

Press **Cancel booking**, then **Yes, cancel this booking**. Its zone time is free to sell again straight away,
and its Outlook event is deleted. This can't be undone: to bring it back, book it again.

### No-shows

Press **Mark no-show** when a group didn't turn up. The booking stays in the list as "no show" (for the record)
and its Outlook event stays, marked as a no-show.

---

## 4. Day plan

One day at a time. Pick the date and press **Show**, or use **← Previous day** / **Next day →**. You can also
reach it from a booking, from the Bookings list or by clicking a day in the Calendar.

### The timeline

One row per zone, A to D, from 09:00 to 21:00. Each coloured bar is a group in that zone; its colour is the
ticket. The number on a bar matches the **Groups** list below it. Hold the mouse over a bar for its details.

![The Day plan for Fri 2026-12-04: zones A to D across the day, the groups list with routes and pins, and the day settings](images/day-plan.png)

In this picture, group 3 was just booked: its bars are dashed and its route shows "(suggested)" until you press
**Allocate**, **Pin** or **Lock day**. The others are pinned (📌).


| You see | Meaning |
| --- | --- |
| A coloured bar | A group in that zone (colour = ticket) |
| A dashed bar | The route isn't stored yet: the app's current suggestion, which may still change |
| 📌 | The route is pinned (fixed by you) |
| Pink stripes | **Unsellable**: free, but only a Tingkat could still use it |
| Grey | **Blocked**: a blocked time (see Day settings) |
| 🔒 Locked | The whole day's routes are frozen |

Under the timeline, the day's figures:

- **Seat-hour use**: how full the building is, counting people (4 zones × 30 seats × 12 hours = 100%);
- **Zone-hour use**: how much zone time is booked, whatever the group size;
- **Average fill**: on average, how full a group's zone is (30 people = 100%);
- **Unsellable**: zone hours that can't be sold any more.

### Groups

One line per group (a split booking has one line per sub-group): number, times, ticket, customer, people and
route. A route marked **(suggested)** isn't stored yet. Click the customer to open the booking.

### Routes: allocate, pin and lock

Until you fix them, routes can change as new bookings arrive: the app keeps re-planning the day to fit as many
groups as possible. Outlook shows the current route and updates when it changes.

| Button | What it does |
| --- | --- |
| **Allocate** | Stores the app's best plan: every group gets a route. Routes may still change with later bookings |
| **Pin** | Fixes one group's route. Type the zone letters in the box (e.g. `ABDC`) or leave the suggested route, then press **Pin**. The app re-plans the other groups around it; if they can't all fit, it says so and changes nothing |
| **Unpin** | Lets that group's route change again (the route itself stays for now) |
| **Lock day** | Allocates, then freezes every route for the day. Do this when the day's plan is final, e.g. the evening before. Groups booked after the lock are frozen too |
| **Unlock day** | Lets unpinned routes change again |

### Day settings

At the bottom of the Day plan:

- **Closed all day**: nothing can be sold on this day;
- **Blocked times**: times when no zone can be used, one per line, like `14:00-17:00` (e.g. a private event,
  maintenance, or a group of more than 120 using the whole venue).

Press **Save day settings**. If the bookings already made on that day would no longer fit, the app refuses and
says why: move or cancel those bookings first.

---

## 5. Calendar

Six months at a glance. Each day is coloured by its **seat-hour use** (none, under 25%, 25–50%, 50–75%,
75% and over); closed days and locked days (🔒) are marked. Hold the mouse over a day for its numbers; click it
to open its Day plan. **← Earlier**, **This month** and **Later →** move through the months.

![The Calendar: six months, the sample week coloured by how busy each day is, and a closed day](images/calendar.png)


---

## 6. Availability board

Not in the menu: open **http://127.0.0.1:8000/board**. For a date and a group size, it shows every start time
against every ticket: **Free** (click it to check it), **Full**, or **–** (not sold at that time, e.g. too late
to finish by 21:00). **Times that fit** on Check and book shows the same thing for one group, so most days you
won't need the board.

---

## 7. Settings

| Setting | What it does |
| --- | --- |
| **Zone reset after each visit** | Minutes a zone needs after a group leaves, before the next group (0 = none) |
| **Warn when a group is smaller than** | Shows "Fits, at a cost" for a new group under this size, as a reminder that it takes a whole zone. Advice only, never blocks (0 = off) |
| **"Another day" alternatives** | How many days either side are searched for "another day" |
| **Outlook availability calendar: days ahead** | For a later feature (not used yet) |
| **Prices** | Optional, adult and child per ticket. Only used to pick between otherwise equal alternatives, and in figures |

Press **Save settings**. Saving is refused if a booked day from today on would no longer fit. Closed days and
blocked times are set per day on the [Day plan](#day-settings).

---

## 8. What Outlook shows

Every booking has one event in the **main calendar of the `operations@` mailbox**, which staff see as a shared
calendar. The app writes and updates it by itself, usually within a minute.

**Subject**, for example:

`PHE+CT · Tan family · 18 pax · ABDC · 11:00–14:00`

ticket · customer · people · route · times. A split group shows each sub-group's route: `ABCD/DCBA`. While the
day isn't planned yet, the route is left out.

**Body**, always the same layout:

```
Booking: <reference>   Ticket: Premium Hawker Experience + Chef's Table   Status: confirmed
Customer: Tan family   Contact: Mrs Tan, 9123 4567 / tan@example.com
People: 18 (15 adults, 3 children)   Route: ABDC   Times: 11:00–14:00
Notes: ...
```

Empty parts are left out. Notes with rows pasted from Excel show as a table.

**Old text kept.** Events that were in the calendar before the app took it over (and bookings typed by hand into
Outlook) keep their old text below a line `── Before the app ──`: forwarded emails, contacts, menus. The app
writes only above that line and never changes what is below it.

**Categories (colours).** Each event has its ticket as category (`Tingkat`, `CHE`, `CHE+CT`, `PHE`, `PHE+CT`).
The app also uses three warning categories:

| Category | Meaning | What to do |
| --- | --- | --- |
| **Conflict** | A change made in Outlook, or a booking typed into Outlook, doesn't fit. The reason, and what would fit instead, is at the top of the event | Sort it out with the customer, then book or change it **in the app** |
| **Needs format** | Looks like a booking typed into Outlook, but the app can't read it. The right format is at the top of the event | Retype the subject in the format, or book it in the app and delete the event |
| **Not in app** | After a restore from a backup: a booking the app doesn't have | Book it in the app, then delete the old event |

**Changing a booking in Outlook.** Please change bookings in the app. If someone does change an app event in
Outlook, the app notices within about five minutes:

- moved to another date or time, or a new headcount or ticket in the subject (e.g. `18 pax` → `20 pax`): checked
  again like an edit in the app. If it fits, the booking changes. If not, the event is put back as it was, with
  the reason at the top and the category **Conflict**;
- deleted: the booking is cancelled. (If more than five events go missing at once, nothing is cancelled and the
  warning bar shows it, in case of a mistake.)

Meetings and other events that aren't bookings are left alone.

### Sorting out a marked event

The app never books something it can't read or that doesn't fit. Such an event is **not in the app**: its zones
look free in the app, so someone could sell them. Sort out marked events soon. In Outlook, search the
`operations@` calendar for the category, open each event and read the note at the top.

**Needs format** (the app couldn't read it):

1. Is it a booking at all? If not (a meeting, a site visit), leave it. The app doesn't look at it again unless
   its date, time or subject changes.
2. If it is, find the details: ticket, start time, adults and children, customer. They are often in the text
   below the note.
3. Either **book it in the app** (Check and book, then **Book**) and then **delete the Outlook event**, so the
   booking isn't there twice; or **retype the event's subject** in the format of
   [When the app is down](#10-when-the-app-is-down), e.g. `[PHE] 11:00 · 10A 2C · Tan family`. Within about five
   minutes the app checks it and books it, and the event becomes the booking's event, with the old text kept
   below the line.

**Conflict** (it doesn't fit): the note says why and what would fit instead. Agree a new time with the customer,
then book or change it **in the app**. A Conflict on a hand-typed event: delete that event once it is booked in
the app. A Conflict on an app event: the booking itself was kept as it was; the note goes away with its next change.

---

## 9. The yellow warning bar

A yellow bar across the top of every page means something needs attention. Bookings in the app are safe either
way. It checks again every minute and goes away by itself once things are fine. A short internet drop can bring it
up for a few minutes; that is nothing to worry about if it goes away again.

| The bar says | Meaning | What to do |
| --- | --- | --- |
| "Outlook not updated since 14:05: ..." or "Outlook not reached yet: ..." | The app can't write to Outlook. It keeps trying and catches up later | Check the laptop is online. If it stays, note the message and pass it on |
| "Changes waiting to go to Outlook since ..." | Changes haven't reached Outlook for over 10 minutes | As above |
| "Outlook not read since ..." | The app hasn't read the calendar for over 30 minutes, so changes typed in Outlook aren't in yet | As above |
| "The app's Outlook sign-in expires on ..." | The app's Outlook password runs out soon (warned 30 days ahead) | Ask the Microsoft 365 admin for a new one before that date |
| "Backup failed" / "No backup since ..." | Backups to OneDrive aren't working | Check OneDrive is signed in and running (cloud icon by the clock) |
| "Restored from backup ...: Outlook sync is paused ..." | The app was put back from a backup | Open the after-restore list it links to and follow it (laptop guide G5) |

---

## 10. When the app is down

Outlook keeps working when the app doesn't (laptop off or asleep, or a fault), and every booking is in it with
its full details. Meanwhile:

1. **Look** at bookings in the Bookings calendar in Outlook as usual.
2. **Take a new booking** by adding an event on the right day, with a subject exactly like

   `[PHE] 11:00 · 10A 2C · Tan family`

   ticket in brackets (`Tingkat`, `CHE`, `CHE+CT`, `PHE` or `PHE+CT`), start time, adults with `A` and children
   with `C`, then the customer. Put contact details, menu and dietary needs in the event's text.
   There is no capacity check meanwhile: **if four groups already overlap that time, don't book it**, and tell
   the customer the details will follow.
3. **Change or cancel** a booking on its event: move it to the new date or time, change `18 pax` in the subject,
   or delete the event.

When the app is back it takes all of this in, oldest first, and rewrites each event in its own layout (what you
typed is kept below the line). Anything that doesn't fit gets the category **Conflict** with the reason at the
top: sort those out with the customer. Anything it can't read gets **Needs format**.

If it's the other way round (the app works but Outlook doesn't), keep booking in the app. Outlook catches up
when it's back.

---

## 11. Keeping the app running

Starting, stopping, updating and backups are in the laptop guide,
[docs/LAPTOP-INSTALL.md](LAPTOP-INSTALL.md):

- **Start and stop**: D1. The app normally starts by itself when the owner signs in.
- **Something wrong**: the table in D3.
- **A status report** to send to the developer: D4.
- **Laptop lost, stolen or broken**: part G.

---

*For whoever updates this guide: the pictures are made from sample data by
`uv run --with playwright python scripts/screenshots.py` (on a PC with Microsoft Edge). Re-run it after a page
changes and look at the pictures before committing them.*
