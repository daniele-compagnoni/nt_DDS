## Page 1 — Dependable Distributed Systems
                             Dependable Distributed Systems
                  Master of Science in Engineering in Computer Science
                                               AA 2025/2026
                                             November 13th, 2025
    Ex 1: Consider the partial execution depicted in the Figure
                             m1
                        m3         m2
            P1
                                        m2
                                               m4
                                                                      broadcast
            P2                                      m4
                                       m2
                   m1
            P3                                      m4
                             m3
                                                                      deliver
            P4
    Answer to the following questions:
       1. Provide ALL the possible delivery sequences that satisfies causal order and TO
          (UA, SUTO).
       2. Complete the execution in order to have a run satisfying TO (UA WNUTO),
          FIFO order Broadcast but not Causal Order Broadcast.
       3. Complete the execution in order to have a run satisfying Regular Reliable
          Broadcast but not Uniform Reliable Broadcast and not satisfying Total Order.
    NOTE: In order to solve the exercise, you can only add broadcast, deliveries and
    failures.
    Ex 2: Given the partial execution in Figure, provide all the delivery sequences such that
    both total order and causal order are satisfied
             m1
                        m1
                                  m2
                                                                                  Broadcast
                                                m2                                Deliver
                     m3                                  m4

## Page 2 — Ex 3: Let us consider the following algorithm implementing a (1, N) atomic register in
        Ex 3: Let us consider the following algorithm implementing a (1, N) atomic register in
        synchronous system.
    1 upon event ⟨ onar, Init ⟩ do
    2 (ts, val) := (0, ⊥);                                  14. upon event ⟨ beb, Deliver | p, [WRITE, ts', v′] ⟩ do
    3 correct := Π;
                                                            15. if ts′ > ts then
    4 writeset := ∅;
    5 readval := ⊥;                                         16.          (ts, val) := (ts′ , v′ );
    6 reading := FALSE;                                     17. trigger ⟨ pl, Send | p, [ACK] ⟩;
    7   uponevent⟨P,Crash |p⟩do                             18. upon event ⟨ pl, Deliver | p, [ACK] ⟩ then
    8   correct := correct \ {p};                           19. writeset := writeset ∪ {p};
    9 upon event ⟨ onar, Read ⟩ do                          20. upon correct ⊆ writeset do
    10 reading := TRUE;                                     21. writeset := ∅;
    11 readval := val;                                      22. if reading = TRUE then
    12 trigger ⟨ beb, Broadcast | [WRITE, ts, val] ⟩;       23.        reading := FALSE;
                                                            24.        trigger ⟨ onar, ReadReturn | readval ⟩;
    13 upon event ⟨ onar, Write | v ⟩ do                    25. else
       trigger ⟨ beb, Broadcast | [WRITE, ts + 1, v] ⟩;     26      trigger ⟨ onar, WriteReturn ⟩;
        Assuming that messages are sent by using perfect point-to-point links and that the
        broadcast is best effort answer the following questions:
             1. Discuss what does it happen to every atomic register property (i.e., termination,
                validity, and ordering) if the failure detector in eventually perfect and not
                perfect.
             2. Discuss what does it happen to every atomic register property (i.e., termination,
                validity, and ordering) if we change line 12 with trigger ⟨ beb, Broadcast |
                [WRITE, ts+1, val] ⟩;
        Ex 4: Consider a distributed system composed of n processes p1, p2,… pn connected
        through a ring topology. Initially, each process knows the list of correct processes and
        maintains locally a next variable where it stores the id of the following process in the
        ring.
        Each process can communicate only with its next through FIFO perfect point-to-point
        channels (i.e. the process whose id is stored in the next variable).
        Processes may fail by crash and each process has access to a perfect failure detector.
        Write the pseudo-code of a distributed algorithm implementing a (1, N) atomic register.

## Page 3 — Ex 5: Consider the execution depicted in the following figure and answer the questions
    Ex 5: Consider the execution depicted in the following figure and answer the questions
       1. Define ALL the values that can be returned by read operations (Rx) assuming
          the run refers to a regular register.
       2. Define ALL the values that can be returned by read operations (Rx) assuming
          the run refers to an atomic register.
    Ex 6: Let us consider the following partial execution
    Answer the following points:
       1. Provide the list al all the possible delivery sequences that satisfy both Total
          Order and Causal Order.
       2. Complete the history (by adding the missing delivery events) to satisfy Total
          Order but not Causal Order.
       3. Complete the history (by adding the missing delivery events) to satisfy FIFO
          Order but not Causal Order nor Total Order.
*[embedded images: img-003-000.png (487x156), img-003-001.png (469x176)]*
