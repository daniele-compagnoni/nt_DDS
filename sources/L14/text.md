## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 14: TOTAL ORD ER BROADCAST

## Page 2 — System model
    System model
    Static set of processes Π = {p1 … pn}
    Message passing over perfect channels
     ◦ i.e., message exchanged between correct processes are reliably delivered
    Asynchronous
    Crash fault model for processes
    We characterize the system in terms of its possible runs R
                                               TOcast(m)         TOdeliver(m)
                                                             m
                                                                                    r
                                                                                        R
                                                 p1
                                                                 m
                                                 p2
                                                             m
                                                 pn                         crash

## Page 3 — TO specifications
    TO specifications
    Total order specifications are usually composed by four properties
           Validity: guarantees that messages sent by correct processes will eventually
           be delivered
              Integrity: guarantees that no spurious or duplicate messages are delivered
              Agreement: imposes constraints on the set of messages to be delivered
           Order: imposes constraints on the sequence of messages to be delivered

## Page 4 — TO specifications
    TO specifications
    Total Order Broadcast = TO(V,I,A,O)
    ◦ V = Validity
    ◦ I = Integrity
    ◦ A = Agreement
    ◦ O = Order
    Distinct specifications arise from distinct formulations of each
    property
    ◦ uniform vs non-uniform
    ◦ A uniform property imposes restrictions on the behavior of (at least) correct
      processes

## Page 5 — TO specifications
    TO specifications
    Total Order Broadcast = TO(V,I,A,O)
    ◦ V = Validity
    ◦ I = Integrity
    ◦ A = Agreement
                                                                       TO
    ◦ O = Order                                                     Broadcast
                   Integrity                       Validity                           Agreement                   Ordering
                                Non-                           Non-                            Non-                           Non-
         Uniform                         Uniform                            Uniform                     Uniform
                               uniform                        uniform                         uniform                        uniform
                           Correct                         Correct                           Correct                     Correct
           All                             All                                  All                       All
                          Processes                       Processes                         Processes                   Processes
*[embedded images: img-005-040.png (99x65), img-005-041.png (99x65), img-005-042.png (99x66), img-005-043.png (99x66), img-005-044.png (100x65), img-005-045.png (100x65), img-005-046.png (99x65), img-005-047.png (99x65), img-005-048.png (99x66), img-005-049.png (99x66), img-005-050.png (99x65), img-005-051.png (99x65), img-005-052.png (99x65), img-005-053.png (99x65), img-005-054.png (99x66), img-005-055.png (99x66), img-005-056.png (99x66), img-005-057.png (99x66), img-005-058.png (99x65), img-005-059.png (99x65), img-005-060.png (99x65), img-005-061.png (99x65), img-005-062.png (99x66), img-005-063.png (99x66), img-005-064.png (99x65), img-005-065.png (99x65), img-005-066.png (99x65), img-005-067.png (99x65), img-005-068.png (99x66), img-005-069.png (99x66), img-005-070.png (99x65), img-005-071.png (99x65), img-005-072.png (99x65), img-005-073.png (99x65), img-005-074.png (99x66), img-005-075.png (99x66), img-005-076.png (99x66), img-005-077.png (99x66), img-005-078.png (99x65), img-005-079.png (99x65), img-005-080.png (99x65), img-005-081.png (99x65), img-005-082.png (99x66), img-005-083.png (99x66), img-005-084.png (99x65), img-005-085.png (99x65), img-005-086.png (99x65), img-005-087.png (99x65), img-005-088.png (100x66), img-005-089.png (100x66), img-005-090.png (99x65), img-005-091.png (99x65), img-005-092.png (100x65), img-005-093.png (100x65), img-005-094.png (99x66), img-005-095.png (99x66), img-005-096.png (99x66), img-005-097.png (99x66), img-005-098.png (99x65), img-005-099.png (99x65), img-005-100.png (99x65), img-005-101.png (99x65), img-005-102.png (99x66), img-005-103.png (99x66), img-005-104.png (99x65), img-005-105.png (99x65), img-005-106.png (99x65), img-005-107.png (99x65), img-005-108.png (99x66), img-005-109.png (99x66), img-005-110.png (99x65), img-005-111.png (99x65), img-005-112.png (99x65), img-005-113.png (99x65), img-005-114.png (99x66), img-005-115.png (99x66), img-005-116.png (99x66), img-005-117.png (99x66), img-005-118.png (100x65), img-005-119.png (100x65), img-005-120.png (99x65), img-005-121.png (99x65), img-005-122.png (100x66), img-005-123.png (100x66)]*

