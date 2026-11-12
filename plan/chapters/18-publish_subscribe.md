# Chapter 18 — Publish/Subscribe and Event Notification Services

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch18_publish_subscribe.tex`
- **Part 6:** Information Dissemination
- **Prerequisites (read their text first):** ch08, ch03
- **Target size:** ~18 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 49 lecture slides/pages. Fewer than 12 is almost certainly incomplete; more than 26 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `L22` pages/slides **1-49** — publish/subscribe paradigm, event-driven architecture, routing strategies, Siena, CBCB *(file: `material/DDS-Lecture22-2025-2026.pdf`)*
- `XA` pages/slides **3** — Ex5: topic-based pub/sub specification and algorithm *(file: `material/DDS-Lecture23-Compito_A.pdf`)*
- `XB` pages/slides **3** — Ex4: analysing a topic-based pub/sub algorithm *(file: `material/DDS-Lecture23-Compito_B.pdf`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

- Explain the pub/sub paradigm, decoupling (space, time, synchronisation), events/schemas, subscriptions
- Distinguish topic-, hierarchy- and content-based selection
- Describe the event-driven architecture and the event notification service (ENS), centralised vs distributed ENS with brokers
- Compare event flooding, subscription flooding and rendez-vous routing; describe Siena and CBCB (broadcast layer + content layer, forwarding tables, sender requests and update replies)
- Write and analyse pseudocode of pub/sub algorithms (exam Ex4/Ex5)

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **The pub/sub paradigm** — comprehensive paradigm, events and event schema, subscriptions, decoupling, where it is used
2. **Selection models** — topic-based, hierarchy-based, content-based with examples
3. **Event-driven architecture** — three building blocks, EDA architecture, ENS
4. **Distributed ENS and routing** — event flooding, subscription flooding, rendez-vous routing + examples, generic architecture
5. **Siena** — service interface, filter covering, routing tables
6. **CBCB** — broadcast layer (spanning trees), content layer, forwarding mechanism, forwarding tables maintenance, examples, sender requests (SR) and update replies (UR); exercise with spanning tree and tables (slides 44-49)
7. **Specification and algorithms (exam)** — topic-based pub/sub specification with No Creation, No Duplication, Subscription/Unsubscription Validity, FIFO ordering; how to implement with brokers and crash failures (XA Ex5); analysing a given algorithm under synchronous assumptions and f failures (XB Ex4)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- module box: topic-based pub/sub (as in exam A)
- algorithms: simple broker algorithm; replicated brokers
- fully solved XA Ex5 and XB Ex4
- CBCB worked example with tables

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [ ] TikZ: publisher/broker/subscriber layout; three routing strategies compared
- [ ] TikZ: CBCB spanning tree and tables

## Beyond the slides (the notes must be more complete than the lectures)

- Link to reliable broadcast (ch08): crash of brokers needs replication; ordering via FIFO channels
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Exam A Ex5 (design) and exam B Ex4 (analyse) are both pub/sub: very likely to appear again.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- XA Ex5 (write the algorithm)
- XB Ex4 (5 T/F items)
- L22 slides 44-49 exercise (spanning tree + subscription tables)
- Compare flooding strategies by message count

## Cross-references

Forward/backward links to: ch08, ch11

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [ ] `L22` p1 — Information Dissemination
- [ ] `L22` p2 — ■The publish/subscribe communication paradigm:
- [ ] `L22` p3 — ■Publish/subscribe was thought as a comprehensive solution for those problems:
- [ ] `L22` p4 — ■Events represent information structured following an event schema.
- [ ] `L22` p5 — ■Example: suppose we are dealing with an application whose
- [ ] `L22` p6 — ■Subscribers express their interests in specific events issuing
- [ ] `L22` p7 — ■From an abstract point of view the event schema defines an n-
- [ ] `L22` p8 — ■Depending on the subscription model used we distinguish various
- [ ] `L22` p9 — ■Topic-based selection: data published in the system is mostly
- [ ] `L22` p10 — ■Hierarchy-based selection: even in this case each event is
- [ ] `L22` p11 — ■Content-based selection: all the data published in the system is
- [ ] `L22` p12 — ■ Where Publish subscribe is used
- [ ] `L22` p13 — ■ EDA characteristics: three principal building blocks
- [ ] `L22` p14 — ■ EDA Architecture
- [ ] `L22` p15 — ■The Event Notification Service is usually implemented as a:
- [ ] `L22` p16 — • Modern ENSs are implemented through a set of processes, called event brokers,
- [ ] `L22` p17 — ■Event flooding: each event is broadcast from the publisher in the whole
- [ ] `L22` p18 — ■Subscription flooding: each subscription is copied on every broker, in order to
- [ ] `L22` p19-22 — 1
- [ ] `L22` p23 — ■Rendez-Vous routing: it is based on two functions, namely SN and EN, used to
- [ ] `L22` p24-25 — ■Rendez-Vous routing: example.
- [ ] `L22` p26 — ■A generic architecture of a publish/subscribe system:
- [ ] `L22` p27-28 — Siena
- [ ] `L22` p29 — ■Each node has a service interface consisting of two operations:
- [ ] `L22` p30 — ■Combined Broadcast and Content-Based (CBCB) routing scheme.
- [ ] `L22` p31 — ■The broadcast layer:
- [ ] `L22` p32-33 — ■Example:
- [ ] `L22` p34 — ■The content-based layer:
- [ ] `L22` p35 — ■The message forwarding mechanism:
- [ ] `L22` p36 — ■Example:
- [ ] `L22` p37 — ■Forwarding tables maintenance:
- [ ] `L22` p38 — ■Example: Broker 6 issues subscription s1
- [ ] `L22` p39 — ■Example: Broker 2 issues subscription s2≺s1
- [ ] `L22` p40 — ■Notice that, because of the ingress filtering rule, the RA protocol
- [ ] `L22` p41 — ■Sender Requests and Update Replies:
- [ ] `L22` p42 — ■Example: Broker 5 sends a Sender Request (SR) to refresh its
- [ ] `L22` p43 — ■Example: Update Replies (URs) are collected on the paths toward
- [ ] `L22` p44 — ■Exercise: consider the following system:
- [ ] `L22` p45 — ■Subscribers issued the following subscriptions.
- [ ] `L22` p46 — ■1: define a spanning tree associated to broker 1
- [ ] `L22` p47 — ■The content of subscription tables is computed starting from each subscriber an
- [ ] `L22` p48 — ■Routing event x=16. Notified subscribers: C, E, G.
- [ ] `L22` p49 — ■On the graph:
- [ ] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 3)
- [ ] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
