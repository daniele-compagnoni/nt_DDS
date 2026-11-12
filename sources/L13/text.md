## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 13: ORDERED COMMUNICATIONS

## Page 2 — Ordered Communication
    Ordered Communication
    Define guarantees about the order of deliveries inside group of
    processes
               FIFO Order
                 Causal Order
               Total order (atomic communication)

## Page 3 — Advantages of ordered communication
    Advantages of ordered communication
    Orthogonal wrt reliable communication.
      ◦ Reliable broadcast does not have any property on ordering deliveries of messages
    This can cause anomalies in many applicative contexts
                                “reserve         “cancel
                                 a seat”     my reservation”                t
                    client
                                                                                  The server cancelled a
                                                                                reservation that has never
                                                                                       been done!
                   server
                                    “Prices
                                    15% off”
    “Reliable ordered communication” are obtained adding one or more ordering properties to
    reliable communication

## Page 4 — FIFO Broadcast - Specification
    FIFO Broadcast - Specification
    FIFO Broadcast can be uniform/non uniform
                                                Broadcast (msg)   Deliver(msg)
                                                       FIFO Broadcast
                                                  Same as Reliable Broadcast
                                                  (URB for Uniform FIFO
                                                  Broadcast
                                                    FIFO Order

## Page 5 — Example
    Example
                    m1   m2 m3
     m1        m2
                    m1 m3 m2
                                   FIFO Uniform Reliable
                    m3   m1 m2
          m3
                    m1   m2
     m1        m2
                    m1        m2
                                   FIFO (Regular) Reliable
                    m3   m1 m2
          m3

## Page 6 — Example
    Example
                    m1   m2 m3
     m1        m2
                    m1 m3
                                   FIFO (Regular) Reliable
                    m3   m1
          m3
                    m1   m2
     m1        m2
                    m1        m2
                                   Not Reliable but it satisfies
                                   FIFO Order
                    m3   m1 m2
          m3

## Page 7 — Example
    Example
                    m1   m2 m3
     m1        m2
                    m2 m3
                                    Reliable Broadcast but not
                         m2         FIFO Broadcast
                    m3
          m3
                    m3   m2
     m1        m2
                    m3        m2   Uniform Reliable Broadcast
                                   but not FIFO Broadcast
                    m3        m2
          m3

## Page 8 — FIFO Broadcast - Implementation
    FIFO Broadcast - Implementation
                          FIFO_Broadcast (m) FIFO_Deliver(s,m)
                                    FIFO Broadcast
                             Broadcast (m)        Deliver(s,m)
                                             RB

## Page 9 — Example 1
       Example 1
                   Next1= 2 1   1                  Next1=      3    1    1
          m1 lsn =1       m1                 m2 lsn =2        m2
                1                                  1
                                                    <P1, m2, 2>
            <P1, m1, 1>
                                                                                     Next2= 2 1 1
                                                                                             m1 m2
                                                         Pending={<p1, m2, 2>}                Next2= 3     1   1
                                                                                              Pending={}
                           m1                                       m2
    lsn=0
                          Next3= 2   1   1                         Next3= 3      1    1
    Pending={}
    Next = 1 1   1

## Page 10 — Example 2
       Example 2
                   Next1= 2 1   1         Next1=       3   1   1
          m1 lsn =1       m1        m2 lsn =2        m2
                1                         1
                                           <P1, m2, 2>
            <P1, m1, 1>
                                                Pending={<p1, m2, 2>}
    lsn=0                                       Pending={<p1, m2, 2>}
    Pending={}
    Next = 1 1   1

## Page 11 — Example 3
       Example 3
                   Next1= 2 1   1                  Next1=   3    1   1
          m1 lsn =1       m1                 m2 lsn =2      m2
                1                                  1
                                                    <P1, m2, 2>
            <P1, m1, 1>
                                                                         Next2= 2 1   1
                                                                                 m1
                           m1
    lsn=0
                          Next3= 2   1   1
    Pending={}
    Next = 1 1   1

## Page 12 — Causal Order Broadcast
    Causal Order Broadcast
    Ensures that messages are delivered according to the cause–effect relationships
    ◦ Causal order is an extension of the happened-before relation
    A message m1 may have potentially caused another message m2 (denoted as m1
    → m2) if any of the following holds:
    a) some process p broadcasts m1 before it broadcasts m2
    b) some process p delivers m1 and subsequently broadcasts m2
    c) there exists some message m′ such that m1 → m′ and m′ → m2

