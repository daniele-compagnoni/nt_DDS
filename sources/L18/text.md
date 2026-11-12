## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 18: CAP THEOREM

## Page 2 — Agenda
    Agenda
    1.   From centralized to distributed storage
    2.   Replication and the CAP theorem
    3.   Consistency criteria for distributed shared objects
    4.   Partition management

## Page 3 — A little bit of History
    A little bit of History
                                                     Wireless and Mobile        Cloud Computing
                                                      ad-hoc networks               Platforms
                               Web-services based               Peer-to-peer Systems
                               Information Systems
      First Internet-based
      systems for military                Client-server
             purpose                      architectures
          Mainframe- based
         Information Systems
                                                                                              3
*[embedded images: img-003-000.png (237x101), img-003-001.png (237x101), img-003-002.png (216x82), img-003-003.png (216x82), img-003-004.png (238x102), img-003-005.png (238x102), img-003-006.png (212x108), img-003-007.png (212x108), img-003-008.png (237x101), img-003-009.png (237x101), img-003-010.png (154x82), img-003-011.png (154x82), img-003-012.png (237x101), img-003-013.png (237x101), img-003-014.png (216x82), img-003-015.png (216x82), img-003-016.png (238x102), img-003-017.png (238x102), img-003-018.png (223x55), img-003-019.png (223x55), img-003-020.png (238x102), img-003-021.png (238x102), img-003-022.png (220x81), img-003-023.png (220x81), img-003-024.png (238x102), img-003-025.png (238x102), img-003-026.png (192x81), img-003-027.png (192x81)]*

## Page 4 — Relational Databases History
    Relational Databases History
    Relational Databases – mainstay of business
    Web-based applications caused spikes
    ◦ Especially true for public-facing e-Commerce sites
    Developers begin to front RDBMS with memcache or integrate
    other caching mechanisms within the application

## Page 5 — Scaling Up
    Scaling Up
    Issues with scaling up when the dataset is just too big
    RDBMS were not designed to be distributed
    Began to look at multi-node database solutions
    Known as ‘scaling out’ or ‘horizontal scaling’
    Different approaches include:
     ◦ Master-slave
     ◦ Sharding

## Page 6 — Scaling RDBMS – Master/Slave
    Scaling RDBMS – Master/Slave
    Master-Slave
    ◦ All writes are written to the master. All reads performed against the
      replicated slave databases
    ◦ Critical reads may be incorrect as writes may not have been propagated
      down
    ◦ Large data sets can pose problems as master needs to duplicate data to
      slaves

## Page 7 — Scaling RDBMS - Sharding
    Scaling RDBMS - Sharding
    Partition or sharding
    ◦ Scales well for both reads and writes
    ◦ Not transparent, application needs to be partition-aware
    ◦ Can no longer have relationships/joins across partitions
    ◦ Loss of referential integrity across shards

## Page 8 — Other ways to scale RDBMS
    Other ways to scale RDBMS
    ◦ Multi-Master replication
    ◦ INSERT only, not UPDATES/DELETES
    ◦ No JOINs, thereby reducing query time
     ◦ This involves de-normalizing data
    ◦ In-memory databases

## Page 9 — Today…
    Today…
*[embedded images: img-009-028.png (350x300), img-009-029.png (460x287), img-009-030.png (140x140), img-009-031.png (215x197), img-009-032.png (529x254), img-009-033.png (385x145), img-009-034.png (448x280), img-009-035.png (655x172), img-009-036.png (664x188)]*

## Page 10 — Replication
    Replication
    PRELIMINARY NOTIONS
                          10

## Page 11 — Replication as a way to scale up
    Replication as a way to scale up
     N clients c1, c2,...,cn access a set X of objects (tables, tuples, etc.)
     Each object x  X has its own internal state
     Clients access the object x trough the invocation of operations
     The set of operations that allow clients to interact with the
     object define its semantics
                                                                            11
*[embedded images: img-011-037.png (62x75), img-011-038.png (62x75), img-011-039.png (62x75), img-011-040.png (62x75)]*

## Page 12 — Replication Model
    Replication Model
    Each object x is developed by a set {x1, x2… xm } of physical copies
    called “replicas”
    Each replica is located in a different physical location
                                                                           12
*[embedded images: img-012-041.png (61x75), img-012-042.png (61x75), img-012-043.png (145x75), img-012-044.png (145x75)]*

