## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 12: CONSEN SUS - PAXOS

## Page 2 — Impossibility Result
    Impossibility Result
                  Impossibility of Consensus in asynchronous
                    systems in the presence also of a single
                                     crash
                    Fisher, Lynch e Patterson (FLP result).
             Ref: Journal of the ACM, Vol. 32, No. 2, April 1985.

## Page 3 — Paxos
    Paxos
    The Paxos family of algorithms was introduced in 1999 to provide a viable
    solution to consensus in asynchronous settings:
     ◦ Safety is always guaranteed
     ◦ The algorithm makes some progress (liveness) only when the network behaves in a
       “good way” for long enough periods of time (partial synchrony).

## Page 4 — Paxos – recap about properties
    Paxos – recap about properties
    Let us think about what the protocol should do.
     ◦ Only a value that has been proposed may be chosen
     ◦ Only a single value is chosen
     ◦ A process never learns that a value has been chosen unless it actually has been

## Page 5 — Paxos – System model and basic
    Paxos – System model and basic
    assumptions
    ➢Agents operate at arbitrary speed, may fail by stopping (and may restart).
     • Observation: Since all agents may fail after a value is chosen and then restart, a
       solution is impossible unless some information can be remembered by an agent that
       has failed and restarted.
    ➢ Messages can take arbitrarily long to be delivered, can be duplicated, and can
    be lost, but they are not corrupted.

## Page 6 — Paxos - Actors
    Paxos - Actors
    Actors in the basic Paxos protocol
      ◦ Proposers: propose a value
      ◦ Acceptors: processes that must commit on a final decided value
      ◦ Learners: passively assist to the decision and obtain the final decided value

## Page 7 — Paxos: choosing a value
    Paxos: choosing a value
    The easiest way to solve the problem is to have a single acceptor
     ◦ A proposer sends a proposal to the acceptor
     ◦ The acceptor choses the first proposed value it receives and informs
       everybody about its choice
                                                                             A
    What if the only acceptor fails ?
                                                                    v1            vn
    => We must have more than one acceptor                                   v2
                                                                   P     P             P
*[embedded images: img-007-000.png (45x45), img-007-001.png (45x45), img-007-002.png (49x55), img-007-003.png (49x55), img-007-004.png (44x45), img-007-005.png (44x45), img-007-006.png (47x56), img-007-007.png (47x56), img-007-008.png (45x45), img-007-009.png (45x45), img-007-010.png (47x56), img-007-011.png (47x56), img-007-012.png (45x45), img-007-013.png (45x45), img-007-014.png (47x56), img-007-015.png (47x56)]*

## Page 8 — Paxos: choosing a value
    Paxos: choosing a value
    Having Multiple acceptors                                                 A    A        A
     ◦ Each proposer sends a proposal to a set of acceptors
     ◦ Each acceptor needs to chose a value                          v1
                                                                                       vn
                                                                              v2
                                                                     P    P                 P
            Each Acceptor may receive a different set of proposals
*[embedded images: img-008-016.png (45x44), img-008-017.png (45x44), img-008-018.png (49x55), img-008-019.png (49x55), img-008-020.png (44x44), img-008-021.png (44x44), img-008-022.png (47x55), img-008-023.png (47x55), img-008-024.png (45x44), img-008-025.png (45x44), img-008-026.png (47x55), img-008-027.png (47x55), img-008-028.png (45x44), img-008-029.png (45x44), img-008-030.png (47x55), img-008-031.png (47x55), img-008-032.png (45x44), img-008-033.png (45x44), img-008-034.png (49x55), img-008-035.png (49x55), img-008-036.png (45x44), img-008-037.png (45x44), img-008-038.png (48x55), img-008-039.png (48x55), img-008-040.png (253x199)]*

## Page 9 — Paxos: choosing a value
                 Paxos: choosing a value
                 p1
                      V1
    PROPOSERS
                                So far…
                                a1 received v1, v2 and v3
                 p2             a2 received v2 and v1
                      V2        a3 received v3
                 p3
                       V3
                 a1
                                          How can we guarantee
     ACCEPTORS                             that acceptors do not
                 a2
                 a3                       chose different values?
