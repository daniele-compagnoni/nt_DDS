## Page 1 — Dependable Distributed Systems (9 CFU)
                                     Dependable Distributed Systems (9 CFU)
                                                   19/02/2025
                                                    Exam A
    Family Name_______________________Name___________________Student ID_____________
    Ex1: Provide the definition of dependability, describe the main dependability attributes and the
    principal techniques that should be employed to design and develop dependable distributed systems.
    Ex2: Let us consider the following execution history
                                     m2               m3                m4
                                                            m4
          p1
                                                                  m2         m3     m4
                                                                                                             Broadcast
          p2
                                                 m5               m3         m4
                 m1                        m5
          p3                                                                                                 Deliver
                                    m2                             m3        m4
                           m2               m3
          p4
    Assess the truthfulness of every statement and provide a motivation for your answer:
     1    The proposed run satisfies the Best Effort Broadcast specification                                             T   F
     2    The strongest specification satisfied by the proposed run is Uniform Reliable Broadcast                        T   F
          If p3 does not deliver m5, then the resulting run satisfies the Uniform Reliable Broadcast
     3                                                                                                                   T   F
          specification
          If p3 does not deliver m5 and it remains correct (i.e., the failure will not happen), then the
     4                                                                                                                   T   F
          resulting run satisfies the Uniform Reliable Broadcast specification
     5    If p3 does not crash, then the resulting run satisfies the Best Effort Broadcast specification                 T   F
     6    The run satisfies TO(NUA, SUTO)                                                                                T   F
     7    The run satisfies TO(NUA, WNUTO) but not TO(NUA, WUTO)                                                         T   F
     8    Let us assume p3 does not deliver m5, then the resulting run satisfies TO(UA, WNUTO)                           T   F
     9    Let us assume p2 crashes, then the resulting run satisfies TO(NUA, WUTO)                                       T   F
     10   If p3 does not deliver m3 and m4, then the resulting run satisfies TO(NUA, SUTO)                               T   F
    Ex3: Let us consider the following execution history
                                write(x)               write(a)                   write(b)
                      P1
                                            read2()                                                read6()
                      P2
                                read1()                                 read3()          read5()
                      P3
                                                                       read4()
                      P4