## Page 13 — Requirements
    Requirements
    Transparency:
     ◦ Clients must have the illusion to interact with a single object
     ◦ Object interfaces do not change
    Consistency:
     ◦ Operations must produce results as if they are executed on a
       single object
                                    13

## Page 14 — Consistency: Linearizability
    Consistency: Linearizability
    Sequential System:                             Concurrent System:
     ◦ At each time unit only one process           ◦ Multiple clients concur to access the object
       interacts with the object                    ◦ Management of concurrent updates
     ◦ Operations are specified by pre
       conditions and post conditions
                                         LINEARIZABILITY
        Specify how a concurrent object must behave according with its sequential
                                      specification
                                                                                                 14

## Page 15 — Linearizability: Idea
    Linearizability: Idea
    Clients should have the illusion of interacting with a unique physical
    object even in case of concurrency
    Each operation must produce the same effect it would produce if
    executed in isolation
    The order between sequential operations must be preserved
                                                                             15

## Page 16 — Basic Replication Techniques
    Basic Replication Techniques
    Two basic approaches to replication:
    ◦ Primary Backup (passive replication)
    ◦ Active Replication
                                             16
*[embedded images: img-016-045.png (59x76), img-016-046.png (59x76), img-016-047.png (53x75), img-016-048.png (53x75), img-016-049.png (515x75), img-016-050.png (515x75), img-016-051.png (59x76), img-016-052.png (59x76), img-016-053.png (53x75), img-016-054.png (53x75), img-016-055.png (278x75), img-016-056.png (278x75)]*

## Page 17 — Passive Replication
       Passive Replication
                        x op (arg) pi                                   x ok (res) pi
    Client pi
                                 invocazione                                risposta
                  Primary                  update
                                                    update
                                                                  Ack Ack
                  Backup 1
    Replicas xi
                                                         update
                  Backup 2
                                                    17

## Page 18 — Active Replication
       Active Replication
                  x op (arg) pi                         x ok (res) pi
    Client pi
                            invocazione                    risposta
                                      update
                                          update
    Replicas xi
                                          update
                                                   18

## Page 19 — Context
    Context
    Networked Shared-data Systems
             A                          A
                                    A
                                            19
*[embedded images: img-019-057.png (276x209), img-019-058.png (276x209), img-019-059.png (41x41), img-019-060.png (41x41), img-019-061.png (41x42), img-019-062.png (41x42), img-019-063.png (41x42), img-019-064.png (41x42), img-019-065.png (41x41), img-019-066.png (41x41), img-019-067.png (42x41), img-019-068.png (42x41), img-019-069.png (276x209), img-019-070.png (276x209), img-019-071.png (41x41), img-019-072.png (41x41), img-019-073.png (41x41), img-019-074.png (41x41), img-019-075.png (41x41), img-019-076.png (41x41), img-019-077.png (41x41), img-019-078.png (41x41), img-019-079.png (41x42), img-019-080.png (41x42), img-019-081.png (276x208), img-019-082.png (276x208), img-019-083.png (41x42), img-019-084.png (41x42), img-019-085.png (42x41), img-019-086.png (42x41), img-019-087.png (42x41), img-019-088.png (42x41), img-019-089.png (42x41), img-019-090.png (42x41), img-019-091.png (42x41), img-019-092.png (42x41)]*

## Page 20 — Fundamental Properties
    Fundamental Properties
    Consistency
     ◦ (informally) “every request receives the right response”
     ◦ E.g. If I get my shopping list on Amazon I expect it contains all the previously
       selected items
    Availability
     ◦ (informally) “each request eventually receives a response”
     ◦ E.g. eventually I access my shopping list
    tolerance to network Partitions
     ◦ (informally) “servers can be partitioned in to multiple groups that cannot
       communicate with one other”
                                                                                          20

## Page 21 — CAP Theorem
    CAP Theorem
     ◦ 2000: Eric Brewer, PODC conference keynote
     ◦ 2002: Seth Gilbert and Nancy Lynch, ACM SIGACT News 33(2)
          “Of three properties of shared-data systems
                 (Consistency, Availability and
         tolerance to network Partitions) only two can
           be achieved at any given moment in time.”
    21

## Page 22 — Proof Intuition
    Proof Intuition
    C
        Write (v1, A)
                        A                 A
                                                           Read (A)
                                  A
                                                              C
                            Networked Shared-data system
                                                                  22
