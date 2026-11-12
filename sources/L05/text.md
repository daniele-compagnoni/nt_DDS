## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in Computer
    Science
    AA 2025/2026
    LECTURE 5: LOGICAL CLOCK

## Page 2 — Recap
    Recap
    Physical clock synchronization algorithms have the aim to coordinate processes to
    reach an agreement on a common notion of time
    The accuracy of the synchronization is strongly dependent on the estimation of
    transmission delay
     ◦ ISSUE: it can be hard to find a good estimation
    OBSERVATION
     ◦ In several applications it is not important when things happened but in which order they
       happened
    We need to find a reliable way to order events without using clock synchronization!

## Page 3 — Happened-Before relation
    Happened-Before relation
    OBSERVATION
     ◦ Two events occurred at some process pi happened in the same order as pi observes them
     ◦ When pi sends a message to pj the send event happens before the deliver event
    Lamport introduces the happened-before relation to capture causal dependencies
    between events (causal order relation)
     ◦ We note with →i the ordering relation between events in a process pi
     ◦ We note with → the happened-before between any pair of events

## Page 4 — Happened-Before Relation: Definition
    Happened-Before Relation: Definition
    Two events e and e’ are related by happened-before relation (e → e’) if:
     ◦  pi | e →i e’
     ◦  m | e=send(m) and e’=deliver(m)
     ◦  e, e’, e’’ | (e → e’’)  (e’’ → e’) (happened-before relation is transitive)
           e0     e1         e2        e3
      pi
                                               m
      pj
                                                e4           e5

## Page 5 — Happened-Before Relation
    Happened-Before Relation
    OBSERVATIONS
    ◦ Happened-before relation imposes a partial order over events of the execution history
      ◦ It may exists a pair of events <ei,ej> such that ei and ej are not in happened-before relation
      ◦ If ei and ej are not in happened-before relation then they are concurrent (ei||ej)
    ◦ For any pair of events ei and ej in a distributed system only one of the following holds
      ◦ ei → ej,
      ◦ ej → ei
      ◦ ei||ej
                        e0       e1                        e3
                   pi
                                             e2                      m
                   pj
                                                                      e4               e5

## Page 6 — Logical Clock
    Logical Clock
    The Logical Clock, introduced by Lamport, is a software counter that monotonically
    increases its value
    A logical clock Li can be used to timestamp events
    tse = Li(e) is the “logical” timestamp assigned by a process pi to events e using its current
    logical clock
    PROPERTY
     ◦ If e → e’ then tse < tse’
    Observation
     ◦ The ordering relation obtained through logical timestamps is only a partial order

## Page 7 — Scalar Logical Clock: an implementation
    Scalar Logical Clock: an implementation
    Each process pi initializes its logical clock Li=0 ( i = 1….N)
    pi increases Li of 1 when it generates an event (either send or receive)
     ◦ Li = Li + 1
    When pi sends a message m
     ◦ creates an event send(m)
     ◦ increases Li
     ◦ timestamps m with ts=Li
    When pi receives a message m with timestamp ts
     ◦ Updates its logical clock L i = max(ts, Li)
     ◦ Produces an event receive(m)
     ◦ Increases Li

## Page 8 — Scalar Logical Clock: example
    Scalar Logical Clock: example
                       L1=0     L1=1          L1=2            L1=6       L1=7 L1=8
                                 e11         e21             e31        e41   e51
                         p1
                         L2=0          L2=2 L2=3                     L2=7            L2=9
                         p2            e12  e22                      e32             e42
                         L3=0        L3=1            L3=4 L3=5 L3=6         L3=8
                         p3            e13           e23   e33 e43           e53
    eji is j-th event of process pi
    Li is the logical clock of p i
    NOTE
    ◦ e11 → e21 and timestamps reflect this property
    ◦ e11 || e13 and respective timestamps have the same value
    ◦ e12 || e13 but respective timestamps have different values

## Page 9 — Limits of Scalar Logical Clock
    Limits of Scalar Logical Clock
    Scalar logical clock can guarantee the following property
     ◦ If e → e’ then tse < tse’
    But it is not possible to guarantee
     ◦ If tse < tse’ then e → e’
    Consequently:
     ◦ Using scalar logical clocks, it is not possible to determine if two events are concurrent or related
       by the happened-before relation
    Mattern [1989] and Fridge [1991] proposed an improved version of logical clock where
    events are timestamped with local logical clock and node identifier
     ◦ Vector Clock

