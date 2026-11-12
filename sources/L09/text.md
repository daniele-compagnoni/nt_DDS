## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 9: BROADCAST COMMUNICATIONS

## Page 2 — Recap: what we know up to now
    Recap: what we know up to now
    ➢ Define a system model and specify a problem or an abstraction in terms of
    safety and liveness
    ➢ point-to-point communication abstractions
     ➢ fair-loss, stubborn or perfect links
    ➢ how to timestamp events
     ➢ physical clocks
     ➢ logical clocks                         Up to now, the focus has been on the interaction
                                               between two processes (like in a client/server
    ➢ handling failures                                        environment)
     ➢ Failure Detector
     ➢ Leader Election
*[embedded images: img-002-000.png (493x170), img-002-001.png (493x170), img-002-002.png (466x107), img-002-003.png (466x107)]*

## Page 3 — Communication in a group:
    Communication in a group:
    Broadcast
        No Failures        Crash Failures
*[embedded images: img-003-004.png (51x53), img-003-005.png (51x53), img-003-006.png (52x53), img-003-007.png (52x53), img-003-008.png (52x53), img-003-009.png (52x53), img-003-010.png (51x52), img-003-011.png (51x52), img-003-012.png (52x53), img-003-013.png (52x53), img-003-014.png (52x53), img-003-015.png (52x53), img-003-016.png (52x53), img-003-017.png (52x53), img-003-018.png (51x52), img-003-019.png (51x52), img-003-020.png (52x53), img-003-021.png (52x53), img-003-022.png (51x52), img-003-023.png (51x52), img-003-024.png (76x66), img-003-025.png (76x66), img-003-026.png (42x41), img-003-027.png (42x41), img-003-028.png (43x52), img-003-029.png (43x52), img-003-030.png (42x52), img-003-031.png (42x52), img-003-032.png (42x52), img-003-033.png (42x52), img-003-034.png (43x52), img-003-035.png (43x52), img-003-036.png (42x52), img-003-037.png (42x52), img-003-038.png (65x105), img-003-039.png (65x105)]*

## Page 4 — Best Effort Broadcast (BEB)
    Best Effort Broadcast (BEB)
    Specification
                              Broadcast (msg)   Deliver(msg)
                                          BEB

## Page 5 — Best Effort Broadcast (BEB)
    Best Effort Broadcast (BEB)
    Implementation
                    System model
                    ➢ Asynchronous system
                    ➢ perfect links
                                       BEB_Broadcast (m)      BEB_Deliver(m)
                    ➢ crash failures
                                                        BEB
                                         pp2pSend (m)         pp2pDeliver(m)
                                            Perfect Point-to-point Link

## Page 6 — Correctness
    Correctness
    Validity
     ◦ It comes from the reliable delivery property of perfect links + the fact that the sender
       sends the message to every other process in the system.
    No Duplication
     ◦ it directly follows from the No Duplication of perfect links + assumption on the
       uniqueness of messages (i.e., different messages have different identifiers).
    No Creation
     ◦ it directly follows from the corresponding property of perfect links.

## Page 7 — Observations on Best Effort
      Observations on Best Effort
      Broadcast (BEB)
                    m1                                           m2
             m1
                                        m2         m1
                              m1
                         m1                   m2
                                   m2
    ➢BEB ensures the delivery of messages as long as the sender does not fail
    ➢If the sender fails processes may disagree on whether or not deliver the message
*[embedded images: img-007-052.png (56x51), img-007-053.png (56x51)]*

## Page 8 — (Regular) Reliable Broadcast (RB)
    (Regular) Reliable Broadcast (RB)
                            RB_Broadcast (msg)    RB_Deliver(msg)
                                             RB
                           Same as BEB
                            Liveness: agreement

## Page 9 — BEB vs RB
        BEB vs RB
         p1
                                                     Satisfies BEB but not RB
                                                     (violation of the Agreement
         p2                                          Property)
         p3
                                                p1
                                 Satisfies RB
                                                p2
    Broadcast Event   Deliver Event             p3