## Page 6 — TO Specifications
    TO Specifications
    Crash failure + Perfect channels 
    ◦ NUV: if a correct process TOCAST a message m then some correct process will
      eventually deliver m
    ◦ UI: For any message m, every process p delivers m at most once and only if m
      was previously TOCAST by some (correct or not) process

## Page 7 — TO specifications
    TO specifications
    Total Order Broadcast = TO(V,I,A,O)
             NUV
    ◦ V = Validity
              UI
    ◦ I = Integrity
    ◦ A = Agreement                  TO(A,O)
    ◦ O = Order
    Distinct specifications arise from distinct formulations of each
    property
    ◦ uniform vs non-uniform
    ◦ A uniform property imposes restrictions on the behavior of (at least)
      correct processes

## Page 8 — The Agreement property
    The Agreement property
    UNIFORM AGREEMENT (UA)                NON-UNIFORM AGREEMENT (NUA)
    If a process (correct or not)         If a correct process TODelivers a
    TODelivers a message m, then all      message m, then all correct processes
    correct processes will eventually     will eventually TODeliver m
    TODeliver m
                  CONSTRAINS THE SET OF DELIVERED MESSAGES
             Correct processes always deliver the same set of messages M
                        Each faulty process p delivers a set Mp
                                        UA: Mp  M
                              NUA: Mp can be s.t. Mp - M ≠ 

## Page 9 — The Agreement property
    The Agreement property
    UNIFORM AGREEMENT (UA)                NON-UNIFORM AGREEMENT (NUA)
     If a process (correct or not)        If a correct process TODelivers a
     TODelivers a message m, then all     message m, then all correct processes
     correct processes will eventually    will eventually TODeliver m
     TODeliver m
               m4   m2        m3    m1          m4   m2    m3    m1
         p1                               p1
              m1    m2         m3    m4        m1    m2     m3    m4
    UA   p2
                              m4    m3
                                          p2                            NUA
               m1                               m1    m5   m4    m3
                         m2
         p3                               p3

## Page 10 — The Ordering Property
    The Ordering Property
    STRONG UNIFORM TOTAL ORDER                 WEAK UNIFORM TOTAL ORDER
    (SUTO)                                     (WUTO)
    If some process TODelivers some            If process p and process q both
    message m before message m’, then a        TODdeliver messages m and m′, then
    process TODelivers m’′ only after it has   p TODelivers m before m′ if and only if
    TODelivered m.                             q TODdelivers m before m′.
                                                 ◦ no restrictions on the set of
     ◦ same order
                                                   delivered messages
     ◦ same prefix of the set of delivered
       messages
     ◦ after an omission, disjoint sets of
       delivered messages

## Page 11 — The Order Property
    The Order Property
    STRONG UNIFORM TOTAL ORDER                WEAK UNIFORM TOTAL ORDER
    (SUTO)                                    (WUTO)
    If some process TODelivers some            If process p and process q both
    message m before message m′, then a        TODdeliver messages m and m′, then
    process TODelivers m′ only after it has    p TODelivers m before m′ if and only if
    TODelivered m.                             q TODdelivers m before m′.
                  m1        m3   m6                 m1   m2   m3   m6
                       m2
            p1                                p1
                 m1    m2   m3    m7               m1         m3    m7
    SUTO    p2                                p2                             WUTO
                 m1    m2   m4   m5                m1    m2   m4        m5
            p3                                p3

## Page 12 — The Order Property
    The Order Property
    SUTO and WUTO are uniform but they both have a non-uniform counterpart
    STRONG NON-UNIFORM TOTAL              WEAK NON-UNIFORM TOTAL ORDER
    ORDER (SNUTO)                         (WNUTO)
    If some correct process TODelivers    If correct processes p and q both
    some message m before message         TODeliver messages m and m′, then p
    m′, then a correct process            TODelivers m before m′ if and only if q
    TODelivers m′ only after it has       TODelivers m before m′.
    TODelivered m.