*[embedded images: img-009-041.png (453x42), img-009-042.png (453x42), img-009-043.png (428x45), img-009-044.png (428x45)]*

## Page 10 — Paxos: choosing a value
    Paxos: choosing a value
                                                                             A    A        A
    A possible solution….                                           v1
     ◦ An acceptor may accept at most one value
                                                                                      vn
     ◦ A value is chosen when a majority of acceptors accept it              v2
                                                                   P     P                 P
             The majority is needed to guarantee that only a value is accepted
*[embedded images: img-010-047.png (45x44), img-010-048.png (45x44), img-010-049.png (49x55), img-010-050.png (49x55), img-010-051.png (44x44), img-010-052.png (44x44), img-010-053.png (47x55), img-010-054.png (47x55), img-010-055.png (45x44), img-010-056.png (45x44), img-010-057.png (47x55), img-010-058.png (47x55), img-010-059.png (45x44), img-010-060.png (45x44), img-010-061.png (47x55), img-010-062.png (47x55), img-010-063.png (45x44), img-010-064.png (45x44), img-010-065.png (49x55), img-010-066.png (49x55), img-010-067.png (45x44), img-010-068.png (45x44), img-010-069.png (48x55), img-010-070.png (48x55), img-010-071.png (253x199)]*

## Page 11 — Paxos: choosing a value
    Paxos: choosing a value
     Which value should be accepted by every
                   acceptor?
    P1: An acceptor must accept the first proposal it receives
    Problem: if several values are concurrently proposed by
    different proposers, none of them could reach the needed
    majority. We have a sort of deadlock.
*[embedded images: img-011-072.png (824x44), img-011-073.png (824x44), img-011-074.png (195x44), img-011-075.png (195x44)]*

## Page 12 — Paxos: choosing a value
                 Paxos: choosing a value
                 p1
                      V1
    PROPOSERS
                                 Given P1
                 p2              a1 received v1 first
                                 a2 received v2 first
                      V2         a3 received v3 first
                 p3
                       V3
                                                                o  u l d
                                                       o r s  h
                                                 ce p t            le
                 a1
                                           n a c          u  lti p
                                         A             m
     ACCEPTORS                                  ce p t            !
                 a2
                                            a c          o sa  l s
                 a3                               pro  p
*[embedded images: img-012-076.png (461x181), img-012-077.png (461x181), img-012-078.png (371x154), img-012-079.png (371x154), img-012-080.png (253x120), img-012-081.png (253x120)]*

## Page 13 — Paxos: choosing a value
    Paxos: choosing a value
    Solution
     ◦ We keep track of different proposal assigning them a proposal number that is unique
       (total order of proposals)
     ◦ A value is chosen when a single proposal with that value has been accepted by a
       majority of the acceptors (chosen proposal).
     ◦ We can allow multiple proposal to be accepted, but all accepted proposals must have
       the same value.
    P2: if a proposal with value v is chosen, every higher-numbered proposal that is
                                    chosen has value v

## Page 14 — Paxos: choosing a value
    Paxos: choosing a value
    For a value v to be chosen, a proposal containing it must have been accepted by
    at least one acceptor…
    …thus:
    P2a: if a proposal with value v is accepted, every higher-numbered proposal that
                          is accepted by any acceptor has value v
    One more problem: What if a proposal with value v is accepted while an acceptor
    c never saw it ?
    A new proposer could wake up and propose to c a different value v’ that c must
    accept due to P1

## Page 15 — Paxos: choosing a value
    Paxos: choosing a value
    We must slightly modify P2a to take into account this case:
      P2b: if a proposal with value v is chosen, every higher-numbered proposal
                          issued by any proposer has value v
           How can we guarantee P2b ?
*[embedded images: img-015-082.png (699x54), img-015-083.png (699x54)]*