## Page 2 — Assuming that the initial value stored in the register is 0, assess the truthfulness of ev
    Assuming that the initial value stored in the register is 0, assess the truthfulness of every statement and provide
    a motivation for your answer:
     1       If the proposed run refers to a regular register, then 0 is a valid value for read1                                              T        F
     2       If the proposed run refers to a regular register, then 0 is not a valid value for read2                                          T        F
     3       If the proposed run refers to a regular register, then a is a valid value for read4                                              T        F
     4       If the proposed run refers to a regular register, then x can be returned only by read2                                           T        F
     5       If the proposed run refers to a regular register, then read6 may return only b                                                   T        F
     6       If the proposed run refers to an atomic register, then read1 and read2 must return the same value                                T        F
     7       If the proposed run refers to an atomic register, then read5 returns b if and only if read3 returns b                            T        F
     8       If the proposed run refers to an atomic register, then read3 and read4 must always return the same value                         T        F
     9       If the proposed run refers to an atomic register and read3 returns b, then read5 necessarily returned b                          T        F
             If the proposed run refers to an atomic register and read2 returned a then read4 can return only the
     10                                                                                                                                       T        F
             value a
                                                            SDAC - Esercizi sull’ordinamento
    Ex4: Let us consider a distributed system composed of 9 processes arranged as shown in the topology
    in the following figure (left). Let us consider the broadcast algorithm reported in the following figure
                                                                             Marzo 2024
    (right).
                                                                   Algorithm 1: Broadcast Algorithm
                                                                   1 Init
                                                                   2 neighnours    get my neighbours();
                                                                   3 delivered  ;;
                                                                   4 pending   ;;
                       B                 E                         5 upon event Broadcast(m)
                                                                   6 foreach pj 2 neighbours do
                                                                   7     trigger pp2pSend(M SG, m, myId, myId) to pj ;
                                                                   8 end
                                                                   9 trigger Bcast Deliver(m);
                                G                                 10 delivered   delivered [ {m};
                                                                  11   upon event pp2pDeliver(M SG, m, src, pi )
                                                                  12   pending  pending [ {hm, src, pi i};
         A              C                F                H       13
                                                                  14
                                                                     when pending 6= ;
                                                                     if 9hm, src, pi i 2 pending such that src 2 neighbours AND m 2/ delivered then
                                                                  15     trigger Bcast Deliver(m);
                                                                  16     delivered      delivered [ {m};
                                                                  17     foreach pj 2 neighbours do
                                                                  18          trigger pp2pSend(M SG, m, src, myId) to pj ;
                                                                  19     end
                       D                 G                        20 end
                                                                  21 if 9hm, src, pi i 2 pending AND occurrences(m)     f + 1 AND m 2
                                                                                                                                    / delivered then
                                                                  22     trigger Bcast Deliver(m);
                                                                  23     delivered      delivered [ {m};
                                                                  24     foreach pj 2 neighbours do
                                                                  25          trigger pp2pSend(M SG, m, src, myId) to pj ;
                                                                  26     end
                                                                  27 end
    Let us assume that up to f processes may fail during   the execution of the algorithm and let us assume
                                                     Esercizi
    that the occurrences(m) function simply returns the      number
                                                     Esercizio   2.3-8 deloflibro di
                                                                               occurrences
                                                                                       testo.     of  theunmessage
                                                                                               Descrivere                m in
                                                                                                              algoritmo che,  datothe
                                                                                                                                   un
                                                     insieme S di n numeri interi e un intero x, determini se esistono due elementi a
    set pending.                                     e b in S tali che a + b = x. In particolare:
    Assess the truthfulness of every statement and provide1.aScrivere
                                                              motivation       for your
                                                                      lo pseudo-codice      answer:
                                                                                       dell’algoritmo
             If process A starts the Broadcast of a message m and up to f=2 processes may fail1by crash, then every
     1                                                                                                                                        T        F
             correct process eventually delivers the message m.
             If process A starts the Broadcast of a message m and up to f=1 processes may be Byzantine faulty then
     2                                                                                                                                        T        F
             every correct process eventually delivers the message m.
             If process G starts the Broadcast of a message m and up to f=0 processes may fail by crash, then every
     3                                                                                                                                        T        F
             correct process eventually delivers the message m.
             If process D starts the Broadcast of a message m and up to f=0 processes may fail by crash, then
     4                                                                                                                                        T        F
             process H eventually delivers the message m.
             If process D starts the Broadcast of a message m and up to f=1 processes may be Byzantine faulty,
     5                                                                                                                                        T        F
             then process H eventually delivers the message m.

## Page 3 — Ex5: Let us consider a distributed system composed of n processes partitioned in three dis
    Ex5: Let us consider a distributed system composed of n processes partitioned in three disjoint groups
    namely publishers P = {p1, p2, … px}, subscribers S = {s1, s2, … sy} and brokers B = {b1, b2, …
    bz}. Each process is identified by a unique integer identifier and can communicate with other
    processes by exchanging messages using perfect point-to-point links. In particular,
       • publishers can send only messages to brokers,
       • brokers can communicate with other brokers and can send messages to subscribers,
       • subscribers can communicate only with brokers.
    Assuming that any process may fail by crash, write the pseudo-code of a distributed algorithm
    implementing the following specification
    Module:
                  Name: Topic-based Publish-Subscribe
    Events:       Indication: <Notify | e, t >: Notify a subscriber s for a new event on topic t
                  Request: <Publish | e, t>: Requests to publish an event e on a topic t
                  Request: <Subscribe | t>: Requests to update the subscription by adding the topic t
                  Request: <Unsubscribe | t>: Requests to update the subscription by removing the topic t
    Properties:
                  No Creation: If a subscriber s notifies an event e on a topic t at time t, then e has been previously
                  published by a publisher p and t has been in the subscription of s at some time t’ < t
                  No Duplication: no event is notified more than once
                  Subscription Validity: If a correct subscriber s subscribes permanently a topic t at time t (i.e., t
                  is never unsubscribed after time t) then s will eventually notify events published on topic t after
                  time t.
                  Unsubscription Validity: If a correct subscriber s unsubscribes permanently a topic t at time t
                  (i.e., t is never subscribed again after time t) then s will eventually stop notifying events published
                  on topic t.
                  FIFO Ordering: If a publisher p publishes e before e’ on the same topic t, then every subscriber
                  s that notifies both e and e’ will notify e before e’.
    According to the Italian law 675 of the 31/12/96, I authorize the instructor of the course to publish on the
    web site of the course results of the exams.
    Signature: _________________________
