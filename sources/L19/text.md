## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 19: BROADCAST IN PRESENCE OF BYZANTIN E
    PROCESSES

## Page 2 — Recap on Byzantine processes
    Recap on Byzantine processes
    Byzantine processes may
    1. deviate arbitrarily from the instructions that an algorithm assigns to them
      ◦ creating fake messages
      ◦ dropping messages
      ◦ delay the deliveries
      ◦ altering the content of messages
      ◦ …
    2. act as if they were deliberately preventing the algorithm from reaching its goals

## Page 3 — Basic step to fight Byzantine
    Basic step to fight Byzantine
    processes
            Using cryptographic mechanisms to implement the authenticated perfect
            links abstraction
    … But, cryptography alone does not allow to tolerate Byzantine processes
     ◦ Considering an arbitrary-faulty sender, asking him/her to digitally sign every broadcast
       message does not help at all (it may simply sign the two different messages)
*[embedded images: img-003-000.png (170x170)]*

## Page 4 — Correct and faulty state
    Correct and faulty state
    As in the crash failure model, we distinguish between faulty and correct
    processes
    NOTE: a Byzantine process may act arbitrarily, and no mechanism can guarantee
    anything that relates to its actions.
    We do not define any “uniform” variants of primitives in the Byzantine failure
    model.
*[embedded images: img-004-001.png (52x71), img-004-002.png (52x71)]*

## Page 5 — Authenticated Perfect Link
    Authenticated Perfect Link
                                 Send (msg)      Deliver(msg)
                                 Authenticated Perfect Link
                                    Same as Perfect
                                    point-to-point links

## Page 6 — Byzantine consistent broadcast
    Byzantine consistent broadcast
    specification
                               The specification refers to
                               a single broadcast event!
                             Broadcast (msg) Deliver(msg)
                                 Byzantine Consistent
                                      Broadcast
*[embedded images: img-006-003.png (169x140)]*

## Page 7 — Byzantine consistent broadcast
    Byzantine consistent broadcast
    implementation
                                              Broadcast (msg) Deliver(msg)
                                                  Byzantine Consistent
                                                       Broadcast
                                               Send (msg)      Deliver(msg)
                                               Authenticated Perfect Link
                  Correctness is ensured if
                           N>3f
*[embedded images: img-007-004.png (103x65), img-007-005.png (103x65)]*

## Page 8 — Byzantine consistent broadcast
    Byzantine consistent broadcast
    example
             m
                 <echo, m>
                  <echo, m>

## Page 9 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct sender)
                  sentechos1=T                          echos1= [m, ⏊, m, ⏊]    echos1= [m, ⏊, m, m]
                                  echos1[m, ⏊, ⏊, ⏊]                            delivered1=t
                             sentechos3=T                                          echos3= [m, ⏊, m, m]
                                                                                   delivered3=t
                          sentechos4=T                                         echos4= [m, ⏊, m, m]
    echos[⏊, ⏊, ⏊, ⏊]                                                          delivered4=t
    Sentechos= F
    Delivered = F

## Page 10 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct sender)
                  sentechos1=T                          echos1= [m, ⏊, m, ⏊]    echos1= [m, ⏊, m, m]
                                  echos1[m, ⏊, ⏊, ⏊]                            delivered1=t
                             sentechos3=T                                          echos3= [m, ⏊, m, m]
                                                                                   delivered3=t
                          sentechos4=T                                         echos4= [m, m1, m, m]
    echos[⏊, ⏊, ⏊, ⏊]                              echos4= [m,m1, m, ⏊]        delivered4=t
    Sentechos= F
    Delivered = F

## Page 11 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
                   sentechos1=T                          echos1= [m, ⏊, m, ⏊]    echos1= [m, ⏊, m, m]
                                    echos1[m, ⏊, ⏊, ⏊]                           delivered1=t
                         m2
                                                                        m2             echos2= [m2, m2, m1, m1]
                                           m2
                              m1                                       echos2= [⏊, m2, m1, m1]
                    m1                                                                            echos3= [m1, m2, m1, m1]
                                     m1                                          m1      m1
                              sentechos3=T
                                                                             echos3= [⏊, m2, m1, m1]
                                      m1
                                                                             m1 m1
                          sentechos4=T                                          echos4= [m1, m2, m1, m1]
    echos[⏊, ⏊, ⏊, ⏊]                           echos4[⏊, ⏊,m1, m1]
                                                                                delivered4=t
    Sentechos= F
                                   echos4[⏊, ⏊, ⏊, m1]       echos4[⏊, m2, m1, m1]
    Delivered = F