## Page 16 — Paxos: choosing a value
    Paxos: choosing a value
    Assume a proposal m with value v has been accepted
    We should guarantee that any proposal n, with n>m has value v
    We could prove it by induction on n assuming that every proposal with number
    in [m, n-1] has value v
    For m to be accepted there is a set C of acceptors (a majority) that accept it

## Page 17 — Paxos: choosing a value
    Paxos: choosing a value
    Therefore, the assumption that m has been accepted implies that:
    ◦ Every acceptor in C has accepted a proposal with number in [m,n-1] and
    ◦ every proposal in this range accepted by an acceptor has value v

## Page 18 — Paxos: choosing a value
    Paxos: choosing a value
    Given the intersection among majorities, we can conclude that a proposal
    numbered n has value by ensuring that the following invariant is maintained:
     P2c: For any v and n, if a proposal with value v and number n is issued, then
      there is a set S consisting of a majority of acceptors such that either (a) no
     acceptor in S has accepted any proposal numbered less than n, or (b) v is the
     value of the highest-numbered proposal among all proposals numbered less
                          than n accepted by the acceptors in S.
    By maintaining P2c we satisfy P2b.

## Page 19 — Paxos: how to ensure to choose a
    Paxos: how to ensure to choose a
    value
    P2c can be maintained by asking to a proposer that wants to propose a value
    numbered n to learn the highest-numbered value with number less than n that
      ◦ has been accepted
      ◦ or will by accepted
    by any acceptor in a majority.

## Page 20 — Paxos: learning about proposed
    Paxos: learning about proposed
    values
    Learning accepted values is easy
    Instead of trying to predict the future, ask acceptors to promise they will not
    accept proposals numbered less than n

## Page 21 — Paxos: learning about proposed
    Paxos: learning about proposed
    values
    The protocol has two main phases:
     ◦ Phase 1: prepare request    response
     ◦ Phase 2: accept request    response
*[embedded images: img-021-084.png (60x51), img-021-085.png (60x51), img-021-086.png (61x51), img-021-087.png (61x51)]*

## Page 22 — Paxos
    Paxos
    Phase 1
     ◦ 1) A proposer chooses a new proposal version number n , and sends a prepare
       request (PREPARE,n) to a majority of acceptors:
        ◦ (a) Can I make a proposal with number n ?
        ◦ (b) if yes, do you suggest some value for my proposal?

## Page 23 — Paxos: Phase 1
                 Paxos: Phase 1
                   p1
    PROPOSERS
                 (PREPARE, 1)
                   p2
                   p3
                   a1
     ACCEPTORS
                   a2
                   a3

## Page 24 — Paxos
    Paxos
    Phase 1
     ◦ 2) If an acceptor receives a prepare request (PREPARE, n) and it will answer sending:
        ◦ (a) responds with a promise not to accept any more proposals numbered less than n.
        ◦ (b) suggests the value v’ of the highest-number proposal that it has accepted if any, else ⊥
       o In particular, it will reply with the highest number less than n that is has accepted
          ◦ (ACK, n, n’, v’) if it exists
          ◦ or (ACK, n, ⊥ , ⊥) if not

## Page 25 — Paxos: Phase 1
                 Paxos: Phase 1
                   p1
    PROPOSERS
                 (PREPARE, 1)
                   p2
                                (ACK, 1, ⊥, ⊥)
                   p3
                                                 (ACK, 1, ⊥, ⊥)
                   a1
     ACCEPTORS
                   a2
                   a3

## Page 26 — Paxos
    Paxos
    Phase 1
     ◦ 2) If an acceptor receives a prepare request (PREPARE, n) with n lower than n’ from
       any prepare request it has already responded, sends out (NACK, n’)
        ◦ (a) responds with a denial to proceed with the agreement as the proposal is too old.

## Page 27 — Paxos: Phase 1
                  Paxos: Phase 1
                     p1
    PROPOSERS
                   (PREPARE, 1)
                     p2
                     p3
                 (PREPARE, 2)
                                                       (NACK, 2)
                                  (ACK, 2, ⊥, ⊥)
                     a1
     ACCEPTORS
                                                             (ACK, 1, ⊥, ⊥)
                     a2
                                      (ACK, 2, ⊥, ⊥)
                     a3