## Page 10 — Vector Clock : definition
    Vector Clock : definition
    Vector Clock for a set of N processes is composed by an array of N integer counters
    Each process pi maintains a Vector Clock Vi and timestamps events by mean of its
    Vector Clock
    Similarly to scalar clock, Vector Clock is attached to message m
     ◦ in this case the timestamp will be an integer vector (i.e., an array of integer)
    Vector Clock allows nodes to order events in happens-before just looking at their
    timestamps
     ◦ Scalar clocks: e → e’ implies L(e) < L(e’)
     ◦ Vector clocks: e → e’ iff L(e) < L(e’)

## Page 11 — Vector Clock : an implementation
    Vector Clock : an implementation
    Each process pi initializes its Vector Clock Vi
     ◦ Vi[ j ]=0  j = 1 … N
    pi increases Vi[i] of 1 when it generates an event
     ◦ Vi[ i ]= Vi[ i ] +1
    When pi sends a message m
     ◦ Creates an event send(m)
     ◦ Increases Vi
     ◦ timestamps m with ts=Vi
    When pi receives a message m containing timestamp ts
     ◦ Updates it logical clock Vi [ j ] = max(ts[ j ], Vi [ j ] )  j = 1… N
     ◦ Generates an event receive(m)
     ◦ Increases Vi

## Page 12 — Vector Clock: an example
    Vector Clock: an example
               0         1                    2                           3               4             5
               0   e11   0          e21       0                 e31       2         e41   2   e51       2
          p1
               0         0                    1                           3               3             3
               0               1                  1                                 1                             5
               0                1                 2                                 3                             4
          p2                 e12        e22                                   e32                           e42
               0                0                 0                                 4                             4
               0                    0                 1         1             1                     4
               0                    0                           2             2                     2
          p3             e13                      e23 2   e33       e43                       e53
               0                    1                 2         3             4                     5

## Page 13 — Vector Clock: properties
    Vector Clock: properties
    A Vector Clock Vi
     ◦ Vi[ i ] represents the number of events produced by pi
     ◦ Vi[ j ] with i ≠ j represents the number of events generated by p j that pi can known
    V = V’ if and only if
     ◦ V[ j ] = V’ [ j ]  j = 1 … N
    V ≤ V’ if and only if
     ◦ V[ j ] ≤ V’ [ j ]  j = 1 … N
    V < V’ therefore the event associated to V happened before the event associated
    to V’ if and only if
     ◦ V ≤ V’  V ≠ V’
       ◦  i = 1…N V’ [ i ] ≥ V [ i ]
       ◦  i  {1 … N} | V’ [ i ] > V [ i ]

## Page 14 — A comparison of Vector Clocks
    A comparison of Vector Clocks
           1       1
           0       1         V (e) < V’ (e’) then e → e’
           0       0
          V        V’
           1       0
           0       0         V (e)  V’ (e’) then e || e’
           0       1
          V        V’
          Differently from Scalar Clock, Vector Clock allows to determine if two
          events are concurrent or related by a happened-before relation

## Page 15 — Logical clock in distributed algorithms
    Logical clock in distributed algorithms
    We have seen two mechanisms to represent logical time
     ◦ Scalar Clock
     ◦ Vector Clock
    Each mechanism can be used to solve different problems, depending on the
    problem specification
     ◦ Scalar Timestamp → Lamport’s Mutual Exclusion
     ◦ Vector Timestamp → Causal Broadcast

## Page 16 — Distributed Mutual
    Distributed Mutual
    Exclusion

## Page 17 — The Mutual Exclusion Problem
    The Mutual Exclusion Problem
    Let us consider
     ◦ a set of processes 𝛱 = {p1, p2, … pn}
     ◦ a set of resources R= {r1, r2, … rm}
                                      r1        r2             rm
                                 p1        pi        pi             p2
                        p1            p2                  pi             pn
    PROBLEM
     ◦ Processes need to access resources exclusively and we need to design a distributed
       abstraction that allows them to coordinate to get access to resources

## Page 18 — System Model
    System Model
    Let us consider
     ◦ a set of processes 𝛱 = {p1, p2, … pn}
     ◦ a set of resources R= {r1, r2, … rm}
       ◦ For the sake of simplicity let us assume |R| = 1
    The system is asynchronous
    Processes are not going to fail (they will be always correct)
    Processes communicate by exchanging messages on top of perfect point-to-point
    links