*[embedded images: img-022-093.png (712x432), img-022-094.png (712x432), img-022-095.png (195x151), img-022-096.png (195x151), img-022-113.png (49x59), img-022-114.png (49x59), img-022-119.png (54x48), img-022-120.png (54x48), img-022-127.png (195x151), img-022-128.png (195x151), img-022-145.png (49x59), img-022-146.png (49x59), img-022-151.png (54x48), img-022-152.png (54x48), img-022-159.png (195x151), img-022-160.png (195x151), img-022-177.png (49x59), img-022-178.png (49x59), img-022-183.png (54x48), img-022-184.png (54x48), img-022-191.png (248x56), img-022-192.png (248x56), img-022-193.png (245x104), img-022-194.png (245x104), img-022-195.png (340x81), img-022-196.png (340x81), img-022-197.png (144x85), img-022-198.png (144x85), img-022-199.png (215x74), img-022-200.png (215x74), img-022-201.png (63x119), img-022-202.png (63x119), img-022-203.png (114x99), img-022-204.png (114x99), img-022-205.png (109x181), img-022-206.png (109x181), img-022-207.png (62x68), img-022-208.png (62x68), img-022-209.png (214x179), img-022-210.png (214x179), img-022-211.png (62x67), img-022-212.png (62x67), img-022-213.png (195x232), img-022-214.png (195x232)]*

## Page 23 — consistency
                                               consistency
                                                      C
    Fox&Brewer “CAP Theorem”:                                            Claim: every distributed
    C-A-P: choose two.                                                   system is on one side of the
                                                                         triangle.
       CA: available, and consistent,                                    CP: always consistent, even in a partition,
       unless there is a partition.                                      but a reachable replica may deny service
                                                                         without agreement of the others (e.g.,
                                                                         quorum).
                      A                 AP: a reachable replica provides            P
                                        service even in a partition but may be
           Availability                 inconsistent.
                                                                                   Partition-resilience

## Page 24 — The CAP Theorem
    The CAP Theorem
                                    Theorem: You can have at
                                    most two of these invariants
                                    for any shared-data system
    Consistency      Availability
         Tolerance to network       Corollary: consistency boundary
                                    must choose A or P
             Partitions

## Page 25 — Forfeit Partitions
    Forfeit Partitions
                                                    Examples
                                     Single-site databases
                                     Cluster databases
                                     LDAP
     Consistency      Availability   Fiefdoms
                                                     Traits
          Tolerance to network       2-phase commit
              Partitions             cache validation protocols
                                     The “inside”

## Page 26 — Observations
    Observations
    CAP states that in case of failures you can have at most two of these
    three properties for any shared-data system
    To scale out, you have to distribute resources.
    ◦ P in not really an option but rather a need
    ◦ The real selection is among consistency or availability
    ◦ In almost all cases, you would choose availability over consistency

## Page 27 — Forfeit Availability
    Forfeit Availability
                                                 Examples
                                     Distributed databases
                                     Distributed locking
                                     Majority protocols
     Consistency      Availability
                                                   Traits
          Tolerance to network
                                     Pessimistic locking
              Partitions             Make minority partitions
                                     unavailable

## Page 28 — Forfeit Consistency
    Forfeit Consistency
                                                   Examples
                                     Coda
                                     Web caching
                                     DNS
     Consistency      Availability   Emissaries
                                                     Traits
          Tolerance to network       expirations/leases
               Partitions            conflict resolution
                                     Optimistic
                                     The “outside”

## Page 29 — Consistency Boundary Summary
    Consistency Boundary Summary
    We can have consistency & availability within a cluster.
     ◦ No partitions within boundary!
    OS/Networking better at A than C
    Databases better at C than A
    Wide-area databases can’t have both
    Disconnected clients can’t have both

## Page 30
*[embedded images: img-030-215.png (984x737)]*

## Page 31 — CAP, ACID and BASE
    CAP, ACID and BASE
    BASE stands for Basically Available Soft State Eventually Consistent
    system.
    Basically Available: the system available most of the time and there could
    exists a subsystems temporarily unavailable
    Soft State: data are “volatile” in the sense that their persistence is in the
    hand of the user that must take care of refresh them
    Eventually Consistent: the system eventually converge to a consistent
    state
                                                                                    31

