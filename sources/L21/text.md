## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 21: CONSEN SUS IN PRESEN CE OF BYZANTINE
    PROCESSES

## Page 2 — Byzantine Tolerant Consensus
    Byzantine Tolerant Consensus
    Ideally, we would like to obtain the same properties we get in the crash prone environment
     ◦ Termination: Every correct process eventually decides some value
     ◦ Validity: If a process decides v, then v was proposed by some process
     ◦ Integrity: No process decides twice
     ◦ Agreement: No two correct processes decide differently
    However…
     ◦ We cannot require anything from Byzantine
     ◦ The validity property must be adapted as Byzantine processes may invent values or claim to have
       proposed different values
    Thus…
     ◦ We restrict the specification only to correct processes
     ◦ We define two different versions of validity (weak and strong)

## Page 3 — Weak Byzantine Consensus
    Weak Byzantine Consensus
    Specification
          NOTE: Weak Validity allows to decide an arbitrary
          value if some process is Byzantine.
*[embedded images: img-003-000.png (225x225)]*

## Page 4 — Strong Byzantine Consensus
    Strong Byzantine Consensus

## Page 5 — The Byzantine Generals Problem
    The Byzantine Generals Problem
    Abstract the consensus problem in
    presence of Byzantine processes                       General 4
     ◦ several divisions of the Byzantine army are                    Army 4
       camped outside of an enemy city
                                                     General 1                 General 3
     ◦ generals at the head of each division can
       communicate by messengers
     ◦ observing the enemy each general can          Army 1                    Army 3
       propose to attack or retreat
     ◦ some generals are traitors                       General 2
     ◦ the army wins only if all loyal generals                       Army 2
       attack or retreat

## Page 6 — An Intuitive Algorithm
     An Intuitive Algorithm
    1.       Each general starts with its own value v(i)
    2.       v(i) must be communicated by the i-th general to others
    3.       Each general uses some method for combining the values v(1)..... v(n) into a single plan of
             action, where n is the number of generals
         ◦      We need to define a function f(valuesi)
                                                 General 4    values4= v1 v2 v3 v4
                                                             v4
                                    General 1                       General 3
     values1= v1 v2 v3 v4                                               v3      values3= v1 v2 v3 v4
                                           v1
                                                             v2
                                                General 2
                                                              values2= v1 v2 v3 v4

## Page 7 — The Byzantine Generals Problem
    The Byzantine Generals Problem
    Goal: f(valuesi) must be defined in a way that:
                                                                          What does it mean
                                                                            “bad plan”?
      A. all loyal generals decide upon the same plan of action
      B. a small number of traitors cannot cause the loyal generals to adopt a bad plan
*[embedded images: img-007-001.png (330x140), img-007-002.png (330x140), img-007-003.png (230x89), img-007-004.png (230x89)]*

## Page 8 — An Intuitive Algorithm
    An Intuitive Algorithm
    OBSERVATIONS
    ◦ Condition A is achieved by having all generals use the same method for combining the
      information
      ◦ f(valuesi) must be deterministic
    ◦ Condition B is achieved by using a robust method
      ◦ E.g., if the only decision to be made is whether to attack or retreat, then v(i) can be General i's
        opinion of which option is best, and the final decision can be based upon a majority vote among
        them.

## Page 9 — The Byzantine Generals Problem
    The Byzantine Generals Problem
    Each general i sends its opinion represented by the value v(i) to all
    Rephrasing the goal:
      1. Every loyal general must obtain the same information v(1),...,v(n)
      2. If the i-th general is loyal, then the value that he sends must be used by every loyal
        general as the value of v(i)
    Therefore 1. can be rephrased:
      1. Any two loyal generals use the same value of v(i)

## Page 10 — The Byzantine Generals Problem
                  The Byzantine Generals Problem
                  Both conditions 1 and 2 are expressed on the single value sent by the i-th
                  general. Therefore, we can restrict the problem to how a general communicate
                  its value to loyal generals.
                  Byzantine Generals Problem: a commanding general must send his order to n-1
                  lieutenant generals such that:
                     ◦ All loyal lieutenants obey the same order (IC1)
    Interactive
                   ◦ If the commanding general is loyal, then every loyal general obeys the order he
    Consistency      sends (IC2)
                   ◦ The order is “Use v(i) as my value”.

## Page 11 — The Byzantine Generals Problem
    The Byzantine Generals Problem
    Impossibility result: if the generals can send only plain text messages no solution
    will work unless more than two-thirds of the generals are loyal.
                                     Commander
                   attack !                            attack !
                 Lieutenant 1                            Lieutenant 2
                                he said “retreat”

## Page 12 — The Byzantine Generals Problem
    The Byzantine Generals Problem
    Impossibility result: if the generals can send only plain text messages no solution
    will work unless more than two-thirds of the generals are loyal.
                                     Commander
                   attack !                             retreat
                 Lieutenant 1                            Lieutenant 2
                                he said “retreat”

## Page 13 — The Byzantine Generals Problem
    The Byzantine Generals Problem
    This abstract problem captures many of the issues we face if we want to
    implement a RSM in a byzantine failure model:
     ◦ How can correct replicas agree on a common order for client requests ?
     ◦ How can correct replicas decide what is the correct answer to a client request ?
     ◦ How can correct replicas maintain their state consistent ?

## Page 14 — Byzantine reliable consensus
    Byzantine reliable consensus
      System model:
      • Up to f processes can be Byzantine
      • N ≥ 3f + 1
      • The “Oral Message” communication model is assumed
        • Every Message that is sent is delivered correctly
        • Message source is known to the receiver
        • Message omissions can be detected
      The default decision for Lieutenants is RETREAT