## Page 13 — The Order property (2)
    The Order property (2)
    SUTO  WUTO
    SNUTO  WNUTO
                  m1   m2   m3   m6
            p1
                 m1    m2   m3    m7
    SNUTO   p2
                 m2    m1   m4   m5
            p3
                                                     m1   m2   m3   m6
                                               p1
                                                    m1    m2   m3    m7
                                       WNUTO   p2
                                                    m2    m1   m4        m5
                                               p3

## Page 14 — TO specifications
    TO specifications
                                                              m1     m2      m3     m6
                                                    p1
                                                         m1           m2       m3    m6
                                                    p2
                                                         m1         m2
                                                    p3
                                                               TO(UA,SUTO)
               TO(NUA,SUTO)                                        ◦ The strongest TO spec.
                                    TO(UA,SUTO)
                                     (Strongest
                                     total order)
           m1   m2    m3      m6
     p1
          m1     m2   m3       m6
     p2
          m1    m2     m4     m5
     p3                             TO(NUA,SUTO)

## Page 15 — TO specifications (2)
            TO specifications (2)
                                                  m1            m2   m3    m4
                                       p1                                                 TO(UA,SUTO)
                                                 m1                   m3    m4             (Strongest
                                                                m2
                                                                                           total order)
    TO(UA,WUTO)                        p2
                                                  m1                 m3    m4
                                                                m2
                                       p3
                                                                                 TO(UA,WUTO)          TO(NUA,SUTO)
             m1        m2        m3         m4             m6
       p1
            m1         m2        m3         m4        m6                                       TO(NUA,WUTO)
       p2
             m1             m3        m4     m5        m6
                                                                     TO(NUA,WUTO)
                  m2
       p3

## Page 16 — TO specifications (3)
     TO specifications (3)
    TO(UA,WNUTO)                                                                          TO(UA,SUTO)
                                                                                           (Strongest
                    m1       m2                  m3         m4                             total order)
         p1
                   m1                             m3         m4
                              m2
         p2
                                                                           TO(UA,WUTO)                    TO(NUA,SUTO)
                    m1                           m4         m3
                              m2
         p3
    TO(NUA,WNUTO)
                                                                           TO(UA,WNUTO)                   TO(NUA,WUTO)
                        m1        m2        m3         m4             m6
              p1
                    m1            m2        m3         m4        m6
              p2
                        m1             m4        m3     m5        m6                  TO(NUA,WNUTO)
                             m2
              p3

## Page 17 — Total Order Implementation
    Total Order Implementation
                     TOBroadcast(m)              TODeliver(sm, m)
                                 Total Order
                                  Broadcast
                              rbDeliver(sm, m)
    rbBroadcast(m)
                                        propose(sn, list)           decide(sn, list)
               Reliable
                                                  Consensus
               Broadcast

## Page 18 — Total Order Algorithm
    Total Order Algorithm

## Page 19 — Example
         Example
          m1
    p1
    p2
    p3
    p4
          m2       An instance of
                   consensus is
                   triggered

## Page 20 — Example
         Example
          m1    m1
    p1
    p2          m2
    p3          m1
    p4         m1, m2
          m2
                        Each process
                        proposes its
                        unordered buffer

## Page 21 — Example
         Example
          m1
    p1
    p2
    p3
                   m1
    p4
          m2
                        Consensus return m1
                        and all processes
                        deliver m1

## Page 22 — Example
         Example
                                    m2, m3
          m1
    p1
                                    m2, m3
    p2                  m3
                                     m2
    p3                                       m4
                                     m2
    p4
          m2
                   An instance of             Each process
                   consensus is               proposes its
                   triggered                  unordered buffer

## Page 23 — Example
         Example
          m1
    p1
    p2             m3
    p3                              m4
    p4
          m2
                        Consensus return m2, m3
                        and all processes deliver
                        m2 and then m3

## Page 24 — Exercice
    Exercice
     Which TO specification         is
     satisfied by this algorithm?         Consensus Uniform   Non
                                                              Uniform
                                         Reliable
     It   depends      from  the         Broadcast
     assumptions about Reliable          Uniform
     Broadcast and Consensus
                                         Non
                                         Uniform

## Page 25 — Example 1 (UC and URB)
     Example 1 (UC and URB)
                           m1                     m2   m3                      m4
    p1
                           m1                     m2   m3
    p2
                            m1                    m2   m3                      m4
    p3
                            m1                    m2   m3                      m4
    p4
         Consensus 1   Delivery 1   Consensus 2   Delivery 2   Consensus 3   Delivery 3

