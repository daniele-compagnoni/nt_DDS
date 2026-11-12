## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 11: CONSEN SUS

## Page 2 — Consensus Problem
    Consensus Problem
    ➢A group of processes must agree on a value that has been proposed by one of
    them (e.g., commit/abort of a transaction).
    ➢It is an abstraction of a class of problems where processes start with their
    opinion and then converge on one of them
    ➢It is a fundamental problem
    ➢We study algorithms working on weak models

## Page 3 — Consensus Example
    Consensus Example
                     General 4
                                 Army 4
               General 1                       General 3
               Army 1                           Army 3
                  General 2
                                 Army 2
          Generals have to reach consensus between attack and get back

## Page 4 — Consensus Definition
    Consensus Definition
    ➢Set of initial values ∈ {0,1}.
    ➢Every process has to decide the same value ∈ {0,1} based on the initial
    proposals.
                          p1     p2   p3     p4     p5         p6
         Initial Values   0       1    0      1      0         0
                                                         Consensus Protocol
     Consensus Values     1       1    1      1      X         1

## Page 5 — Consensus Specification
    Consensus Specification
                              Propose (v)   Decide(v)
                                     Consensus

## Page 6 — FLP Impossibility Result
    FLP Impossibility Result
                     no algorithm can guarantee to reach
                  consensus in an asynchronous system, even
                        with one process crash failure.
                    Fisher, Lynch e Patterson (FLP result)
             Ref: Journal of the ACM, Vol. 32, No. 2, April 1985.

## Page 7 — A Consensus Implementation in Synchronous
    A Consensus Implementation in Synchronous
    Systems: Flooding Consensus
    Basic Idea:
     ➢ Processes exchange their values
     ➢ when all the proposals from correct processes are available a one value can be chosen
    Problem:
     ➢ due to failures, some values can be lost
    Solution:
     ➢A value can be selected only when no failures happen during the communication

## Page 8 — A Consensus Implementation in Synchronous
    A Consensus Implementation in Synchronous
    Systems: Flooding Consensus
                                           Propose (v)               Decide(v’)
                                                         Consensus
                                     BEB_Broadcast (m) BEB_Deliver(m)    Crash (p i)
                                                                      Perfect FD
                                                 BEB
                                                                          P

## Page 9 — Decide(3)
                                                                                              Decide(3)
                   Propose(5)      Proposal1[1]={5, 3}  Proposal1[1]={5, 3}
                                   receivedFrom[1]={p2} receivedFrom[1]={p2, p1}
        p1          Proposal1[1]={5}                                             From p3 Decision =3
                                                                                                   1
                                       From p2             From p1
                                                                      Proposal1[1]={5, 3, 7}
                                                                      receivedFrom[1]={p2, p1, p3}
                    Propose(3)                                                                         Decide(3)
                                          Proposal2[1]={3}     Proposal2[1]={5, 3}
                                          receivedFrom[1]={p2} receivedFrom[1]={p2, p1}
       p2
               Proposal2[1]={3}                                                         From p3 Decision =3
                                                                                                          2
                                            From p2               From p1
                                                                             Proposal2[1]={5, 3, 7}
                                                                             receivedFrom[1]={p2, p1, p3}
                                                                                                       Decide(3)
                    Propose(7)             Proposal3[1]={3, 7}  Proposal3[1]={5, 3}
                                           receivedFrom[1]={p2} receivedFrom[1]={p2, p1}
       p3
                    Proposal3[1]={7}                                                     From p3 Decision =3
                                                                                                           3
                                             From p2               From p1
                                                                              Proposal3[1]={5, 3, 7}
    Correct={p1, p2, p3}                                                      receivedFrom[1]={p2, p1, p3}
    Round=1
    Decision=⏊
    receivedFrom[0]={p1, p2, p3}
    Proposals[0]={}