## Page 28 — Paxos
    Paxos
    Phase 2
     ◦ 3) If the proposer receives responses from a majority of the acceptors, then it can issue
       an accept request (ACCEPT, n , v) with number n and value v:
        ◦ (a) n is the number that appears in the prepare request.
        ◦ (b) v is the value of the highest-numbered proposal among the responses (or the proposer’s own proposal if
          none was received).

## Page 29 — Paxos: Phase 2
                  Paxos: Phase 2
                     p1
    PROPOSERS
                     p2
                     p3
                 (PREPARE, 2)                        (ACCEPT 2, v)
                                (ACK, 2, ⊥, ⊥)
                     a1
     ACCEPTORS
                     a2
                                    (ACK, 2, ⊥, ⊥)
                     a3

## Page 30 — Paxos
    Paxos
    Phase 2
     ◦ 4) If the acceptor receives an accept request (ACCEPT, n , v) , it accepts the proposal
       unless it has already responded to a prepare request having a number greater than n.

## Page 31 — Paxos
    Paxos
    Learning the decided value
     ◦ Whenever acceptor accepts a proposal, respond to all learners (ACCEPT, n, v).
     ◦ Learner receives (ACCEPT, n, v) from a majority of acceptors, decides v, and sends
       (DECIDE, v) to all other learners.
     ◦ Learners receive (DECIDE, v), decide v

## Page 32 — Paxos: Phase 2
                  Paxos: Phase 2
                     p1
    PROPOSERS
                     p2
                     p3
                 (PREPARE, 2)                        (ACCEPT 2, v)
                                (ACK, 2, ⊥, ⊥)              (ACCEPT 2, v)                       (DECIDE v)
                     a1
     ACCEPTORS
                                                                                (ACCEPT 2, v)    (DECIDE v)
                     a2
                                    (ACK, 2, ⊥, ⊥)
                     a3                                         (ACCEPT 2, v)                    (DECIDE v)

## Page 33 — Paxos
    Paxos
    Run example:
*[embedded images: img-033-088.png (698x336), img-033-089.png (698x336)]*

## Page 34 — Paxos: liveness
                Paxos: liveness
    PROPOSERS
                p1   (PREPARE, 1)                               (PREPARE, 3)
                        (PREPARE, 2)                                               (PREPARE, 4)
                p2
                               (ACK, 1, ⊥, ⊥)
                                                     (ACK, 2, ⊥, ⊥)            Competing proposers
                a1
                                                                                may prevent Paxos
    ACCEPTORS
                a2
                                    (ACK, 2, ⊥, ⊥)          (NACK, 2)            from terminating
                                                             (ACK, 3, ⊥, ⊥)     (NACK, 3)
                a3
*[embedded images: img-034-090.png (385x45), img-034-091.png (385x45), img-034-092.png (227x42), img-034-093.png (227x42), img-034-096.png (311x46), img-034-097.png (311x46)]*

## Page 35 — Paxos
    Paxos
    Solution: Proposers are “elected” using a leader election protocol
      ◦ Protocol becomes a 2-phase commit with a 3- phase commit when leader fails

## Page 36 — Paxos
    Paxos
    Is Paxos just a theoretical exercise ?
      ◦ Used but not widely. For example, Google uses Paxos in their lock server. Yahoo for
        ZooKeeper
      ◦ One issue is that Paxos gets complex if we need to reconfigure it to change the set of
        nodes running the protocol
      ◦ Another problem is that other more scalable alternatives are available

## Page 37 — References
    References
    [1] L. Lamport “Paxos Made Simple”, https://www.microsoft.com/en-
    us/research/wp-content/uploads/2016/12/paxos-simple-Copy.pdf
    And for very brave students… ☺
    [2] L. Lamport. The part-time parliament. ACM Transactions on Computer
    Systems, 16(2):133–169, May 1998.
