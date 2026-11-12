## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURES 15: S OF TWARE RE PLICATION

## Page 2 — Motivation
    Motivation
    ➢Fault Tolerance
      ➢ Guarantee the availability of a service (also called object) despite failures
    ➢Assuming p the failure probability of an object O. O’s availability is 1-p.
    ➢Replicating an object O on n nodes and assuming p the failure probability of
    each replica, O’s availability is 1- pn (considering independent failures probability)
                                                                                             2

## Page 3 — System Model
    System Model
    The system is composed of a set of processes (clients)
     ◦ Processes are connected through Perfect point-to-point links
     ◦ Processes may fail by crash
    Processes interacts wit a set of objects X located at different sites managed
    managed by processes
     ◦ Each object has a state accessed trough a set of operations
     ◦ An operation by a process p i on an object x ∈ X is a pair invocation/response
       ◦ The operation invocation is noted [x op(arg) pi] where arg are the arguments of the operation op
       ◦ The operation response is noted [x ok(res) pi] where res is the result returned
       ◦ The pair invocation/response is noted [x op(arg)/ok(res) pi]
     ◦ After issuing an invocation a process is blocked until it receives the matching response

## Page 4 — Replication: requirements
    Replication: requirements
    In order to tolerate process crash failures a logical object must have several
    physical replicas located at different sites of the distributed system
     ◦ replicas of an object x are noted x1, x2, … xl
     ◦ Invocation of replica xj located on site s is handled by a process pj also located on s
     ◦ We assume that pj crashes exactly when xj crashes
    Replication is transparent to the client processes

## Page 5 — Consistency criteria
    Consistency criteria
    A consistency criterion defines the result returned by an operation
     ◦ It can be seen as a contract between the programmer and the system implementing
       replication
    Three main consistency criteria are defined in literature
     ◦ Linearizability
                                          Strong Consistency
     ◦ Sequential consistency
     ◦ Causal consistency                 Weak Consistency
    The three consistency criteria differ however in the definition of the most recent state

## Page 6 — Linearizability
    Linearizability
    Let us consider the precedence relation ( denoted ≺) and the concurrency
    relation (denoted ||) defined between two operations.
    An execution E is linearizable if there exists a sequence S including all operations
    of E such that the following two conditions hold:
     1. for any two operations O1 and O2 such that O1 ≺ O2, O1 appears before O2 in the
        sequence S
     2. the sequence S is legal i.e., for every object x the subsequence of S of which
        operations are on x belongs to the sequential specification of x.

## Page 7 — Example: simple variable
    Example: simple variable
    1.    LINEARIZZABILE
            x write(a) p1         ok()                                   x read() p1   ok(b)
    p1
    p2                                   x write(b) p2   ok()
    2.    NON LINEARIZZABILE
         x write(a) p1         ok()                               x read() p1          ok(a)
    p1
    p2                                x write(b) p2        ok()
                                                                                               7

## Page 8 — Example: FIFO Queue
    Example: FIFO Queue
    x enq(a) pi          x ok() pi                  x deq() pi           x ok(b) pi
                  O1                                                O3
                  x enq(b) pj        x ok() pj                   x deq() pj           x ok(a) pj
                                O2                                            O4
                                             Linearizable
                                        S= {O2, O1, O3, O4}

## Page 9 — Example: FIFO Queue
    Example: FIFO Queue
    x enq(a) pi          x ok() pi                x deq() pi           x ok(b) pi                Not Legal wrt
                                                                                                 the sequential
                  O1                                              O3                             specification of
                                                                                                 a FIFO queue
                  x enq(b) pj        x ok() pj                 x deq() pj           x ok(b) pj
                                O2                                          O4
                                          NON-Linearizable

## Page 10 — A Sufficient Condition for
    A Sufficient Condition for
    Linearizability
      Replicas must agree on the set of invocations they handle and on
        the order according to which they handle these invocations
    Atomicity: Given an invocation [x op(arg) pi], if one replica of the object x handles
    this invocation, then every correct replica of x also handles the invocation [x
    op(arg) pi].
    Ordering: Given two invocations [x op(arg) pi] and [x op(arg) pj] if two replicas
    handle both the invocations, they handle them in the same order

## Page 11 — Replication Techniques
    Replication Techniques
    Two main techniques implementing linearizability:
    ◦ Primary Backup
    ◦ Active Replication
                                                        11

## Page 12 — Passive Replication
    Passive Replication
    PRIMARY-BACKUP

