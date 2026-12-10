# Exam map — what is asked and where the book answers it

Source: past exams **A (19/02/2025)** and **B (29/01/2025)** (`XA`, `XB`) and exercise sheets `EX1–EX4`. Course exam: **written test**, "questions may cover any topic in the final syllabus" (announced at the end of the course). Past exams contain only the distributed-systems core; the **blockchain** (ch19–25) and **performance/dependability evaluation** (ch26–30) parts have no past items — they must still be complete, and the user should confirm the final syllabus.

## Structure observed (5 exercises, ~every exam)

| Ex | Type | Exam A | Exam B | Chapters |
|---|---|---|---|---|
| 1 | Theory essay: definition / specification + implementation + system model | Dependability: definition, attributes, techniques | Eventual leader election: specification, implementation, discussion of the system model | ch01, ch02, ch07 |
| 2 | 10 T/F with motivation on a **broadcast history** (BEB, RB, URB, FIFO, TO(UA/NUA, SUTO/WUTO/SNUTO/WNUTO)); includes hypotheticals ("if p3 does not deliver m5…") | yes | yes | ch08, ch11 |
| 3 | 10 T/F on a **register history** (regular vs atomic) | yes | yes | ch13 |
| 4 | Analyse an algorithm: A = flooding broadcast on a 9-node topology with f crash/Byzantine nodes; B = topic-based pub/sub algorithm under synchrony | yes | yes | ch08, ch15, ch18 |
| 5 | **Write pseudocode** from a specification: A = topic-based pub/sub with brokers; B = linearizable replicated set using URB + perfect FD | yes | yes | ch18, ch12, ch08 |

Highest yield: **ch08, ch11, ch13** (histories), then **ch07, ch12, ch18** (spec + algorithm writing), then ch15 and the rest.

## Sample question (introductory lecture, 2026-2027)

Ten T/F statements **without a history** on safe / regular / atomic / SRSW registers → ch13 (`exe:ch13-statements`), Appendix B. Expect definition-level T/F items besides the history-based ones.

## Exercise sheets → chapters

| Sheet | Item | Topic | Chapter |
|---|---|---|---|
| EX1 | Ex1 | internal/external sync, Cristian bounds with latencies 1 ms / 2 ms | ch04 |
| EX1 | Ex2–Ex4 | happened-before, scalar/vector timestamping, reconstruct execution from vector clocks | ch05 |
| EX1 | Ex5 | perfect link between non-adjacent processes on a line | ch03 |
| EX2 | Ex1 | perfect failure detector with channel types A (timely) / B (probabilistic) | ch07 |
| EX2 | Ex2 | leader election on a line with neighbour oracle (solution given) | ch07 |
| EX2 | Ex3 | complete a run to get URB / RB-not-URB / BEB-not-RB | ch08 |
| EX2 | Ex4 | crash-tolerant mutual exclusion with a perfect FD (coordinator solution given) | ch06 |
| EX3 | Ex1 | all causal-order sequences; FIFO-not-causal completion | ch11 |
| EX3 | Ex2 | perfect failure detector on a line with oracle | ch07 |
| EX3 | Ex3 | uniform reliable broadcast on a ring | ch08 |
| EX3 | Ex4 | regular RB under transient failures | ch08 |
| EX3 | Ex5 | FIFO broadcast algorithm properties over perfect vs fair-loss links | ch11 |
| EX4 | Ex1, Ex2, Ex6 | causal + total order sequences/completions | ch11 |
| EX4 | Ex3 | atomic register algorithm with ◇P / modified write | ch13 |
| EX4 | Ex4 | (1,N) atomic register on a ring with P | ch13 |
| EX4 | Ex5 | all possible read values, regular vs atomic | ch13 |
| L20 | slide-23 exercise | Byzantine regular register | ch16 |
| L22 | slides 44–49 exercise | CBCB spanning tree and tables | ch18 |

## Question types the book must train (each has a method box in Appendix A)

1. Decide the strongest broadcast specification a run satisfies; evaluate hypotheticals.
2. Decide TO(·,·)/FIFO/causal compliance; enumerate all valid delivery sequences.
3. Read register histories: allowed read values (regular/atomic), implications between reads.
4. State a specification (events + labelled properties) from memory.
5. Describe an implementation and its **system model** (links, failure detector, synchrony, f).
6. Write new pseudocode in the course notation; argue correctness.
7. Analyse a given algorithm: which properties hold under which failure/timing assumptions (crash vs Byzantine, f bounds).
8. Quantitative: clock sync accuracy, timestamps, quorum sizes, queueing, availability.