*[embedded images: img-009-060.png (335x77), img-009-061.png (335x77), img-009-064.png (64x73), img-009-065.png (64x73), img-009-066.png (81x41), img-009-067.png (81x41)]*

## Page 10 — (Regular) Reliable Broadcast (RB)
    (Regular) Reliable Broadcast (RB)
    Implementation in Synchronous Systems
                               RB_Broadcast (m)                    RB_Deliver(m)
                                                        RB
                           BEB_Broadcast (m)      BEB_Deliver(m)            Crash (pi)
                                                                      Perfect FD
                                           BEB
                                                                          P
                           The algorithm is Lazy in the
                          sense that it retransmits only
                                when necessary
*[embedded images: img-010-070.png (436x113), img-010-071.png (436x113), img-010-072.png (295x107), img-010-073.png (295x107), img-010-074.png (147x71), img-010-075.png (147x71)]*

## Page 11 — Example
    Example
             m1                m2
    p1
                   m1
                                                               m1 m2
    p2
                        m1          m1    m2            crash(p1)
                                     m1
    p3
                   m1         crash(p1)   m1                                    m2
         BeB_Deliver         RB_Deliver        BeB_Broadcast           RB_Broadcast
*[embedded images: img-011-076.png (819x67), img-011-077.png (819x67)]*

## Page 12 — Example
         Example
                              m2
          m1
    p1
                  m1                                        m1m2
    p2
                         m1         m2           m1    crash(p1)
                                    m1
    p3
                    m1         crash(p1)   m1
          BeB_Deliver         RB_Deliver        BeB_Broadcast      RB_Broadcast
*[embedded images: img-012-084.png (819x67), img-012-085.png (819x67)]*

## Page 13 — Example
         Example
            m1                m2
    p1
                  m1
                                    m1                          m2
    p2
                         m1    crash(p1) m1       m1     m2
                                    m1
    p3
                    m1         crash(p1)   m1       m1                   m2
          BeB_Deliver         RB_Deliver        BeB_Broadcast        RB_Broadcast
*[embedded images: img-013-092.png (819x67), img-013-093.png (819x67)]*

## Page 14 — Example
         Example
            m1                m2
    p1
                  m1
                                     m1
                                                                m2
    p2
                         m1    crash(p1) m1       m1     m2
                                     m1
    p3
                    m1         crash(p1)   m1       m1
          BeB_Deliver         RB_Deliver        BeB_Broadcast        RB_Broadcast
*[embedded images: img-014-100.png (819x67), img-014-101.png (819x67)]*

## Page 15 — Example with removal of
         Example with removal of
         retransmission
             m1                m2
    p1
                   m1
                                     m1                          m2
    p2
                          m1    crash(p1) m1       m1     m2
                                      m1
    p3
                     m1         crash(p1)   m1       m1
           BeB_Deliver         RB_Deliver        BeB_Broadcast        RB_Broadcast
*[embedded images: img-015-108.png (819x67), img-015-109.png (819x67)]*

## Page 16 — Performance of Lazy RB Algorithm
    Performance of Lazy RB Algorithm
    ➢ Best case
      1 BEB message per one RB message
    ➢ Worst case
      n-1 BEB messages per one RB (this is the case with n-1 failures)
    ➢What if the FD is not perfect?

## Page 17 — (Regular) Reliable Broadcast (RB)
    (Regular) Reliable Broadcast (RB)
    Implementation in Asynchronous Systems
                                                                  RB_Deliver(m)
                                        RB_Broadcast (m)
                                                             RB
                                         BEB_Broadcast (m)        BEB_Deliver(m)
                                                           BEB
                          The algorithm is Eager in the
                            sense that it retransmits
                                 every message
*[embedded images: img-017-118.png (451x186), img-017-119.png (451x186), img-017-120.png (290x107), img-017-121.png (290x107)]*

