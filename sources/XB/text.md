## Page 1 — Dependable Distributed Systems (9 CFU)
                                   Dependable Distributed Systems (9 CFU)
                                                 29/01/2025
                                                  Exam B
    Family Name_______________________Name___________________Student ID_____________
    Ex1: Provide the specification of the eventual leader election primitive, describe its implementation
    discussing in detail the system model.
    Ex2: Let us consider the following execution history
                                      m2                  m3                 m4
                                                                  m4
               p1
                                           m1                           m2        m3    m4
                                                                                                                     Broadcast
               p2
                                                     m5
                     m1                      m5
               p3                                                                                                    Deliver
                                    m2                                    m3      m4
                              m2                m3
               p4
    Assess the truthfulness of every statement and provide a motivation for your answer:
     1    The proposed run satisfies the Best Effort Broadcast specification                                                     T   F
     2    The strongest specification satisfied by the proposed run is Uniform Reliable Broadcast                                T   F
          If p3 does not deliver m5, then the resulting run satisfies the Uniform Reliable Broadcast
     3                                                                                                                           T   F
          specification
          If p2 does not deliver m1, then the resulting run satisfies the Uniform Reliable Broadcast
     4                                                                                                                           T   F
          specification
     5    If p3 does not crash, then the resulting run satisfies the Best Effort Broadcast specification                         T   F
     6    The run satisfies TO(NUA, WNUTO)                                                                                       T   F
     7    The run satisfies the FIFO Broadcast specification                                                                     T   F
     8    Let us assume p3 does not deliver m5, then the resulting run satisfies TO(UA, WUTO)                                    T   F
     9    Let us assume p3 does not crashes, then the resulting run satisfies TO(NUA, WNUTO)                                     T   F
     10   If p2 does not deliver m2 and m3, then the resulting run satisfies TO(NUA, WUTO)                                       T   F
    Ex3: Let us consider the following execution history
                               write(x)                        write(a)                         write(b)
                       P1
                                                                                  read1()                  read5()
                       P2
                                          read2()                      read3()
                       P3
                                                               read4()                       read6()
                       P4