## Page 10 — Decide(3)
                                                                                              Decide(3)
                   Propose(5)      Proposal1[1]={5, 3}  Proposal1[1]={5, 3}
                                   receivedFrom[1]={p2} receivedFrom[1]={p2, p1}
        p1          Proposal1[1]={5}                                              From p3 Decision =3
                                                                                                    1
                                       From p2             From p1
                                                                       Proposal1[1]={5, 3, 7}
                                                                       receivedFrom[1]={p2, p1, p3}
                    Propose(3)
       p2
               Proposal2[1]={3}
                                                                                                    Decide(3)
                    Propose(7)            Proposal3[1]={5}
                                          receivedFrom[1]={p1}
       p3
                    Proposal3[1]={7}                               From p3                          Decision3=3
                                            From p1     Proposal3[1]={5, 7}
    Correct={p1, p2, p3}                                receivedFrom[1]={p1, p3}
    Round=1
    Decision=⏊
    receivedFrom[0]={p1, p2, p3}
    Proposals[0]={}

## Page 11 — Decide(3)
                                                                                              Decide(3)
                   Propose(5)      Proposal1[1]={5, 3}  Proposal1[1]={5, 3}
                                   receivedFrom[1]={p2} receivedFrom[1]={p2, p1}
        p1          Proposal1[1]={5}                                              From p3 Decision =3
                                                                                                    1
                                       From p2             From p1
                                                                       Proposal1[1]={5, 3, 7}
                                                                       receivedFrom[1]={p2, p1, p3}
                    Propose(3)
       p2
               Proposal2[1]={3}
                                                                                                          Decide(3)
                    Propose(7)            Proposal3[1]={5, 7}                           round3=2
                                          receivedFrom[1]={p1}               Correct={p1, p3}
       p3
                    Proposal3[1]={7}                               From p3                                Decision3=3
                                            From p1     Proposal3[1]={5, 7}      Crash (p2)
    Correct={p1, p2, p3}                                receivedFrom[1]={p1, p3}
    Round=1
    Decision=⏊
    receivedFrom[0]={p1, p2, p3}
    Proposals[0]={}

## Page 12 — Correctness and Performance
    Correctness and Performance
    Correctness
     ➢ Validity and integrity follow from the properties on the communication channels
     ➢Termination. At most after N rounds processes decide
     ➢ Agreement. The same deterministic function is applied to the same values by correct
      processes
    Performance
     ➢Best Case (No failures). One communication round (2N 2 messages)
     ➢Worst case (n-1 failures). N2 messages exchanged for each communication step and at
      most N rounds => N3 messages