## Page 13 — Causal Order Broadcast
    Causal Order Broadcast
    Specification
    Causal Order Broadcast can be uniform/non uniform
                                                        CO_Broadcast (m)   CO_Deliver(m)
                                                              Causal Order Broadcast
                                                             Same as Reliable Broadcast
                                                             (URB for Uniform FIFO
                                                             Broadcast
                                                              Causal Order

## Page 14 — Causal Order Broadcast
    Causal Order Broadcast
    Observation
     ◦ Causal Broadcast = Reliable Broadcast + Causal Order
      ◦ Causal Order ⟹ FIFO Order
      ◦ But FIFO Order ⇏ Causal Order
     ◦ Causal Order = FIFO Order + Local Order
      ◦ Local Order: if a process delivers a message m_a before sending a
       message m_b, then no correct process deliver m_b if it has not already
       delivered m_a

## Page 15 — Example 1
    Example 1
                  m3   m1   m2
    m1   m2                      FIFO Reliable but Not
                                 Causal
                  m1   m2   m3
          m1 m3   m2   m3          To have causal we need
                                   • m1 -> m2 (FIFO)
                                   • m1 -> m3 (local Order)

## Page 16 — Example 2
    Example 2
                  m1   m3   m2
    m1   m2                      Causal Reliable
                  m1   m2   m3
          m1 m3   m2   m3          To have causal we need
                                   • m1 -> m2 (FIFO)
                                   • m1 -> m3 (local Order)
                                        m1, m2, m3
                                        m1, m3, m2

## Page 17 — Example 3
    Example 3
                  m1   m2   m3
    m1   m2                      Causal Reliable
                  m1   m2   m3
    m1    m2 m3        m3          To have causal we need
                                   • m1 -> m2 (FIFO)
                                   • m2 -> m3 (local Order)
                                        m1, m2, m3

## Page 18 — Causal Order Broadcast
    Causal Order Broadcast
    Implementation
                                              CO_Broadcast (m)        CO_Deliver(s,m)
                                                    Causal Order Broadcast
                    The function rank()
                 associates an entry of the      Broadcast (m)         Deliver(s,m)
                  vector to each process
                                                                 RB

## Page 19 — Waiting Causal Broadcast example
    Waiting Causal Broadcast example
          0             1             1
                            m1            m2
          0             0             0
    p1    0    m1       0             1
          0                           1             1            1
          0                           0             0   m1       0   m2
    p2    0                           0             0            1
          0         1                      1                      When m2 arrives
                        m1                     m2                     V2 > m.VC
          0         0                      0
                                                             then p2 delays the delivery
    p3    0         0            m2        1
         V[]

## Page 20 — Causal Order Broadcast: Safety
    Causal Order Broadcast: Safety
    Property:
     ◦ Let two broadcast messages m and m’ such that broadcast(m) → broadcast(m’) then each process
       have to deliver m before m’
    Observation:
     ◦ if m is the k-th message sent by pi then m.Vc[ i ]= k-1
    Safety property can be proved by induction using the causal ordering relation among
    broadcast messages
    Definition:
     ◦ Let two broadcast events b and b’ with b → b’. These events have a causal distance k
       if  a sequence of k broadcast events b1 … bk such that
       ◦  I  {1… k } bi → bi+1  () m* | bi → m* → bi+1
       ◦ b → b1
       ◦ bk → b’

## Page 21 — Proof – basic case (K=0)
    Proof – basic case (K=0)
      Given two messages m, m’ such that
         ◦   broadcast(m) → broadcast(m’)
         ◦   There does not exists broadcast(m’’) such that
             broadcast(m) → broadcast(m’’)  broadcast(m’’) → broadcast(m’).
      We can have two distinct cases
         1. m and m’ have been issued by the same process
         2. m and m’ have been issued by distinct processes

## Page 22 — Case 1 – brodacast produced by the same
    Case 1 – brodacast produced by the same
    process
     ➢pj is the receiver
     ➢For line 3 in broadcast procedure
          ➢     m’.VC[i]:= m.VC[i]+1.
                if m is the h-th message sent by pi, m.VC[i]=h-1 and m’.VC[i]=h.
     ➢A process pj that receives m’ verifies the following delivery condition:
          ➢      x  {1,…,n} m’.VC[x] ≤ Vj[x] and m’.VC[i] ≤ Vj[i]
     ➢Vi[x] is equals to h if and only if the h-th message sent by px was delivered by pi.
      (line 3 receive thread).
     ➢Consequently from 2,3,4, m’ can be delivered only after the deliver of m.

## Page 23 — Case 2 – brodacast produced by distinct
    Case 2 – brodacast produced by distinct
    processes
      m and m’ was been sent by distinct processes, respectively pi e pj. pk is the receiver.
      broadcast(m) → broadcast(m´), m’ was broadcasted by pj after the deliver of m.
      Without loss of generality m.VC[i]=h-1
       ◦ For line 3 of reception thread e for assumption of k=0 we have m’.VC[i]=h.
      The receiver process pk respects the following delivery condition:
       ◦  x  {1,…,n} m’.VC[x] ≤ Vk[x] and m’.VC[i] ≤ Vk[i]
      To deliver the message, m’.VC[i] ≤ Vk[i], that is Vk[i] ≥ h
      Vk[i] is equals to h if and only if the h-th message sent by pi has been delivered by pk.
      (line 3 of reception thread thread).
      For 2,3,4, pk can deliver m’ only after the deliver of m

## Page 24 — Proof – Inductive step(k>0)
    Proof – Inductive step(k>0)
     a sequence of k broadcast events b1, b2 … bk such that
     b → b1 → b2 → … → bk → b’
    Inductive hypothesis : m has been delivered before mk
    We have to prove that mk has been delivered before m’.
     ◦ It follows from the basic case.
    m has been delivered before m’.

## Page 25 — Causal Order Broadcast: Liveness
    Causal Order Broadcast: Liveness
    Property:
     ◦ Eventually each message will be delivered
    Liveness is guaranteed by the following assumptions:
     ◦ The number of broadcast events that precedes a certain event is finite
     ◦ Channels are reliable

## Page 26 — Causal Order Broadcast
    Causal Order Broadcast
    Implementation
                                                  CO_Broadcast (m)        CO_Deliver(s,m)
                   append(L, x) adds an
                  element x at the end of               Causal Order Broadcast
                           list L
                   (implicit assumption) No two
                 processes broadcast the same m      Broadcast (m)         Deliver(s,m)
                              by the order
                               in the list                           RB

## Page 27 — Non-Waiting Causal Broadcast
    Non-Waiting Causal Broadcast
    example
                                                p1 is already aware of <p1, m1> so
                          m1        m2                    it just delivers m2
     p1         m1
                                                        p2 is not aware of <p1, m1> but it
                                                                got it through m2…
                                    m1 m2               So, it will deliver both m1 and m2
     p2
                                           <p1, m1> is sent
     <p1, m1> is                          together with m2        p2 already delivered m2 so it
    added to past    m1              m2                                    discards it
     p3                        m2

## Page 28 — Advantages of Ordered Communication
     Advantages of Ordered Communication
     ◦ Causal Order is not enough strong to avoid anomalies
     ◦ E.g. Bank account replicated on two sites
                             Deposit
                  A:£100      £20              A:£120              A:£132
            R1
                  A:£100
            R2
                             Add 10%           A:£110              A:£130
                              interest
    o same initial state, different final state at the two sites
    o To have the same final state we need to ensure that the order of deliveries is the same at each
      process.
    o Note that ensuring the same delivery order at each replicas does not consider the sending
      order of messages

## Page 29 — Total Order Broadcast
          Total Order Broadcast
          A total-order (reliable) broadcast abstraction orders all messages, even those
          from different senders and those that are not causally related
                                                      The total-order broadcast abstraction is
          Reliable Broadcast + Total Order            sometimes also called atomic broadcast
                                                      message delivery occurs as if the broadcast
    processes agree on the   Processes agree on the   were an indivisible “atomic” action
     same set of messages      same sequence of
         they deliver              messages
                                                      the message is delivered to all or to none of
                                                      the processes and, if the message is
                                                      delivered, every other message is ordered
                                                      either before or after this message.

## Page 30 — Total Order Broadcast
    Total Order Broadcast
     Total order is orthogonal with respect to FIFO and Causal Order.
    Total order would accept indeed a computation in which a process pi sends n
    messages to a group, and each of the processes of the group delivers such
    messages in the reverse order of their sending.
    - The computation is totally ordered but it is not FIFO.

## Page 31 — Relationship between Broadcast Specifications
    Relationship between Broadcast Specifications
            Reliable             Total Order               Atomic
           broadcast                                      broadcast
     FIFO Order                                                FIFO Order
          FIFO                   Total Order              FIFO Atomic
        broadcast                                           broadcast
                  Causal Order                 Causal Order     Local Order
    Local Order
            Causal               Total Order           Causal Atomic
           broadcast                                     broadcast

## Page 32 — Let’s Identify
             Let’s Identify
                        Total Order
    Execution 3
    Execution 4
                                      Causal Reliable Broadcast
                                           FIFO Reliable Broadcast
                                            Reliable Broadcast
          Execution 1                                                Execution 2

## Page 33 — Execution 1
    Execution 1
    m1   m2   m2   m1   m4   m3
                                  Reliable, Total, not FIFO
                                   FIFO Order
              m2   m1   m4   m3    • m1 -> m2
                                   • m3 -> m4
    m3 m4     m2   m1   m4   m3

## Page 34 — Execution 2
    Execution 2
    m1   m2   m2    m1   m4   m3
                                   Reliable, not total, not FIFO
                                    FIFO Order
              m2    m1   m4   m3    • m1 -> m2
                                    • m3 -> m4
    m3 m4      m4   m3   m2   m1

## Page 35 — Execution 3
    Execution 3
                   m3   m1   m2   Total, FIFO, Not Causal
    m1   m2
                                  Ordering Relationships
                                  • m1 -> m2 (FIFO order)
         m1                       • m1 -> m3 (local order)
              m3
                   m3   m1   m2

## Page 36 — Execution 4
    Execution 4
                   m1   m2    m3
    m1   m2
                                                 Total, FIFO, Causal
         m1                                  Ordering Relationships
                        m2    m3             • m1 -> m2 (FIFO order)
              m3
                                             • m1 -> m3 (local order)
                         m1                  •    m1, m2, m3
                                   m2   m3   •    m1, m3, m2

## Page 37 — Exercise
        Exercise
    Provide all the delivery sequences such that both total order and causal order are satisfied.
         m1
                  m1
                            m2
                                                                                       Broadcast
                                         m2                                            Deliver
                  m3                                  m4

## Page 38 — Exercise
    Exercise
    1.   Provide all the possible sequences satisfying Causal Order
    2.   Complete the execution in order to have a run satisfying FIFO order but not causal
         order
*[embedded images: img-038-008.png (601x177)]*

## Page 39 — Exercise
    Exercise
    1.   Provide the list al all the possible delivery sequences that satisfy both Total
         Order and Causal Order
    2.   Complete the history (by adding the missing delivery events) in order to
         satisfy Total Order but not Causal Order
    3.   Complete the history (by adding the missing delivery events) in order to
         satisfy FIFO Order but not Causal Order nor Total Order
*[embedded images: img-039-009.png (601x225)]*

## Page 40 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 3 - from Section 3.9 (except 3.9.6)
