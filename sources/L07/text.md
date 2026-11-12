## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 7A: FAILURE DE TECTION

## Page 2 — Recap on Timing Assumptions
    Recap on Timing Assumptions
    Synchronous
    ◦ timing assumptions are explicit on
      ◦ Upper bounds on process execution time
      ◦ Upper bounds on communication time
      ◦ Existence of a common global clock
    Asynchronous
    ◦ there are no timing assumptions
    Partial synchrony
    ◦ requires abstract timing assumptions (after an unknown time t the system
      becomes synchronous)

## Page 3 — Recap on Timing Assumptions
    Recap on Timing Assumptions
    NOTE
    ◦ manipulating time inside a protocol/algorithm is complex and the correctness proof may
      become very involved and sometimes prone to errors
                                                                       Put assumptions in the
                                                                      system model (including
                                            Explicit
                                                                      links and processes) and
                                                                        manage them directly
     Time management
                                                                         Create a separate
                                                                         abstractions that
                                            Implicit
                                                                        encapsulates timing
                                                                           assumptions
*[embedded images: img-003-000.png (248x128), img-003-001.png (248x128), img-003-002.png (103x76), img-003-003.png (103x76), img-003-004.png (248x127), img-003-005.png (248x127), img-003-008.png (248x127), img-003-009.png (248x127), img-003-010.png (103x76), img-003-011.png (103x76), img-003-012.png (248x128), img-003-013.png (248x128), img-003-016.png (248x128), img-003-017.png (248x128)]*

## Page 4 — Failure Detector Abstraction
      Failure Detector Abstraction
    A Failure Detector is an oracle providing information about the failure state of a
    process
     ◦ it is a software module to be used together with process and link abstractions
     ◦ It encapsulates timing assumptions of either partially synchronous or fully synchronous
       system
       ◦ Stronger are the timing assumption, more accurate the information provided by a failure detector will be
    A failure detector is generally described by two properties:
     ◦ Accuracy (informally is the ability to avoid mistakes in the detection)
     ◦ Completeness (informally is ability to detect all failures)

## Page 5 — Failure Detectors Classification
           Failure Detectors Classification
    Correct
    processes are       Strong
                                                         Q                           P
                                 ACCURACY
    never suspected
                                                (Quasi-perfect Failure   (Perfect Failure Detector)
                                                     Detector)
                                                         W                           S
    Some correct                               (Weak Failure Detector)   (Strong Failure Detector)
    process is never    Weak
    suspected
                                                                 COMPLETENESS
                                        Weak                                                 Strong
             Eventually every process                                                    Eventually every process
             that crashes is permanently                                                 that crashes is permanently
             suspected by some correct                                                   suspected by every correct
             process                                                                     process

## Page 6 — Failure Detectors Classification
    Failure Detectors Classification
    OBSERVATION
    ◦ W guarantees that there is at least one correct process that is never suspected.
    ◦ Practically speaking, this could be difficult to achieve and thus it is worth to consider
      accuracy properties to hold eventually
    EVENTUAL STRONG ACCURACY
    ◦ There is a time after which correct processes are not suspected
    EVENTUAL WEAK ACCURACY
    ◦ There is a time after which some correct process in not suspected

## Page 7 — Failure Detectors Classification
    Failure Detectors Classification
        Strong                             ♢Q                          ♢P
                 EVENTUAL
                                   (Quasi-perfect Failure   (Eventually Perfect Failure
                                        Detector)                   Detector)
                 ACCURACY
                                           ♢W                          ♢S
         Weak                  (Weak Failure Detector)      (Strong Failure Detector)
                                            Q                           P
                 ACCURACY
        Strong                     (Quasi-perfect Failure   (Perfect Failure Detector)
                                        Detector)
                                            W                           S
                               (Weak Failure Detector)      (Strong Failure Detector)
        Weak
                                                    COMPLETENESS
                            Weak                                                 Strong

## Page 8 — Perfect Failure detectors (P)
    Perfect Failure detectors (P)
    System model
     ◦ synchronous system
     ◦ crash failures
    Using its own clock and the bounds of the synchrony model, a process can infer if
    another process has crashed

## Page 9 — Perfect failure detectors (P)
    Perfect failure detectors (P)
    Specification
                                          Crash (pi)
                                    Perfect FD
                                        P

## Page 10 — Perfect failure detectors (P)
    Perfect failure detectors (P)
    Implementation
                                              Crash (pi)
                                        Perfect FD
                                            P
                             pp2pSend (msg) pp2pDeliver(msg)
                                Perfect Point-to-point Link

## Page 11 — Correctness
    Correctness
    ➢ To prove the correctness, we must prove that both Strong Completeness and
    Strong Accuracy are satisfied
    ➢ What if links are fair loss?
    ➢ What if we select a timeout too long?
    ➢What if we select a timeout too short?