## Page 2 — Assuming that the initial value stored in the register is 0, assess the truthfulness of ev
    Assuming that the initial value stored in the register is 0, assess the truthfulness of every statement and provide
    a motivation for your answer:
     1    If the proposed run refers to a regular register, then 0 is a valid value for read1                                      T   F
     2    If the proposed run refers to a regular register, then 0 is not a valid value for read2                                  T   F
     3    If the proposed run refers to a regular register, then a is a valid value for read4                                      T   F
     4    If the proposed run refers to a regular register, then x can be returned only by read2                                   T   F
     5    If the proposed run refers to a regular register, then read5 may return only b                                           T   F
     6    If the proposed run refers to an atomic register, then read5 and read6 must return the same value                        T   F
     7    If the proposed run refers to an atomic register, then read5 returns b if and only if read1 returns b                    T   F
          If the proposed run refers to an atomic register, then read1 and read2 must always return different
     8                                                                                                                             T   F
          values
     9    If the proposed run refers to an atomic register and read1 returns b, then read6 necessarily returned b                  T   F
          If the proposed run refers to an atomic register and read2 returned a then read4 can return only the
     10                                                                                                                            T   F
          value a
                                      SDAC - Esercizi sull’ordinamento
    Ex4: Let us consider the following algorithm implementing a publish-subscribe communication
                                              Marzo 2024
    primitive
                              Algorithm 1:
                              Algorithm 1: Publisher
                                           Publisher code
                                                     code
                              1
                              1    Init
                                   Init
                              2
                              2    brokers[]
                                   brokers[]  get brokers();
                                              get brokers(); /*
                                                             /* array
                                                                array of
                                                                       of length |T || where
                                                                          length |T    where in
                                                                                             in the   i-th entry
                                                                                                  the i-th entry the
                                                                                                                 the
                                      publisher stores
                                      publisher stores the
                                                         the set
                                                              set of
                                                                  of brokers
                                                                      brokers managing    topic ttii
                                                                              managing topic                         */
                                                                                                                    */
                              3
                              3 upon event
                                upon           publish(eii,, ttii))
                                       event publish(e
                              4
                              4 foreach      2 broker[t
                                foreach bbjj 2 broker[tii]] dodo
                              5
                              5               pp2pSend(P U
                                    trigger pp2pSend(P
                                    trigger                    U BLISH,
                                                                   BLISH, eeii,, ttii)) to
                                                                                        to bbjj ;;
                              6 end
                              6 end
                              Algorithm 2:
                              Algorithm 2: Subscriber
                                           Subscriber code
                                                      code
                              1
                              1 Init
                                Init
                              2
                              2 brokers[]
                                brokers[]   get brokers();
                                            get   brokers(); /*/* array
                                                                   array of of length
                                                                               length |T |T || where
                                                                                               where in
                                                                                                      in the   i-th entry
                                                                                                          the i-th  entry the
                                                                                                                          the
                                   subscriber stores
                                   subscriber     stores the the set
                                                                 set of of brokers
                                                                            brokers managing       topic ttii
                                                                                       managing topic                         */
                                                                                                                             */
                              3 my subscription
                              3 my  subscription        get my
                                                        get  my initial
                                                                initial subscription();
                                                                         subscription(); /*
                                                                                          /* set
                                                                                               set of
                                                                                                   of topics
                                                                                                       topics                 */
                                                                                                                             */
                                notif ied[]
                              4 notif ied[]      |T |
                                             [;]|T | ;; /*
                                                        /* array
                                                            array of
                                                                   of length
                                                                        length |T|T || where
                                                                                       where in in the  i-th entry
                                                                                                   the i-th   entry the
                                                                                                                     the
                              4              [;]
                                   subscriber stores
                                   subscriber     stores the the set
                                                                 set of of notified
                                                                            notified events
                                                                                        events for     topic ttii
                                                                                                  for topic                   */
                                                                                                                             */
                              5
                              5 upon event
                                upon           subscribe(tii))
                                       event subscribe(t
                              6
                              6 my subscription
                                my  subscription      my subscription
                                                      my                 [ {t
                                                            subscription [ {tii};
                                                                                };
                              7 foreach
                              7              2 brokers[t
                                foreach bbjj 2 brokers[tii]] do
                                                             do
                              8
                              8               pp2pSend(SU BSCRIBE,
                                    trigger pp2pSend(SU
                                    trigger                    BSCRIBE, ssii,, ttii)) to
                                                                                      to bbjj ;;
                              9 end
                              9 end
                             10
                             10 upon event
                                upon             unsubscribe(tii))
                                         event unsubscribe(t
                             11
                             11
                                my subscription
                                my   subscription             subscription \\ {t
                                                       my subscription
                                                       my                        {tii};
                                                                                      };
                             12
                             12
                                foreach    b  2  brokers[tii]] do
                                foreach bjj 2 brokers[t        do
                             13
                             13
                                                pp2pSend(U N
                                      trigger pp2pSend(U
                                     trigger                  N SUSU BSCRIBE,
                                                                      BSCRIBE, ssii,, ttii)) to  to bbjj ;;
                             14
                             14
                                end
                                end
                             15 upon event pp2pDeliver(N OT IF Y, ej , tj )
                             15 upon event pp2pDeliver(N OT IF Y, ej             , tj )
                             16 if tj 2 my subscription AND ej 2
                             16 if tj  2 my subscription AND ej 2          // notif
                                                                              notif ied[t
                                                                                     ied[tjj ]] then
                                                                                                then
                             17
                             17
                                                NOTIFY(ejj ,, ttjj );
                                      trigger NOTIFY(e
                                     trigger                       );
                             18
                             18
                                      notif ied
                                     notif ied     notif ied   [   {he , t  i};
                                                   notif ied [ {hejj , tjj i};
                             19 end
                             19 end
                               Algorithm 3: Broker code
                              1 Init
                              2 subscription[]  [;]|T | ; /* array of length |T | where in the i-th entry the
                                   broker stores the set of subscribers for topic ti                          */
                              3 topic to manage    get topic to manage(); /* set of topics that the current
                                   broker must manage                    11                                   */
                              4 upon event pp2pDeliver(P U BLISH, ej , tj )
                              5 if tj 2 topic to manage then
                               6     foreach sk 2 subscription[tj ] do
                              7          trigger pp2pSend(N OT IF Y, ej , tj ) to sk ;
                              8      end
                              9 end
                             10    upon event pp2pDeliver(SU BSCRIBE, sj , tj )
                             11    subscription[tj ] subscription[tj ] [ {sj };
                             12    upon event pp2pDeliver(U N SU BSCRIBE, sj , tj );
                             13    subscription[tj ] subscription[tj ] \ {sj };
                             Esercizi
                             Esercizio 2.3-8 del libro di testo. Descrivere un algoritmo che, dato un
                             insieme S di n numeri interi e un intero x, determini se esistono due elementi a
                             e b in S tali che a + b = x. In particolare:

## Page 3 — Let us assume that
    Let us assume that
        1. the underlying communication system is synchronous and that every message sent over perfect point
             to point link takes at most d time units to be delivered,
        2. for each topic ti, there exists at least 3 brokers managing it,
    assess the truthfulness of every statement and provide a motivation for your answer:
          If subscriptions are not modified and there are no failures in the system, then every event e published
     1                                                                                                                    T   F
          on a topic tj will be eventually notified to all subscribers subscribed to tj
          If subscriptions are not modified and there is at most one failure in the system, then any pair of
     2    subscribers si and sj both subscribed to the same topic tk will deliver the same set of events published        T   F
          on tk
          If subscriptions are not modified and there are no failures in the system, if a subscriber si notifies an
     3    event e before than an event e’ (both published on a topic tk), then any other subscriber having tk in its      T   F
          subscription will notify e before than e’
          Every event published on a topic tk at time t by a correct publisher will be eventually notified to every
     4                                                                                                                    T   F
          subscriber having tk in its subscription at time t
          If up to 2 broker may fail, if a subscriber si unsubscribe a topic tk at time t, it will not notify any event
     5                                                                                                                    T   F
          for topic tk after time t
    Ex5: Let us consider a distributed system composed of n processes p1, p2, …, pn partitioned in two
    disjoint sets acting as clients and replicas. Each process is identified by a unique integer identifier and
    can communicate with other processes by exchanging messages. Processes collaborate to implement
    a replication protocol emulating a linearizable set object.
    Let us recall that a set object is a shared object characterized by the following operations (sequential
    specification):
        • Add(v): it stores the value v in the set. If v is already in the set, it does not take any action.
        • Remove(v): it removes v from the se. If v is not in the set, it does not take any action.
        • Get(): it returns the current content of the set (i.e., the set of values inserted and not yet
            removed).
    Assuming that:
        1. process may fail by crash
        2. every pair of process can communicate exchanging messages over perfect point-to-point links
        3. all processes have access to a perfect failure detector
        4. replicas have access to a uniform reliable broadcast primitive,
    write the pseudocode of the distributed algorithm implementing the linearizable set.
    According to the Italian law 675 of the 31/12/96, I authorize the instructor of the course to publish on the
    web site of the course results of the exams.
    Signature: _________________________
