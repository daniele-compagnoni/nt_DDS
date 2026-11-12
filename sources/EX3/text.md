## Page 1 — Dependable Distributed Systems
                             Dependable Distributed Systems
                  Master of Science in Engineering in Computer Science
                                    Lecture 17 – Exercises
                                     November 6th, 2025
    Ex 1: Let us consider the following partial execution
    Answer the following points:
       1. Provide all the possible sequences satisfying Causal Order
       2. Complete the execution to have a run satisfying FIFO order but not causal order
    Ex 2: Consider a distributed system constituted by n processes ∏={p1, p2… pn}
    with unique identifiers that exchange messages through FIFO perfect point-to-point
    links and are structured through a line (i.e., each process pi can exchange messages only
    with processes pi-1 and pi+1 when they exists). Processes may crash and each process is
    equipped with a perfect oracle (having the interface new_right(p) and new_left(p))
    reporting a new neighbor when the previous one is failing.
    Write the pseudo-code of an algorithm implementing a Perfect failure detector
    primitive.
    Ex 3: Consider a distributed system constituted by n processes ∏={p1, p2… pn}
    with unique identifiers that exchange messages through perfect point-to-point links and
    are structured through a ring (i.e., each process pi can exchange messages only with
    processes and pi+1(mod n)). Processes may crash and each process is equipped with a
    perfect oracle (having the interface new_next(p)) reporting a new neighbor when the
    previous one is failing.
    Write the pseudo-code of an algorithm implementing a Uniform Reliable Broadcast
    communication primitive.
*[embedded images: img-001-000.png (622x184)]*

## Page 2 — Ex 4: A transient failure is a failure that affects a process temporarily and that
    Ex 4: A transient failure is a failure that affects a process temporarily and that
    randomically alter the state of the process (i.e., when the process is affected by a
    transient failure, its local variables assume a random value).
    Let us consider a distributed system composed by N processes where fc processes can
    fail by crash and ft processes can suffer transient failures between time t0 and tstab.
    Let us consider the following algorithm implementing the Regular Reliable Broadcast
    specification
    Answer to the following questions:
       1. For every property of the Regular Reliable Broadcast specification, discuss if it
          is guaranteed between time t0 and tstab and provide a motivation for your
          answer.
       2. For every property of the Regular Reliable Broadcast specification, discuss if it
          is eventually guaranteed after tstab and provide a motivation for your answer.
       3. Assuming that the system is synchronous, explain if and how you can modify
          the algorithm (no pseudo-code required) to guarantee that No Duplication,
          Validity and Agreement properties will be eventually guaranteed after tstab.
*[embedded images: img-002-001.png (557x759), img-002-002.png (557x759)]*

## Page 3 — Ex 5: Let us consider the following algorithm
    Ex 5: Let us consider the following algorithm
                                  upon event ⟨ frb, Init ⟩ do
                                    lsn := 0;
                                    pending := ∅;
                                    next := [1]N ;
                                  upon event ⟨ frb, Broadcast | m ⟩ do
                                  for each p do
                                     trigger ⟨ l, send | p, [DATA, self, m, lsn] ⟩;
                                  lsn := lsn + 1;
                                  upon event ⟨ l, deliver | p, [DATA, s, m, sn] ⟩ do
                                    pending := pending ∪ {(s, m, sn)};
                                  while exists (s, m′, sn′) ∈ pending such that sn′ = next[s] do
                                    next[s] := next[s] + 1;
                                    pending := pending \ {(s, m′ , sn′ )};
                                   trigger ⟨ frb, Deliver | s, m′ ⟩;
    Let us consider the following properties:
        ● Validity: If a correct process p broadcasts a message m, then p eventually
            delivers m.
        ● No duplication: No message is delivered more than once.
        ● No creation: If a process delivers a message m with sender s, then m was
            previously broadcast by process s.
        ● Agreement: If a message m is delivered by some correct process, then m is
            eventually delivered by every correct process.
        ● FIFO delivery: If some process broadcasts message m1 before it broadcasts
            message m2, then no correct process delivers m2 unless it has already delivered
            m1.
    Assuming that every process may fail by crash, address the following points:
        1. Considering that messages are sent by using perfect point to point links, for each
            property mentioned, discuss if it satisfied or not and provide a motivation for
            your answer;
        2. Considering that messages are sent by using fair loss links, for each property
            mentioned, discuss if it satisfied or not and provide a motivation for your
            answer.