## Page 13 — Decide(5)
                                                                                                             Decide(5)
                   Propose(5)          Proposal1[1]={5}                                    round1=2
                                       receivedFrom[1]={p1}                 Correct={p1, p3}
        p1          Proposal1[1]={5}                              From p3
                                         From p1                                                Proposal1[2]={5, 7}
                                                       Proposal1[1]={5, 7}      Crash (p2)
                                                                                                receivedFrom[2]={p1, p3
                                                       receivedFrom[1]={p1, p3}
                                                                                               Decide(3)
                    Propose(3) Proposal2[1]={3}     Proposal2[1]={5, 3}
                               receivedFrom[1]={p2} receivedFrom[1]={p2, p1}
       p2
               Proposal2[1]={3}                                                 From p3 Decision =3
                                                                                                 1
                                   From p2                From p1   Proposal2[1]={5, 3, 7}
                                                                    receivedFrom[1]={p2, p1, p3}
                                                                                                             Decide(5)
                    Propose(7)           Proposal3[1]={5, 7}                             round3=2
                                         receivedFrom[1]={p1}                 Correct={p1, p3}
       p3
                    Proposal3[1]={7}                                From p3
                                             From p1     Proposal3[1]={5, 7}      Crash (p2)
    Correct={p1, p2, p3}                                 receivedFrom[1]={p1, p3}
    Round=1
    Decision=⏊
    receivedFrom[0]={p1, p2, p3}
    Proposals[0]={}

## Page 14 — Uniform Consensus Specification
    Uniform Consensus Specification
                            Propose (v)   Decide(v)
                               Uniform Consensus

## Page 15 — Uniform Consensus and Flooding
    Uniform Consensus and Flooding
    Consensus algorithm
    Does the flooding consensus algorithm (described in the previous slides) satisfy
    the Uniform Consensus specification?

## Page 16 — Uniform Consensus Implementation in
    Uniform Consensus Implementation in
    Synchronous Systems
                                        Propose (v)             Decide(v’)
                                               Uniform Consensus
                                                      UC
                                  BEB_Broadcast (m) BEB_Deliver(m)   Crash (p i)
                                                                 Perfect FD
                                              BEB
                                                                     P
         No more related to the
                round                                 Decision only at the end
                                                      Cleaned at the beginning
                                                           of each round
*[embedded images: img-016-004.png (227x168), img-016-005.png (227x168), img-016-006.png (211x71), img-016-007.png (211x71), img-016-010.png (433x76), img-016-011.png (433x76), img-016-012.png (215x48), img-016-013.png (215x48), img-016-016.png (401x68), img-016-017.png (401x68), img-016-018.png (226x72), img-016-019.png (226x72)]*

## Page 17 — Decide(5)
                                                                                                            Decide(5)
                Propose(5) Proposal1={5}          Proposal1={5, 7}                            Round=2 Round=3
                           receivedFrom1={p1}     receivedFrom1={p1, p3}   Correct={p1, p3}
     p1      Proposal1={5}
                              From p1             From p3                   Crash (p2)
                 Propose(3)                                           Proposal2={5, 3, 7}
                                                                      receivedFrom2={p2, p1, p3}
    p2
            Proposal2={3}                                                  From p3
                              From p2                From p1
                                                                                           Round=2           Decide(5)
                 Propose(7)                            Proposal3={5, 7}                                Round=3
                                                       receivedFrom3={p1, p3} Correct={p1, p3}
    p3
              Proposal3={7}                                    From p3
                                        From p1                               Crash (p2)
    Correct={p1, p2, p3}
    Round=1
    Decision=⏊
    receivedFrom={}
    Proposals={}

## Page 18 — Decide(5)
                                                                                                            Decide(5)
                Propose(5) Proposal1={5}          Proposal1={5, 7}                            Round=2 Round=3
                           receivedFrom1={p1}     receivedFrom1={p1, p3}   Correct={p1, p3}
     p1      Proposal1={5}
                              From p1             From p3                   Crash (p2)
                 Propose(3)                                           Proposal2={5, 3, 7}        Round=2
                                                                      receivedFrom2={p2, p1, p3}
    p2
            Proposal2={3}                                                  From p3
                              From p2                From p1
                                                                                                             Decide(5)
                                                       Proposal3={5, 7}                    Round=2     Round=3
                 Propose(7)
                                                       receivedFrom3={p1, p3} Correct={p1, p3}
    p3
              Proposal3={7}                                    From p3
                                        From p1                               Crash (p2)
    Correct={p1, p2, p3}
    Round=1
    Decision=⏊
    receivedFrom={}
    Proposals={}

## Page 19 — Correctness and Performance
     Correctness and Performance
    Correctness
    ➢The validity and integrity properties follow from the algorithm and from the properties of best-effort
     broadcast
    ➢The termination property is ensured as all correct processes reach round N and decide in that round
      ➢ the strong completeness property of the failure detector implies that no correct process waits indefinitely for a
        message from a process that has crashed, as the crashed process is eventually removed from correct.
    ➢The uniform agreement holds because all processes that reach round N have the same set of values
     in their variable proposalset.
    Performance
    ➢ N communication steps and O(N3) messages for all correct processes to decide

## Page 20 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 5, Sections 5.1.1, 5.1.2, 5.2.1, 5.2.2