## Page 19 — The Mutual Exclusion abstraction
    The Mutual Exclusion abstraction
    EVENTS
    ◦ request(): it issues a request to enter into the critical section
    ◦ ok(): it notifies the process that it can now access the critical section
    ◦ release(): it is invoked to leave the critical section and to allow someone else to enter
    PROPERTIES
    ◦ Mutual Exclusion: at any time t, at most one process p is running the critical section
    ◦ No-Deadlock: there always exists a process p able to enter the critical section
    ◦ No-Starvation: every request() and release() operation eventually terminate
                      request()              ok()          release()
                                          ME

## Page 20 — Different Approaches to
    Different Approaches to
    Distributed Mutual Exclusion
        Coordinator-based
                                                      Tomorrow
           Token-based (over logical ring topology)
           Quorum-based
                                                      Today
        Logical Clock-based
*[embedded images: img-020-000.png (214x40), img-020-001.png (214x40), img-020-002.png (125x50), img-020-003.png (125x50)]*

## Page 21 — Timestamp-based algorithm: Lamport’s Distributed
    Timestamp-based algorithm: Lamport’s Distributed
    Mutual Exclusion
    Difference from concurrent system
     ◦ When a process wants to enter the CS sends a request message to all the other
    An history of the operations is maintained by using a counter (timestamp)
    Each transmission and reception event is relevant to the computation
     ◦ The counter is incremented for each send and receive event
     ◦ The counter is incremented also when a message, not directly related to the mutual
       exclusion computation, is sent or received.

## Page 22 — Lamport’s algorithm: implementation
    Lamport’s algorithm: implementation
    Local data structures to each process pi
     ◦ ck
       ◦ Is the counter for process pi
     ◦ Q
       ◦ Is a queue maintained by pi where CS access requests are stored
    Algorithm rules for a process pi
     ◦ Request to access the CS
       ◦ pi sends a request message, attaching ck, to all the other processes
       ◦ pi adds its request to Q
     ◦ Request reception from a process pj
       ◦ pi puts pj request (including the timestamp) in its queue
       ◦ pi sends back an ack to pj

## Page 23 — Lamport’s algorithm: implementation
    Lamport’s algorithm: implementation
    Algorithm rules for a process pi
     ◦ pi enters the CS iff
       1.   pi has, in its queue, a request with timestamp t
       2.   t is the small timestamp in the queue
       3.   pi has already received an ack with timestamp t’ from any other process and t’>t
     ◦ Release of the CS
       ◦ pi sends a RELEASE message to all the other processes
       ◦ pi deletes its request from the queue
     ◦ Reception of a release message from a process pj
       ◦ pi deletes pj’s request from the queue

## Page 24 — Lamport’s algorithm: example
    Lamport’s algorithm: example
            0   1
                                                 3
                    1
            0
                                3
            0           2   3
                                    t= 3, id=3
                                                     Program Message
       p3 sends its CS access
       request                                       CS access Message

## Page 25 — Lamport’s algorithm: example
    Lamport’s algorithm: example
                                   t= 3, id=3
          0   1                     4 5
                                                5
                  1
                                                t= 3, id=3
          0                                         4 5
                              3                               5
                                    3
          0           2   3                               6
                                  t= 3, id=3
                                                                  Program Message
                          p1 e p2 receive p3 request, they
                          put it in the queue and send            CS access Message
                          back an ack                             Ack Message

## Page 26 — Lamport’s algorithm: example
    Lamport’s algorithm: example
                                                       t= 6, id=1
                                      t= 3, id=3
                                                       t= 3, id=3
           0   1                       4 5               6
                                                                 6   t= 6, id=1
                                                   5     6
                                                                     t= 3, id=3
                   1
                                                   t= 3, id=3
           0                                           4 5            6       7
                                 3                               5
                                       3
           0           2     3                               6            7 8
                                                                                  t= 3, id=3
                                     t= 3, id=3
                                                                                  t= 6, id=1
         Program Message
         CS access Message                         Also p1 sends a request for
         Ack Message                               the CS