## Page 15 — Implementing the ”Oral Message”
    Implementing the ”Oral Message”
    communication abstraction
    We define inductively a set of protocols OM(f):
    OM(0)
      1. The commander sends his value to every lieutenant.
      2. Each lieutenant uses the value he receives from the commander, or uses the value RETREAT
         (i.e., ⏊ ) if he receives no value.
                                             Commander
                                                    v4
                              Lieutenant 1                    Lieutenant 3
                                                                  value3= v4
                 value1= v4
                                     Lieutenant 2
                                                     value2= v4
*[embedded images: img-015-005.png (83x67), img-015-006.png (83x67)]*

## Page 16 — Byzantine reliable consensus
    Byzantine reliable consensus
    We define inductively a set of protocols OM(f):
    OM(f) with f>0
      1. The commander sends his value to every lieutenant.
      2. For each i, let vi be the value Lieutenant i receives from the commander, or else be
        RETREAT if he receives no value:
         ◦ Lieutenant i acts as the commander in algorithm OM(f - 1) to send the value vi to each of the N - 2 other
           lieutenants.
      3. For each i and j (j≠i), let vj be the value Lieutenant i received from Lieutenant j in step
        (2), or else RETREAT if he received no value:
         ◦ Lieutenant i uses the value majority (vl, ..., vN-1 ).

## Page 17 — Implementing the ”Oral Message”
        Implementing the ”Oral Message”
        communication abstraction
        OM(1)
                      Commander                                            Commander
                                v4                                                      v4
      Lieutenant 1                      Lieutenant 3    Lieutenant 1                              Lieutenant 3
                                                                                             vx
                                                                      v4
                                     value3= v4
    value1= v4                                         v4   v4   vx                v4
                 Lieutenant 2                                    Lieutenant 2
                        value2= v4                                            v4   v4   ⏊
                           STEP 1                                                    STEP 2
                                                                           Each Lieutenant starts OM(0)
*[embedded images: img-017-007.png (83x67), img-017-008.png (83x67), img-017-009.png (83x67), img-017-010.png (83x67)]*

## Page 18 — Implementing the ”Oral Message”
              Implementing the ”Oral Message”
              communication abstraction
              OM(1)
                         Commander                                                             Commander
                                    v4                                                                    v4
     Lieutenant 1                             Lieutenant 3                   Lieutenant 1                           Lieutenant 3
                                         vx                                                                    vx
                    v4                                                                    v4
                                                             Majority ( v4     v4    vx   )
    v4   v4    vx              v4                                                                    v4
               Lieutenant 2                                                     v4   Lieutenant 2
                                                                                Majority (      v4   v4   ⏊    )     v4
                          v4   v4   ⏊
                                STEP 2                                                                STEP 3
              Each Lieutenant starts OM(0)
*[embedded images: img-018-011.png (83x67), img-018-012.png (83x67), img-018-013.png (83x67), img-018-014.png (83x67)]*

## Page 19 — Implementing the ”Oral Message”
        Implementing the ”Oral Message”
        communication abstraction
        OM(1)
                      Commander                                                 Commander
                                     va                                                    v4
      Lieutenant 1         va   vb           Lieutenant 3    Lieutenant 1                             Lieutenant 3
                                                                                                 va
                                                                           va
                                          value3= va
    value1= va                                              va   vb   va              vb
                 Lieutenant 2                                         Lieutenant 2
                        value2= vb                                               va   vb    va
                           STEP 1                                                      STEP 2
*[embedded images: img-019-015.png (83x68), img-019-016.png (83x68), img-019-017.png (83x68), img-019-018.png (83x68)]*

## Page 20 — Implementing the ”Oral Message”
                Implementing the ”Oral Message”
                communication abstraction
                OM(1)
                          Commander                                                                    Commander
         Lieutenant 1                               Lieutenant 3                     Lieutenant 1                           Lieutenant 3
                                          va                                                                           vx
                     va                                                                           v4
                                                                                                                  Majority ( va     vb     va   )
                                               va     vb   va      Majority (   va     vb    va   )
    va     vb   va              vb                                                                           v4
                Lieutenant 2                                                                 Lieutenant 2
                                                                                                                                     va
                                                                                        va
                                                                                        Majority (      va   vb   va   )     va
                           va   vb   va
                                 STEP 2                                                                       STEP 3
*[embedded images: img-020-019.png (83x68), img-020-020.png (83x68), img-020-021.png (83x68), img-020-022.png (83x68)]*

## Page 21 — Byzantine reliable consensus
    Byzantine reliable consensus
    Strongly inefficient algorithm
      ◦ Recursion creates a large number of messages
    The complexity lies in the fact that a Byzantine process can easily change the
    content of messages
    What happens if we use message authentication codes ?
      ◦ A solution for 3 processes exists !

## Page 22 — Byzantine reliable consensus
     Byzantine reliable consensus
    The commander signs and sends his value (v:0) to every lieutenant.
    For each i:
      ◦ If Lieutenant i receives a message of the form v:0 from the commander and he has not
        yet received any order, then
         ◦ Vi={v}
         ◦ Sends message v:0:i to every other lieutenant
      ◦ If Lieutenant i receives a message of the form v:0:jl:...:Jk and v is not in Vi then
         ◦ adds v to Vi;
         ◦ if k<f sends the message v:0:jl:...:jk:i to every lieutenant other than jl ..... jk
    For each i: when Lieutenant i receives no more messages, he obeys the order
    choice(Vi).

## Page 23 — References
    References
    Leslie Lamport, Robert Shostak, and Marshall Pease “The Byzantine Generals
    Problem ” in ACM TOPLAS 1982
    Available at https://www.microsoft.com/en-us/research/wp-
    content/uploads/2016/12/The-Byzantine-Generals-Problem.pdf