## Page 26 — Example 2 (UC and URB)
     Example 2 (UC and URB)
                           m1                     m2   m3                      m4
    p1
                           m1                     m2
    p2
                            m1                    m2   m3                      m4
    p3
                            m1                    m2   m3                      m4
    p4
         Consensus 1   Delivery 1   Consensus 2   Delivery 2   Consensus 3   Delivery 3

## Page 27 — Uniform Consensus (UC) and
    Uniform Consensus (UC) and
    Uniform Reliable Broadcast (URB)
    Assuming both Consensus and Reliable Broadcast uniform we
    have
                                    TO (UA, SUTO)
    Proof.
     ◦ Due to URB all the processes (even the faults) deliver the same set of
       messages
     ◦ The unordered buffer contains the same set of messages for each process
      ◦ All the processes will deliver the same set of messages (UA)
     ◦ Due to UC, all processes (even the faults) decide for the same list of
       messages
     ◦ Messages are sorted by a deterministic rule
      ◦ All processes will deliver the messages in the same order

## Page 28 — Example (NUC and URB)
     Example (NUC and URB)
                         m1                       m3                         m2 m4
    p1
                         m1            m2   m3
    p2
                         m1                       m3                         m2   m4
    p3
                         m1                       m3                         m2   m4
    p4
         Consensus 1   Delivery 1   Consensus 2   Delivery 2   Consensus 3   Delivery 3

## Page 29 — Non Uniform Consensus (NUC) and
    Non Uniform Consensus (NUC) and
    Uniform Reliable Broadcast (URB)
    Assuming both Consensus and Reliable Broadcast uniform we have
                                     TO (UA, WNUTO)
    Proof.
     ◦ Due to URB all the processes (even the faults) deliver the same set of
       messages
     ◦ The unordered buffer contains the same set of messages for each process
      ◦ All the processes will deliver the same set of messages (UA)
     ◦ Due to NUC, all correct processes decide for the same list of messages
     ◦ Faulty processes can decide differently
      ◦ All correct processes will deliver the messages in the same order
      ◦ Faulty processes will deliver, just before a crash, a different sequence of messages

## Page 30 — Example (NUC and NURB)
          Example (NUC and NURB)
                 m1                            m4                    m3                   m5
     p1
                 m1           m2 m3 m4
     p2
                   m1                          m4                     m3                   m5
     p3
                   m1                          m4                     m3                   m5
     p4
    Consensus 1 Delivery 1   Consensus 2   Delivery 2 Consensus 3 Delivery 3 Consensus 4 Delivery 4

## Page 31 — Non Uniform Consensus (NUC) and
    Non Uniform Consensus (NUC) and
    Non Uniform Reliable Broadcast (NURB)
    Assuming both Consensus and Reliable Broadcast uniform we have
                                    TO (NUA, WNUTO)
    Proof.
     ◦ Due to NURB correct processes deliver the same set of messages
     ◦ Faulty processes can deliver other messages
      ◦ Only correct processes will deliver the same set of messages (NUA)
     ◦ Due to NUC, all correct processes decide for the same list of messages
     ◦ Faulty processes can decide differently
      ◦ All correct processes will deliver the messages in the same order
      ◦ Faulty processes will deliver, just before a crash, a different sequence of messages

## Page 32 — Consensus
                Consensus
                             Uniform         Non Uniform
    Reliable
    Broadcast
           Uniform          UA SUTO          UA WNUTO
            Non                              NUA WNUTO
           Uniform
    Exercice
    Which specification is satisfied assuming UC and NURB?

## Page 33 — Exercice
       Exercice
    Consider the run depicted in the figure:
     1.Which type of total ordering is satisfied by the run? Specify both the agreement and the ordering properties.
     2.Modify the run in order to satisfy TO(UA, WUTO) but not TO (UA SUTO)
     3.Modify the run in order to satisfy TO(NUA, WNUTO) but not TO(NUA, WUTO)
*[embedded images: img-033-124.png (377x211)]*

## Page 34 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 6 – Section 6.1
    Stefano Cimmino, Carlo Marchetti, Roberto Baldoni ”A Guided Tour on Total
    Order Specifications” WORDS Fall 2003: 187-194