## Page 27 — Lamport’s algorithm: example
    Lamport’s algorithm: example
                                                       t= 6, id=1
                                      t= 3, id=3
                                                       t= 3, id=3
           0   1                       4 5              6                                  9 10
                                                                 6   t= 6, id=1
                                                   5     6
                                                                     t= 3, id=3
                   1                                                                   8
                                                   t= 3, id=3                                  8
           0                                           4 5            7       8
                                 3                               5
                                       3
           0           2     3                               6            7 8                      9
                                                                                  t= 3, id=3
                                     t= 3, id=3
                                                                                  t= 6, id=1
         Program Message
         CS access Message                                                          p1 has received both the ack, has
                                                                                    its request in the queue but it is not
         Ack Message                                                                the one with the smallest
                                                                                    timestamp then it has to wait

## Page 28 — Lamport’s algorithm: example
    Lamport’s algorithm: example
                                                       t= 6, id=1
                                      t= 3, id=3
                                                       t= 3, id=3
          0    1                       4 5              6                                  9 10
                                                                 6   t= 6, id=1
                                                   5     6
                                                                     t= 3, id=3
                   1                                                                   8
                                                   t= 3, id=3                                  8
          0                                            4 5            7       8
                                 3                               5
                                       3
          0            2     3                               6            7 8                      9 CS
                                                                                  t= 3, id=3
                                     t= 3, id=3
                                                                                  t= 6, id=1
         Program Message
         CS access Message                                                          p3 has received both the ack, has
         Ack Message                                                                its request in the queue and it is
                                                                                    the one with the smallest
         Reales Message                                                             timestamp then it can enter the CS

## Page 29 — Lamport’s algorithm: example
    Lamport’s algorithm: example
                                                  t= 6, id=1                                                  t= 6, id=1
                                 t= 3, id=3
                                                  t= 3, id=3
       0   1                      4 5              6                                  9 10                    11        CS
                                                            6   t= 6, id=1
                                              5     6
                                                                t= 3, id=3
               1                                                                  8                             t= 6, id=1
                                              t= 3, id=3                                  8
       0                                          4 5            7       8                                     11
                            3                               5
                                  3
       0           2    3                               6            7 8                      9 CS 10
                                                                             t= 3, id=3
                                t= 3, id=3                                                                 t= 6, id=1
                                                                             t= 6, id=1
           Program Message
           CS access Message                                                              p1 now can access the CS because
           Ack Message                                                                    it has received both the ack and its
                                                                                          timestamp is the smallest one
           Reales Message

## Page 30 — Lamport’s algorithm: safety proof
    Lamport’s algorithm: safety proof
    Let us suppose by contradiction that both pi and pj enter the CS
     ◦  both the processes have received an ack from any other process and, to enter the CS, the
       timestamp has to be the smallest in the queue
       ◦ ti < tj < acki.ts
       ◦ tj < ti < ackj.ts
                                                      Both processes receive the ack when
                                                      the two requests are in the queue but
                                                      ME is guaranteed by the total order
                         t                 ack        on the timestamps
                         i        t        i
                                  j
                                                      pj‘s ack arrives after pj‘s request but
             pj ack arrives before p j request then   before pi‘s ack then pi enters the CS
             pi enters the CS without any problem     without any problem and sends its
                                                      ack after executing the CS

## Page 31 — Lamport’s algorithm: properties
    Lamport’s algorithm: properties
    Fairness is satisfied: different requests are satisfied in the same order as they
    are generated
     ◦ Such order comes from the happened-before relation:
        If two requests are in happened-before relation then they are satisfied in the same order.
        If two request are concurrent with respect to the happended before relation then the
         access can happen in any order

## Page 32 — Lamport’s algorithm: performances
    Lamport’s algorithm: performances
    Lamport’s algorithm needs 3(N-1) messages for the CS execution
     ◦ N-1 requests
     ◦ N-1 acks
     ◦ N-1 releases
    In the best case (none is in the CS and only one process ask for the CS) there is a
    delay (from the request to the access) of 2 messages

## Page 33 — Ricart-Agrawala’s algorithm: implementation
         Ricart-Agrawala’s algorithm: implementation
                Local variables
            ◦       #replies (initially 0)
            ◦       State  {Requesting, CS, NCS} (initially NCS)
            ◦       Q pending requests queue (initially empty)
            ◦       Last_Req
            ◦       Num
                Algorithm
    begin                                         Upon receipt REQUEST(t) from pj
    1.   State=Requesting                         1. If State=CS or (State=Requesting and {Last_Req,i}<{t,j})
    2.   Num=num+1; Last_Req=num                  2. Then insert in Q{t, j}
    3.    i=1…N send REQUEST(num) to pi          3. Else send REPLY to pj
    4.   Wait until #replies=n-1                  4. Num=max(t,num)
    5.   State=CS
    6.   CS                                       Upon receipt of REPLY from pj
    7.    rQ send REPLY to r
    8.   Q= ; State=NCS; #replies=0              1. #replies=#replies+1