## Page 32 — CAP, ACID and BASE
    CAP, ACID and BASE
    Relation among ACID and CAP is more complex
    Atomicity: every operation is executed in “all-or-nothing” fashion
    Consistency: every transaction preserves the consistency constraints on data
    Integrity: transaction does not interfere. Every transaction is executed as it is the
    only one in the system
    Durability: after a commit, the updates made are permanent regardless possible
    failures
                                                                                        32

## Page 33 — CAP, ACID and BASE
    CAP, ACID and BASE
    CAP                               ACID
    C here looks to single-copy       C here looks to constraints on
    consistency                       data and data model
    A here look to the service/data   A looks to atomicity of operation
    availability                      and it is always ensured
                                      I is deeply related to CAP. I can
                                      be ensured in at most one
                                      partition
                                      D is independent from CAP
                                                                          33

## Page 34 — Warning!
    Warning!
    What CAP says:
    ◦ When you have a partition in the network you cannot have both C and A
    What CAP does not say:
              During
    ◦ There could        Normal
                  not exists          Periods
                             a time periods        (i.e.
                                            in which     period
                                                     you can        with
                                                             have both      no P
                                                                       C, A and
               partitions) both C and A can be achieved
                                                                                   34
*[embedded images: img-034-216.png (260x137), img-034-217.png (260x137), img-034-218.png (805x245), img-034-219.png (805x245), img-034-220.png (705x134), img-034-221.png (705x134)]*

## Page 35 — 2 out of 3 is misleading
    2 out of 3 is misleading
    Partitions are rare events
     ◦ there are little reasons to forfeit by design C or A
    Systems evolve along time
     ◦ Depending on the specific partition, service or data, the decision about the property to
       be sacrificed can change
    C, A and P are measured according to continuum
     ◦ Several level of Consistency (e.g. ACID vs BASE)
     ◦ Several level of Availability
     ◦ Several degree of partition severity

## Page 36 — 2 of 3 is misleading
    2 of 3 is misleading
    In principle every system should be designed to ensure both C and A in normal
    situation
    When a partition occurs the decision among C and A can be taken
    When the partition is resolved the system takes corrective action coming back to
    work in normal situation
                                                                                    36

## Page 37 — Consistency/Latency Trade Off
    Consistency/Latency Trade Off
    CAP does not force designers to give up A or C but why there exists a lot of
    systems trading C?
    CAP does not explicitly talk about latency…
    … however latency is crucial to get the essence of CAP
                                                                                   37
*[embedded images: img-037-222.png (303x106), img-037-223.png (303x106)]*

## Page 38 — Consistency/Latency Trade Off
     Consistency/Latency Trade Off
       High
                   • High Availability is a strong requirement of modern shared-data systems
    Availability
                   • To achieve High Availability, data and services must be replicated
    Replication
                   • Replication impose consistency maintenance
    Consistency
                   • Every form of consistency requires communication and a stronger consistency requires
     Latency         higher latency
                                                                                                            38
*[embedded images: img-038-224.png (93x129), img-038-225.png (93x129), img-038-226.png (100x62), img-038-227.png (100x62), img-038-228.png (93x129), img-038-229.png (93x129), img-038-230.png (102x44), img-038-231.png (102x44), img-038-232.png (93x129), img-038-233.png (93x129), img-038-234.png (106x44), img-038-235.png (106x44), img-038-236.png (93x129), img-038-237.png (93x129), img-038-238.png (92x50), img-038-239.png (92x50)]*

## Page 39 — PACELC
    PACELC
    Abadi proposes to revise CAP as follows:
    “PACELC (pronounced pass-elk): if there is a partition (P), how does
    the system trade off availability and consistency (A and C); else (E),
     when the system is running normally in the absence of partitions,
      how does the system trade off latency (L) and consistency (C)?”
                                                                         39

## Page 40 — Partition
    Partition
    Management
                 55

## Page 41 — Partitions Management
    Partitions Management
        Partition   Activating Partition   Partition Recovery
        Detection   Mode
                                                                56

## Page 42 — Partition Detection
    Partition Detection
    CAP does not explicitly talk about latency
    However…
     ◦ To keep the system live, time-outs must be set
     ◦ When a time-out expires the system must take a decision
                          NO,           Is a partition              YES,
                       continue to       happening?              go on with
                          wait                                   execution
        Possible Availability Loss                               Possible Consistency Loss
                                                                                             57