## Page 18 — Performance of Eager RB
    Performance of Eager RB
    Algorithm
    ➢ Best case = Worst case
      n BEB messages per one RB

## Page 19 — BEB vs RB
    BEB vs RB
    p1
                               Satisfies BEB but not RB
                               (violation of the Agreement
    p2                         Property)
    p3
                          p1
           Satisfies RB
                          p2
                          p3
*[embedded images: img-019-124.png (63x74), img-019-125.png (63x74), img-019-126.png (81x41), img-019-127.png (81x41)]*

## Page 20 — Uniform Reliable Broadcast (URB)
       Uniform Reliable Broadcast (URB)
       Specification
                                                                  URB_Broadcast (msg) URB_Deliver(msg)
                                                                                          URB
                                                                        Same as BEB and RB
                                                                          Uniform agreement
                                       the set of messages delivered by a correct process is a
    Agreement on a message delivered
                                       superset of the ones delivered by a faulty one
    by any process (crashed or not)!
*[embedded images: img-020-130.png (301x148), img-020-131.png (301x148), img-020-132.png (303x72), img-020-133.png (303x72), img-020-134.png (78x42), img-020-135.png (78x42)]*

## Page 21 — BEB vs RB vs URB
         BEB vs RB vs URB
    R1                                                                 R2
    p1                      p1
    p2                      p2
    p3                      p3
                                 BEB if yellow message is sent by p1
            URB
                                 Non-correct otherwise

## Page 22 — BEB vs RB vs URB
         BEB vs RB vs URB
                                 RB if yellow message is sent by p1
             URB
                                 Non-correct otherwise
    R3                                                                R4
    p1                      p1
    p2                      p2
    p3                      p3

## Page 23 — Uniform Reliable Broadcast (URB)
    Uniform Reliable Broadcast (URB)
    Implementation in Synchronous System
                               URB_Broadcast (m)                  URB_Deliver(m)
                                                      URB
                           BEB_Broadcast (m)     BEB_Deliver(m)            Crash (pi)
                                                                     Perfect FD
                                           BEB
                                                                         P

## Page 24 — Example
         Example
         Delivered = empty                                        ack1[m1]= {p3, p2}          ack1[m1]= {p3, p2, p1}
                                                ack1[m1]= {p3}
         Pending = empty                        pending1={<p3, m1>}
         Correct = {p1, p2, p3}
    p1
                                                             m1          <P3, m1>      <P3, m1>
                                                       <P3, m1>          from p2       from p1
                         m1                            from p3
           <P3, m1>               ack2[m1]= {p3, p2}
    p2     from p3
                                                                         ack2[m1]= {p3, p2, p1}
            ack2[m1]= {p3}             <P3, m1>               <P3, m1>
            pending2={<p3, m1>}        from p2                from p1
          m1                                      ack3[m1]= {p3} ack3[m1]= {p3, p2}
    p3
               pending3 = {<p3, m1>}                                                      ack3[m1]= {p3, p2, p1}
                                                        <P3, m1>   <P3, m1>       <P3, m1>
                                                        from p3    from p2        from p1

## Page 25 — Example                                                    ack1[m1]= {p3, p2}  ack1[m1]= {
         Example                                                    ack1[m1]= {p3, p2}  ack1[m1]= {p3, p2, p1}
         Delivered = empty                                          pending1={<p3, m1>} pending1={<p3, m1>}
                                                 ack1[m1]= {p3}
         Pending = empty                         pending1={<p3, m1>}
         Correct = {p1, p2, p3}
    p1
                                                            m1
                                                        <P3, m1>          <P3, m1>      <P3, m1>
                         m1       ack2[m1]= {p3, p2}    from p3           from p2       from p1
                                  pending2={<p3, m1>}                                           correct2={p2, p3}
    p2
           ack2[m1]= {p3}                <P3, m1>                                                Crash(p1)
           pending2={<p3, m1>}           from p2
          m1
    p3
     pending3 = {<p3, m1>}                               <P3, m1>   <P3, m1>                       Crash(p1)
                                                         from p3    from p2