## Page 34 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
    NCS
            num=1                    1
            Last_Req = num =1
    NCS     R
                         1
     NCS
                P2 requires the CS

## Page 35 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
    NCS
                    num=1                   1
                    Last_Req = num =1
    NCS            R
                               1                       Reply
     NCS
                                        num= max (t, num)
           P3 receives the              =max (1, 0) = 1
           request of P2

## Page 36 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
           Also P1 tries to access           num=1
    NCS    the CS                            Last_Req = num =1
                                         R
            num=1                    1
            Last_Req = num =1
    NCS     R
                        1                      Reply
     NCS
                         num= 1

## Page 37 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                                  num=1
                            Last_Req = num =1
                                                            P1 receives the
     NCS                                                    request of P2
                                         R
             num=1                  1                   1
             Last_Req = num =1
                                                1
     NCS     R
                        1                           Reply
      NCS
                      num= 1

## Page 38 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                                  num=1
                                                            {Last_Req , i} < {t, j}?
                            Last_Req = num =1
     NCS
                                         R                  {1, 1} < {1, 2}? YES
             num=1                  1                   1
             Last_Req = num =1
                                                1
     NCS     R
                        1                           Reply
      NCS
                      num= 1

## Page 39 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                                  num=1                           num=max (t, num)
                            Last_Req = num =1                     num =max (1, 1) =1
     NCS
                                                            1,2
                                         R
             num=1                  1                   1
             Last_Req = num =1
                                                1
     NCS     R
                        1                           Reply
      NCS
                      num= 1

## Page 40 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                                  num=1             Q
                            Last_Req = num =1           1,2
     NCS
                                         R
             num=1                  1                     1
             Last_Req = num =1
                                                1
     NCS     R
                        1                           Reply
                                                               Reply
      NCS
                      num= 1                                  num=max (t, num)
                                 P3 receives the              num =max (1, 1) =1
                                 request of P1

## Page 41 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                       num=1           Q
                    Last_Req = 1           1,2
    NCS
                             R
           num=1
           Last_Req =1                       1      {Last_Req , i} < {t, j}?
                                   1
    NCS    R
                    1                               {1, 2} < {1, 1}? NO
                1                      Reply
                                                       Reply
     NCS
               num= 1
                                           num =1
                    P2 receives the
                    request of P1

## Page 42 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                       num=1           Q
                    Last_Req = 1           1,2
    NCS
                             R
           num=1
           Last_Req =1                       1
                                                    Reply
                                   1
    NCS    R
                    1
                1                      Reply
                                                    Reply
     NCS
               num= 1
                                           num =1
                    P2 receives the
                    request of P1

## Page 43 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                       num=1           Q
                    Last_Req = 1           1,2
    NCS
                             R
           num=1
           Last_Req =1                       1                   Reply
                                   1                #replies=1
    NCS    R
                    1
                1                      Reply
                                                           Reply
     NCS
               num= 1
                                           num =1
                                       P2 receives the Reply
                                       sent from P3

## Page 44 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                       num=1           Q
                    Last_Req = 1           1,2                   #replies=1
    NCS
                             R
           num=1
           Last_Req =1                       1                   Reply
                                   1                #replies=1
    NCS    R
                    1
                1                      Reply
                                                           Reply
     NCS
               num= 1
                                           num =1
                                                    P1 Riceve il Reply da
                                                    P2

## Page 45 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                       num=1           Q
                    Last_Req = 1                                         #replies=2
                                           1,2
    NCS
                             R                                                CS      CS
           num=1
           Last_Req =1                       1                   Reply
                                   1                #replies=1
    NCS    R
                    1
                1                      Reply
                                                           Reply
     NCS
               num= 1
                                           num =1
                                                      P1 receives the Reply
                                                      sent from P3

## Page 46 — Ricart-Agrawala’s algorithm: example
    Ricart-Agrawala’s algorithm: example
                                             Q
                                CS   CS    NCS   #replies=0
                        Reply             Reply
                                                       #replies=2
           #replies=1
                                                        CS    CS    NCS   #replies=0
                  Reply
      num =1
                                                         P2 receives the second
                                                         Reply and accesses CS