## Page 13 — Primary Backup
    Primary Backup
    ◦ Primary:
     ◦ Receives invocations from clients and sends back the answers.
     ◦ Given an object x, prim(x) returns the primary of x.
    ◦ Backup:
     ◦ Interacts with prim(x)
     ◦ is used to guarantee fault tolerance by replacing a primary when crashes
                                                                                  13
*[embedded images: img-013-000.png (67x88), img-013-001.png (67x88), img-013-002.png (172x87), img-013-003.png (172x87), img-013-004.png (49x62), img-013-005.png (49x62), img-013-006.png (96x62), img-013-007.png (96x62), img-013-008.png (50x62), img-013-009.png (50x62), img-013-010.png (52x62), img-013-011.png (52x62), img-013-012.png (56x62), img-013-013.png (56x62), img-013-014.png (67x88), img-013-015.png (67x88), img-013-016.png (181x87), img-013-017.png (181x87), img-013-018.png (96x62), img-013-019.png (96x62), img-013-020.png (50x62), img-013-021.png (50x62), img-013-022.png (52x62), img-013-023.png (52x62)]*

## Page 14 — Primary Backup Scenario
    Primary Backup Scenario
                              14
*[embedded images: img-014-024.png (1077x429)]*

## Page 15 — Primary Backup:
    Primary Backup:
    the case of no crash
    1. When update messages are received by backups, they update
       their state and send back the ack to prim(x).
    2. prim(x) waits for an ack message from each correct backup
       and then sends back the answer, res, to the client.
    How to guarantee Linearizability: the order in which prim(x)
    receive clients’ invocations define the order of the operation on
    the object.
                                                                        15

## Page 16 — Primary Backup:
    Primary Backup:
    Presence of Crash
    Three scenarios :
    o Scenario 1: Primary fails after the client receives the answer.
    o Scenario 2: Primary fails before sending update messages
    o Scenario 3: Primary fails after sending update messages and
    before receiving all the ack messages.
    In all cases there is the need of electing a new leader.
                                                                        16
*[embedded images: img-016-025.png (57x78), img-016-026.png (57x78)]*

## Page 17 — Scenario 1
           Scenario 1
           Primary fails after sending the answer
    Two cases
     1. Client does not receive the response due to perfect point-to-point link. If the response is lost, client retransmits
        the request after a timeout
     2. Client receives the answer, everybody is happy (but the primary ☺)
    The new primary will recognize the request re-issued by the client as already processed and
    sends back the result without updating the replicas
                                                                                                                  17
*[embedded images: img-017-027.png (1077x429)]*

## Page 18 — Scenario 2
    Scenario 2
    Primary fails before sending update messages
    Client does not get an answer and resends the requests after a
    timeout
    The new primary will handle the request as new
                                                                     18
*[embedded images: img-018-028.png (1077x429)]*

## Page 19 — Scenario 3
       Scenario 3
       Primary fails after sending update messages and
       before receiving all the ack messages
    How to Guarantee atomicity? update it is received either by all or by no one.
    When a primary fails there is the need to elect another primary
    among the correct replicas
                                                                                    19
*[embedded images: img-019-029.png (1077x429)]*

## Page 20 — Active Replication
    Active Replication

## Page 21 — Active Replication
     Active Replication
    There is no coordinator all replicas have the same role
    Each replica is deterministic. If any replica starts from the same state and receives the
    same input, they will produce the same output
    As a matter of fact clients will receive the same response one from each replica
                                                                                                21

## Page 22 — Active Replication
    Active Replication
                         22
*[embedded images: img-022-030.png (976x374)]*

## Page 23 — Active Replication
    Active Replication
    How to Guarantee Linearizability
    To ensure linearlizability we need to preserve:
     ◦ Atomicity: if a replica executes an invocation, all correct replicas execute the same
      invocation.
     ◦ Ordering: (at least) no two correct replicas have to execute two invocations in
      different order.
    We need: TOTAL ORDER Broadcast
     ◦ INCLUDING THE CLIENTS!
                                                                                           23
*[embedded images: img-023-031.png (46x60), img-023-032.png (46x60), img-023-033.png (134x60), img-023-034.png (134x60), img-023-035.png (46x60), img-023-036.png (46x60), img-023-037.png (127x60), img-023-038.png (127x60)]*

## Page 24 — Active Replication
    Active Replication
    Crash
    Active Replication does not need recovery action upon the failure
    of a replica
                                                                        24

## Page 25 — References
    References
    Rachid Guerraoui and André Schiper: “Fault-Tolerance by Replication in
    Distributed Systems”. In Proceedings of the 1996 Ada-Europe International
    Conference on Reliable Software Technologies (Ada-Europe '96).