## Page 12 — Eventually perfect failure
    Eventually perfect failure
    detectors (P)
    System model
     ◦ partial synchrony
     ◦ Crash failures
     ◦ Perfect point-to-point links
    Crashes can be accurately detected only after a (unknown) time t
     ◦ Before time t the systems behaves as an asynchronous one
     ◦ The failure detector may make mistake before time t considering correct processes as
       crashed.
     ◦ The notion of detection becomes suspicious

## Page 13 — Eventually perfect failure
    Eventually perfect failure
    detectors (P) Specification
                                   Suspect(pi) Restore (pi)
                                    Eventually Perfect FD
                                             P

## Page 14 — Basic constructions rules of an eventually
    Basic constructions rules of an eventually
    perfect FD
    Use timeouts to suspect processes that did not sent expected messages
    A suspect may be wrong
     ◦ A process pi may suspect another one pj as the current timeout is too short
     P is ready to change its judgment as soon as it receives a message from pj
     ◦ In this case, the timeout value is updated
    If pj has actually crashed, pi does not change its judgment anymore

## Page 15 — Eventually perfect failure
    Eventually perfect failure
    detectors (P) Implementation
                              Suspect(pi) Restore (pi)
                               Eventually Perfect FD
                                        P
                           pp2pSend (msg) pp2pDeliver(msg)
                              Perfect Point-to-point Link

## Page 16 — Correctness
    Correctness
    Strong completeness
    ◦ If a process crashes, it will stop to send messages. Therefore the
      process will be suspected by any correct process and no process will
      revise the judgement.
    Eventual strong accuracy
    ◦ After time T the system becomes synchronous. i.e., after that time a
      message sent by a correct process p to another one q will be delivered
      within a bounded time. If p was wrongly suspected by q, then q will
      revise its suspicious.

## Page 17 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 2 – from Section 2.6.1 to Section 2.6.5
    T. Chandra, S. Toueg Unreliable Failure Detectors for Reliable Distributed Systems
     ◦ https://dl.acm.org/doi/pdf/10.1145/226643.226647

## Page 18 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 7B: LEADE R E LECTION

## Page 19 — Recap on Timing Assumptions
    Recap on Timing Assumptions
    Synchronous
    ◦ timing assumptions are explicit either on
      ◦ Bounds on process executions and communication channels, or
      ◦ Existence of a common global clock, or
      ◦ Both
    Asynchronous
    ◦ there are no timing assumptions

## Page 20 — Recap on Timing Assumptions
    Recap on Timing Assumptions
    Partial synchrony requires abstract timing assumptions (after an unknown time t the
    system becomes synchronous)
    Two choices:
     1. Put assumption on the system model (including links and processes)
     2. Create a separate abstractions that encapsulates those timing assumptions
    Note: manipulating time inside a protocol/algorithm is complex and the correctness
    proof may become very involved and sometimes prone to errors

## Page 21 — An alternative
    An alternative
    Sometimes, we may be interested in knowing one process that is alive instead of
    monitoring failures
     ◦ E.g., Need of a coordinator
    We can use a different oracle (called leader election module) that reports a
    process that is alive

## Page 22 — Leader Election Specification
    Leader Election Specification
                                            Leader (pi)
                                    Leader Election
                                          LE

## Page 23 — Leader Election Implementation
    Leader Election Implementation
                                       Leader (pi)
                               Leader Election
                                     LE
                                       Crash (pi)
                                 Perfect FD
                                     P

## Page 24 — Example
             Example
                                           suspected1 ={p3}
                 Leader(p3)   Leader(p2)   leader1 = p2
                p1
                 Leader(p3)                       Leader(p2)       suspected2 ={p3}
                                                                   leader2 = p2
                              Crash(p3)
                p2
               Leader(p3)                         Crash(p3)
                p3
    suspected= null                                     Due to the latency of the failure detector in
    leader = null                                     revealing p3’s crash, p1 and p2 have temporarily
                                                       different leaders (one correct and one faulty)

## Page 25 — Example 2
             Example 2
                                    suspected1 ={p2}    suspected1 ={p2 p3}   Leader(p1)
                 Leader(p3)         Leader1 = p3        leader1 = p1
                p1
                 Leader(p3)
                                            crash(p2)                         Crash(p3)
                p2
                Leader(p3)
                p3
    suspected= null    suspected3 ={p2}
                       leader3 = p3       crash(p2)
    leader = null

## Page 26 — Example 3
             Example 3
                              suspected1 ={p3}              suspected1 ={p2, p3}
                 Leader(p3)   Leader1 = p2     Leader(p2)   Leader1 = p1         Leader(p1)
                p1
                 Leader(p3)
                                             Crash(p3)                        Crash(p2)
                p2
                Leader(p3)
                p3
    suspected= null
    leader = null

## Page 27 — Example 4
              Example 4
                             suspected1 ={p3}
                  Leader(p3) leader1 = p2     Leader(p2)
                 p1
                                                   Crash(p3)
                  Leader(p3)   suspected2 ={p3}        Leader(p2)        suspected2 ={p1, p3}
                               leader2 = p2                              leader2 = p2
                 p2
                 Leader(p3)                           Crash(p3)     Crash(p1)
                  p3
    suspected= null
    leader = null