## Page 12 — Byzantine Reliable Broadcast
    Byzantine Reliable Broadcast
    specification
                                The specification refers to
                                a single broadcast event!
                              Broadcast (msg) Deliver(msg)
                                   Byzantine Reliable
                                       Broadcast
*[embedded images: img-012-006.png (169x140)]*

## Page 13 — Byzantine Reliable Broadcast
    Byzantine Reliable Broadcast
    implementation

## Page 14 — Byzantine Reliable Broadcast
    Byzantine Reliable Broadcast
    example

## Page 15 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct sender)
         Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (correct sender)
                   sentechos1=T                         echos1= [m, ⏊, m, ⏊]     echos1= [m, ⏊, m, m]
                                        echos1[m, ⏊, ⏊, ⏊]                       sentready1=t
                                                                                                        ready1= [m, ⏊, m, m]
                                  sentechos3=T                     echos3= [m, ⏊, m, m]       ready3= [m, ⏊, m, m]
                                                                   sentready3=t
    echos[⏊, ⏊, ⏊, ⏊]
    ready[⏊, ⏊, ⏊, ⏊]          sentechos4=T                 echos4= [m, ⏊, m, m]                    ready4= [m, ⏊, m, m]
    Sentechos= F
                                                            sentready4 =t
    Sentready=f
    Delivered = F

## Page 16 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
                   sentechos1=T
                        m2
                                                                             ready2= [⏊, ⏊, m1, m1]
                                        m2
                                          echos2= [m2, m2, m1, m1]                            ready2= [⏊, m1, m1, m1]
                             m1                                            ready3= [⏊, ⏊, m1, m1]
                                        echos3= [m1, m2, m1, m1]                                  ready3= [⏊, m1, m1, m1]
                                                                        ready4= [⏊, ⏊, m1, m1]
                          m1
                                                          m1
                sentechos4=T                                                               ready4= [⏊,m1, m1, m1]
    echos[⏊, ⏊, ⏊, ⏊]                      echos4= [m1, m2, m1, m1]
    Sentechos= F
    Delivered = F

## Page 17 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
                   sentechos1=T
                        m2
                                                                             ready2= [⏊, ⏊, ⏊, m1]
                                        m2
                                          echos2= [m2, m2, m1, m1]
                             m1                                            ready3= [⏊, ⏊, ⏊, m1]
                                        echos3= [m3, m2, m1, m1]
                                                                        ready4= [⏊, ⏊, ⏊, m1]
                          m1
                                                          m1
                sentechos4=T
    echos[⏊, ⏊, ⏊, ⏊]                      echos4= [m1, m2, m1, m1]
    Sentechos= F
    Delivered = F

## Page 18 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
                   sentechos1=T
                        m2                                                                m2
                                                                             ready2= [⏊, ⏊, ⏊, m1]
                                        m2
                                          echos2= [m2, m2, m1, m1]                       ready2= [m2, ⏊, ⏊, m1]
                             m1                                            ready3= [⏊, ⏊, ⏊, m1]
                                        echos3= [m3, m2, m1, m1]
                                                                        ready4= [⏊, ⏊, ⏊, m1]
                          m1
                                                          m1
                sentechos4=T
    echos[⏊, ⏊, ⏊, ⏊]                      echos4= [m1, m2, m1, m1]
    Sentechos= F
    Delivered = F

## Page 19 — Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
        Assumption for Correctness: N > 3f -> f=1, N=4 with p1 acting as sender (faulty sender)
                   sentechos1=T
                        m2                                                              m1
                                                                                                          ready2= [m1, m1, ⏊
                                                                             ready2= [⏊, ⏊, ⏊, m1]
                                        m2
                                          echos2= [m2, m2, m1, m1]                           ready2= [m1, ⏊, ⏊, m1]
                             m1                                            ready3= [⏊, ⏊, ⏊, m1]
                                        echos3= [m3, m2, m1, m1]
                                                                                                  ready3= [⏊, m1, ⏊, m1]
                                                                        ready4= [⏊, ⏊, ⏊, m1]
                          m1
                                                          m1
                sentechos4=T
    echos[⏊, ⏊, ⏊, ⏊]                                                              ready4= [⏊, m1, ⏊, m1]
                                           echos4= [m1, m2, m1, m1]
    Sentechos= F
                                                                                             ready4= [⏊, m1, m1, m1]
    Delivered = F

## Page 20 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 2 – Section 2.4.6
     ◦ Chapter 3 – Section 3.10 (except 3.10.4), Section 3.11
