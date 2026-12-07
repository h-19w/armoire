# ARMOIRE — presentation script

Eight minutes. The English lines are what you say out loud; the Chinese notes
are for you, not for the room.

---

## 0 · Before you start (two minutes before)

- [ ] The app is running: `./venv312/bin/python app.py` → http://127.0.0.1:5000
- [ ] You are **signed out**, so the landing page is the first thing they see
- [ ] Demo credentials on a scrap of paper: `demo_user_4 / DemoPass!2026`
- [ ] One white-background photo on the Desktop, ready to upload
- [ ] Browser at 100% zoom, no other tabs
- [ ] Say the numbers once out loud: six tables, two views, seven triggers, one
      procedure, fifteen queries

---

## 1 · Open (30 s)

> **"Every wardrobe has the same problem: plenty of clothes, no idea what to
> wear. ARMOIRE is a wardrobe that keeps its own count."**

Then, in one breath, the stack:

> **"Flask and MySQL. No ORM — the SQL is written by hand, because the database
> is the point of this project."**

---

## 2 · The landing page (45 s)

Point at the four garments, then at the numbers row.

> **"A visitor sees what the product does before signing in. Six tables behind
> it: users, categories, items, outfits, the pieces in an outfit, and the wear
> log."**

Click **Join ARMOIRE**.

---

## 3 · Sign in (30 s)

> **"Passwords are Argon2id hashes, never stored in clear. Five failed attempts
> lock the account for fifteen minutes, and every POST carries a CSRF token."**

Sign in as `demo_user_4`.

---

## 4 · Dashboard (2 min — the centre of the demo)

**First, the four numbers.**

> **"Utilisation: nine of twelve pieces have been worn at least once. Four have
> not been out in ninety days — that comes from a stored procedure with a
> cursor, not from Python."**

**Then the suggestion, and change the city.**

> **"Today's outfit is chosen by rules, not a model: below twenty degrees an
> outer layer is added, rain excludes the casual shoes, and among what is left
> the least-worn piece wins. Watch what happens when I change the city."**

Change Beijing → Singapore. The outfit changes.

> **"Singapore is 29 degrees and raining, so the coat is gone and the sneakers
> are excluded."**

Press the refresh icon.

> **"And 'show another' steps down the same ordered list, so it never invents a
> piece that is not in the wardrobe."**

---

## 5 · Closet and upload (1 min 30)

Open **Closet**.

> **"Every row is filtered by the session user inside the SQL, not after the
> fetch. Another user's record answers 404, not 403, so an identifier cannot
> even be probed for existence."**

Open **Add item**, upload the white-background photo, save.

> **"The upload is verified with Pillow, re-encoded, and if the background is
> plain it is cut out, so the closet reads as objects rather than snapshots."**

---

## 6 · Outfits and the wear log (1 min)

Open **Outfits**, then **Wear log**.

> **"An outfit is a set of your own pieces — a composite foreign key keeps the
> outfit and its pieces with one owner. Logging one wear raises the count on
> every piece in it, and that is a trigger doing the work, not the page."**

---

## 7 · Insights and reports (1 min)

Open **Insights**.

> **"A month calendar built from the wear log, and two distributions: pieces by
> category and by colour. Both count pieces, not wears — six pairs of shoes and
> one coat is information wear counts alone do not give."**

Open **Reports → Wear frequency**, press **Print**.

> **"Both reports are print-ready: the layout drops the navigation and keeps the
> tables whole across pages."**

---

## 8 · The SQL (1 min — say "here is the part that matters")

> **"Fifteen queries. Three of them are joins that must be outer joins: which
> items no outfit uses, which outfits were never worn, and which outfits are
> worn more than once. An inner join would silently hide exactly the rows the
> question is about."**

Then:

> **"Two views, seven triggers, one cursor procedure. The triggers are what keep
> the counts honest: insert, update and delete on the wear log all adjust
> `wear_count` on the pieces."**

---

## 9 · Close (30 s)

> **"Two things we chose on purpose: no ORM, because hand-written SQL is what we
> were asked to demonstrate; and no AI service, so the suggestion is a rule you
> can read and the app works offline. What we would do next is a hosted
> database so the demo could run from a URL."**

---

## Q&A — the six questions you will get

**Why no ORM?**
> "The assignment is about SQL. An ORM would hide the joins, the triggers and
> the cursor — the three things we are marked on."

**Where are the outer joins, and why must they be outer?**
> "Q08 left-joins items to the outfits that use them, so items nobody has
> styled still appear. Q09 right-joins outfits to wear records, so outfits never
> worn still appear. Q14 left-joins and then filters with HAVING. An inner join
> would drop the empty cases, which are the answer."

**How is another user's data protected?**
> "The owner is a predicate in every query. A record that belongs to someone
> else returns 404, not 403, so you cannot tell whether it exists. Photographs
> are served through an authenticated route, never as static files."

**Why a trigger instead of updating the count in Python?**
> "One write, one place. Any path that inserts a wear record — the form, the
> quick button, a manual SQL insert — updates the counts identically."

**Is the background removal AI?**
> "No. It floods inward from every light border pixel and then cleans the edge.
> If the border is not mostly light, the photo is kept as it is — better than a
> ragged cut-out."

**What broke, and what did you do about it?**
> "A new user with clothes but no wear records got a 500 on the dashboard: the
> 'most worn' bars divided by the highest wear count, which was zero. Fixed with
> a guarded denominator, plus a regression test that renders that exact case
> without touching the database."

---

## If something goes wrong on screen

| What you see | Say this | Do this |
|---|---|---|
| 500 on a page | "That is a server error — let me show you the logs." | open the terminal, read the traceback |
| Login fails | "The session was reset by a restart." | sign in again, once |
| Slow weather | "It waits 2.5 seconds, then uses the cached sample." | wait, it fills in |
| Nothing renders | "The server is not running." | restart, then reload |

---

## The one-sentence version (if you get 60 seconds)

> **"A wardrobe planner on Flask and MySQL: six tables, two views, seven
> triggers, a cursor procedure and fifteen hand-written queries — with a rule
> based outfit suggestion and print-ready reports."**