## Page 28 — Correctness
    Correctness
    What if the Failure detector is not perfect?

## Page 29 — Eventual leader election ()
    Eventual leader election ()
                                            Trust(pi)
                               Eventual Leader Election
                                          

## Page 30 — Observation on 
    Observation on 
     ensures that eventually correct processes will elect the same correct process
    as their leader
     does not guarantee that
     ◦ Leaders change in an arbitrary manner and for an arbitrary period of time
     ◦ many leaders might be elected during the same period of time without having crashed
    Once a unique leader is determined, and does not change again, we say that the
    leader has stabilized

## Page 31 — Eventual leader election ()
    Eventual leader election ()
    Using Crash-stop process abstraction
    ◦ Obtained directly by <>P by using a deterministic rule on processes that are
      not suspected by <>P
    ◦ trust the process with the highest identifier among all processes that are not
      suspected by <>P
    IMPORTANT ASSUMPTION
     ◦ There always exists at least one correct process (otherwise 
       cannot be built)

## Page 32 —  Implementation
     Implementation
                                    Trust(pi)
                       Eventual Leader Election
                                  
                       Suspect(pi) Restore (pi)
                        Eventually Perfect FD
                                 P

## Page 33 — Example
              Example
                               suspected1 ={p3}           suspected1 ={}
                               leader1 = p2               leader1 = p3
                       Trust(p3)             Trust (p2)              Trust (p3)
                       p1
                       Trust(p3)
                                           suspect(p3)                 restore(p3)
                       p2
                      Trust (p3)
                        p3
    suspected= null
    leader = null

## Page 34 — Example 2
              Example 2
                                                  suspected1 ={}
                              suspected1 ={p3}                          suspected1 ={p3}
                                                  leader1 = p3
                              leader1 = p2                              leader1 = p2
                   Trust (p3)              Trust (p2)        Trust (p3)              Trust (p2)
                    p1
                                          suspect(p3)     restore(p3)                suspect(p3)
                   Trust (p3)                   suspected2 ={p3}   Trust (p2)
                                                leader2 = p2
                    p2
                   Trust (p3)
                                                                     suspect(p3)
    suspected= null p3
    leader = null

## Page 35 — Eventual leader election ()
    Eventual leader election ()
    System model
     ◦ Crash-Recovery
     ◦ Partial synchrony
    Under this assumption, a correct process means:
     1. A process that does not crash or
     2. A process that crashes, eventually recovers and never crashes again

## Page 36 —  With crash-recovery, fair lossy links and timeouts
     With crash-recovery, fair lossy links and timeouts
                                                                   Trust(pi)
                          keeps track of how many
                          times the process         Eventual Leader Election
                          crashed and recovered                
                                                    flSend (msg)      flDeliver(msg)
                                                     Fair Loss Point-to-point
                                                               Link

## Page 37 —  With crash-recovery, fair lossy links and timeouts
     With crash-recovery, fair lossy links and timeouts
                                                                         Trust(pi)
                       deterministic function returning
                       one process among all candidates
                       (i.e., process with the lowest     Eventual Leader Election
                       epoch number and among the                    
                       ones with the same epoch
                       number the one with the lowest
                       identifier)                                          flDeliver(msg)
                                                          flSend (msg)
                                                           Fair Loss Point-to-point
                                                                     Link

## Page 38 — Example
              Example
                                        timer                         timer
                        Trust(p1) candidates ={<1, 2>}
                                            1                             candidates1={<1, 2>, <1, 3>, <1, 1>}
                       p1
                              <1, 1>                      <1, 1>
                        Trust(p1)
                                                          candidates2={<1, 2>, <1, 3>, <1, 1>}
                       p2
                         <1, 2>
                                                 Trust (p2)                                           Trust (p1)
                       Trust (p1)                                               timer
                       p3     <1, 3>
    candidates= null
    leader = null                                                       candidates3={<1,1>, <1, 2>, <1, 3>}
    epoch=1                            candidates3={<1, 2>, <1, 3>}     Leader = p2
                                       Leader = p2

## Page 39 — candidates1={<1, 2>, <1, 3>, <2, 1>}
                                                                               candidates1={<1, 2>, <1, 3>, <2, 1>}
              Example                                         epoch1=2
                                       timer                       timer
                        Trust(p1)                     Trust(p1)                                        Trust(p2)
                       p1
                          <1, 1>
                        Trust(p1)                                             Trust(p2)
                                       candidates2={<1, 2>, <1, 3>, <1, 1>}
                       p2
                         <1, 2>
                                                                                  candidates2={<1, 2>, <1, 3>, <2, 1>}
                       Trust (p1)                 Trust(p2)
                       p3
    candidates= null    <1, 3>
    leader = null                                                             timer candidates3={<1, 2>, <1, 3>, <2, 1>}
    epoch=1                 candidates3={<1, 2>, <1, 3>}

## Page 40 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 2 – from Section 2.6.1 to Section 2.6.5
