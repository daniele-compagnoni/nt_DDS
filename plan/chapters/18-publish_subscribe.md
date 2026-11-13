# Chapter 18 — Publish/Subscribe and Event Notification Services

- **Status:** reviewed   <!-- not-started | drafting | written | reviewed | final -->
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

- [x] TikZ: publisher/broker/subscriber layout; three routing strategies compared
- [x] TikZ: CBCB spanning tree and tables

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

- [x] `L22` p1 — Information Dissemination
- [x] `L22` p2 — ■The publish/subscribe communication paradigm:
- [x] `L22` p3 — ■Publish/subscribe was thought as a comprehensive solution for those problems:
- [x] `L22` p4 — ■Events represent information structured following an event schema.
- [x] `L22` p5 — ■Example: suppose we are dealing with an application whose
- [x] `L22` p6 — ■Subscribers express their interests in specific events issuing
- [x] `L22` p7 — ■From an abstract point of view the event schema defines an n-
- [x] `L22` p8 — ■Depending on the subscription model used we distinguish various
- [x] `L22` p9 — ■Topic-based selection: data published in the system is mostly
- [x] `L22` p10 — ■Hierarchy-based selection: even in this case each event is
- [x] `L22` p11 — ■Content-based selection: all the data published in the system is
- [x] `L22` p12 — ■ Where Publish subscribe is used
- [x] `L22` p13 — ■ EDA characteristics: three principal building blocks
- [x] `L22` p14 — ■ EDA Architecture
- [x] `L22` p15 — ■The Event Notification Service is usually implemented as a:
- [x] `L22` p16 — • Modern ENSs are implemented through a set of processes, called event brokers,
- [x] `L22` p17 — ■Event flooding: each event is broadcast from the publisher in the whole
- [x] `L22` p18 — ■Subscription flooding: each subscription is copied on every broker, in order to
- [x] `L22` p19-22 — 1
- [x] `L22` p23 — ■Rendez-Vous routing: it is based on two functions, namely SN and EN, used to
- [x] `L22` p24-25 — ■Rendez-Vous routing: example.
- [x] `L22` p26 — ■A generic architecture of a publish/subscribe system:
- [x] `L22` p27-28 — Siena
- [x] `L22` p29 — ■Each node has a service interface consisting of two operations:
- [x] `L22` p30 — ■Combined Broadcast and Content-Based (CBCB) routing scheme.
- [x] `L22` p31 — ■The broadcast layer:
- [x] `L22` p32-33 — ■Example:
- [x] `L22` p34 — ■The content-based layer:
- [x] `L22` p35 — ■The message forwarding mechanism:
- [x] `L22` p36 — ■Example:
- [x] `L22` p37 — ■Forwarding tables maintenance:
- [x] `L22` p38 — ■Example: Broker 6 issues subscription s1
- [x] `L22` p39 — ■Example: Broker 2 issues subscription s2≺s1
- [x] `L22` p40 — ■Notice that, because of the ingress filtering rule, the RA protocol
- [x] `L22` p41 — ■Sender Requests and Update Replies:
- [x] `L22` p42 — ■Example: Broker 5 sends a Sender Request (SR) to refresh its
- [x] `L22` p43 — ■Example: Update Replies (URs) are collected on the paths toward
- [x] `L22` p44 — ■Exercise: consider the following system:
- [x] `L22` p45 — ■Subscribers issued the following subscriptions.
- [x] `L22` p46 — ■1: define a spanning tree associated to broker 1
- [x] `L22` p47 — ■The content of subscription tables is computed starting from each subscriber an
- [x] `L22` p48 — ■Routing event x=16. Notified subscribers: C, E, G.
- [x] `L22` p49 — ■On the graph:
- [x] `XA` (Past exam A (19/02/2025)) — every exercise assigned to this chapter above (pages 3)
- [x] `XB` (Past exam B) — every exercise assigned to this chapter above (pages 3)

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Plan: paradigm+schema+matching / selection models / EDA+ENS / four routing strategies (counts, mapping intersection rule) / Siena (covering) / CBCB (B, Fc, forwarding formula, RA ingress filtering, inflation, SR/UR, slides 38-43 examples reconstructed) / slides 44-49 exercise fully tabulated (tree, 14 tables, event x=16 path, 7 vs 14 messages) / spec tps + crash-tolerant replicated-broker algorithm (own design, history replay + seq numbers) / XB Ex4 table.
- XA Ex5: the course gives no model solution; the algorithm is my own design (assumes >=1 correct broker, perfect links). XB Ex4: algorithm reconstructed from the page image (Algorithms 1-3); verdicts 1 T, 2 T (for correct subscribers; doubt: a crashed subscriber), 3 F, 4 F, 5 T. Doubt: item 2 if the intended answer treats crashed subscribers.
- Slide notes: L22 slide 26 (generic architecture, image from a survey) summarised only in one sentence; slide 17-22 routing figures used only through their text. Siena author initials not on bib (cited textually). Slide 38-43 broker topology read from the images (links 1-2,1-3,1-5,3-4,3-5,4-2,4-6).
- Beyond: counts example, rendez-vous mappings, user-level remarks flagged.

### Review 2026-11-13
(Entry recorded by the coordinator from the reviewer's hand-back report; the reviewer's own log write did not persist. The chapter edits below were verified present in `ch18_publish_subscribe.tex`.)
- Slides 44-49 recomputed independently: spanning tree of 14 edges; 14 tables equal slide 47; event x=16 reaches C, E, G with 7 broker messages versus 14 for flooding; exercise (b) x=95 gives A, B, I and (c) x=7 gives C, E, F, H; flooding-count exercise (38000 vs 15900 messages, 190 messages/s). RA and SR/UR examples match slides 38-43.
- ERROR fixed: slide 26 (generic architecture) was described wrongly; replaced by the actual stack (matching; event routing: flooding, selective diffusion, gossiping; overlay infrastructure: broker, structured/unstructured P2P; network protocols).
- ERROR fixed: T/F item 5 was a tautology answered False; now "x>10 covers x<5" (False) with justification rewritten.
- WARN fixed: Siena figure drew link 1-2 grey although the RA tree rooted at broker 2 uses it; only 1-5 is unused by the RA trees. Caption corrected.
- XA Ex5 replicated-broker algorithm (agent-made design) traced, no bug found; TPS1-5 hold assuming at least one correct broker; TPS3 vacuous for events from a publisher that crashes before reaching any broker (stated in the chapter).
- XB Ex4: reconstruction faithful to the exam; it is on XB page 2 (the brief says page 3). Verdicts 1 T, 2 T, 3 F, 4 F, 5 T; item 2 is True for correct subscribers only.
- Open NIT: the exam's subscriber code tests `e not in notified[t]` but adds a pair to `notified`, so it never removes duplicates; the chapter does not mention this.