*[embedded images: img-042-240.png (291x140), img-042-241.png (291x140), img-042-242.png (151x81), img-042-243.png (151x81)]*

## Page 43 — Partition Detection
    Partition Detection
    Partition Detection is not global
     ◦ An interacting part may detect the partition, the other not.
     ◦ Different processes may be in different states (partition mode vs normal mode)
    When entering Partition Mode, the system may
     ◦ Decide to block risky operations to avoid consistency violations
     ◦ Go on limiting a subset of operations
                                                                                        58

## Page 44 — Which Operations Should
    Which Operations Should
    Proceed?
    Live operation selection is a hard task
    ◦ Knowledge of the severity of invariant violation
    ◦ Examples
      ◦ every key in a DB must be unique
        ◦ Managing violation of unique keys is simple
        ◦ Merging element with the same key or keys update
      ◦ every passenger of an airplane must have assigned a seat
        ◦ Managing seat reservations violation is harder
        ◦ Compensation done with human intervention
    ◦ Log every operation for a possible future re-processing
                                                                   59

## Page 45 — Partition Recovery
    Partition Recovery
    When a partition is repaired, partitions’ logs may be used to recover consistency
    Strategy 1: roll-back and execute again operations in the proper order (using
    version vectors)
    Strategy 2: disable a subset of operations (Commutative Replicated Data Type -
    CRDT)
                                                                                     60

## Page 46 — Basic Techniques: Version Vector
    Basic Techniques: Version Vector
    In the version vector we have an entry for any node updating the state
    Each node has an identifier
    Each operation is stored in the log with attached a pair <nodeId, timeStamp>
    Given two version vector A and B, A is newer than B if
     ◦ For any node in both A and B, ta(B) ≤ ts(A) and
     ◦ There exists at least one entry where ta(B) < ts(A)
                                                                                   61

## Page 47 — Version Vectors: example
    Version Vectors: example
       1       1
       0       1     ts(A) < ts(B) then A → B
       0       0
     ts(B)   Ts(A)
       1       0
                     ts (A)  ts (B) then A || B
       0       0
                     POTENTIALLY INCONSISTENT!
       0       1
     ts(B)   Ts(A)
                                                   62

## Page 48 — Basic Techniques: Version Vector
    Basic Techniques: Version Vector
    Using version vectors, it is always possible to determine if two operations are
    causally related or they are concurrent (and then dangerous)
    Using vector versions stored on both the partitions it is possible to re-order
    operations and raising conflicts that may be resolved by hand
    Recent works proved that this consistency is the best that can be obtained in
    systems focussed on latency
                                                                                      63

## Page 49 — Basic Techniques: CRDT
    Basic Techniques: CRDT
    Commutative Replicated Data Type (CRDT) are data structures that
    provably converges after a partition (e.g. set).
    Characteristics:
    ◦ All the operations during a partition are commutative (e.g. add(a) and add(b)
      are commutative) or
    ◦ Values are represented on a lattice and all operations during a partitions are
      monotonically increasing wrt the lattice (giving an order among them)
      ◦ Approach taken by Amazon with the shopping cart.
    ◦ Allows designers to choose A still ensuring the convergence after a partition
      recovery
                                                                                       64

## Page 50 — Basic Techniques:
    Basic Techniques:
    Mistake Compensation
    Selecting A and forfaiting C, mistakes may be taken
     ◦ Invariants violation
    To fix mistakes the system can
     ◦ Apply deterministic rule (e.g. “last write win”)
     ◦ Operations merge
     ◦ Human escalation
    General Idea:
     ◦ Define specific operation managing the error
       ◦ E.g. re-found credit card
                                                          65

## Page 51 — References
    References
    1. Brewer “CAP twelve years later: How the "rules" have changed”
       http://ieeexplore.ieee.org/document/6133253/ (see NOTE
       above)
    2. Abadi “Consistency Tradeoffs in Modern Distributed Database
       System Design: CAP is Only Part of the Story”
       http://ieeexplore.ieee.org/document/6127847/ (see NOTE
       above)
    3. Michel Raynal and André Schiper: “A suite of formal definitions
       for consistency criteria in distributed shared memories” available
       at: https://core.ac.uk/download/pdf/159146946.pdf