## Page 26 — Example
         Example
         Delivered = empty                                                                   correct1={p1, p2}
                                  ack1[m1]= {p2}      ack1[m1]= {p2, p1}
         Pending = empty
                                  pending1={<p3, m1>} pending1={<p3, m1>}
         Correct = {p1, p2, p3}
    p1
                                             m1
                                        m1                  m1
                                  <P3, m1>            <P3, m1>
                                                                    ack2[m1]= {p3, p2, p1}   Crash(p3)
                                  from p2             from p1
                                                                    pending2={<p3, m1>}
    p2
                             m1
                      m1                     m1                    m1
           ack2[m1]= {p3}            <P3, m1>                <P3, m1>
                                                             from p1        Crash(p3)
           pending2={<p3, m1>}       from p2
          m1                                ack2[m1]= {p3, p2}
    p3                                      pending2={<p3, m1>}
     pending3 = {<p3, m1>}

## Page 27 — Uniform Reliable Broadcast (URB)
    Uniform Reliable Broadcast (URB)
    Implementation in Asynchronous System
                                         URB_Broadcast (m)         URB_Deliver(m)
                                                             URB
                                          BEB_Broadcast (m)        BEB_Deliver(m)
                                                             BEB
                         !   We need to assume a majority of correct
                             processes
*[embedded images: img-027-142.png (545x355)]*

## Page 28 — Uniform Reliable Broadcast
    Uniform Reliable Broadcast
    ➢ There exists an algorithm for synchronous system using Perfect failure detector
    ➢ There exists an algorithm for asynchronous system when assuming a “majority
    of correct processes”
    ➢ Can we devise a uniform reliable broadcast algorithm for a partially
    synchronous system (using an eventually perfect failure detector) but without
    the assumption of a majority of correct processes?

## Page 29 — Probabilistic broadcast
    Probabilistic broadcast
    ➢ Message delivered 99% of the times
    ➢ Not fully reliable
    ➢ Large & dynamic groups
    ➢ Acks make reliable broadcast not scalable

## Page 30 — Ack Implosion and ack tree
    Ack Implosion and ack tree
              3.8 Probabilistic Broadcast                                                      93
                                            (a)                                (b)
              Figure 3.5: Direct vs. hierarchical communication for sending messages and receiv-
              ing acknowledgments
     Problems:
          group of processes becomes very large (say, thousands or even millions of mem-
          bers in the group), a process sending out messages and collecting acknowledgments
     Process   spends
          becomes           all its
                    overwhelmed         time
                                   by that       byFig.
                                           task (see doing      thealgorithms
                                                        3.5a). Such   ack task  inherently do
              not scale. Sometimes an efﬁcient hardware-supported broadcast mechanism is avail-
              able, and then the problem of collecting acknowledgments, also known as the ack
     Maintaining the tree structure
              implosion problem, is the worse problem of the two.
                 There are several ways to make algorithms more scalable. One way is to use some
              form of hierarchical scheme to send messages and to collect acknowledgments, for
              instance, by arranging the processes in a binary tree, as illustrated in Fig. 3.5b.
              Hierarchies can reduce the load of each process but increase the latency of the com-
              munication protocol. Additionally, hierarchies need to be reconﬁgured when faults

## Page 31 — Probabilistic Broadcast
    Probabilistic Broadcast
                              Pb_Broadcast (msg)    Pb_Deliver(msg)
                                                   PbB

## Page 32 — Gossip Dissemination
    Gossip Dissemination
    ➢ A process sends a message to a set of randomly chosen k processes
    ➢ A process receiving a message for the first time forwards it to a set of k
    randomly chosen processes (this operation is also called a round)
    ➢ The algorithm performs a maximum number of r rounds

## Page 33 — Eager Probabilistic Broadcast
    Eager Probabilistic Broadcast

## Page 34 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 3 - from Section 3.9 (except 3.9.6)
     ◦ Chapter 6 – Section 6.1
