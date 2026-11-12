## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 2&3: MOD ELLIN G DISTRIBUTED SYSTEMS

## Page 2 — Recap
    Recap
    A distributed system is a set of entities/computes/machines communicating,
    coordinating and sharing resources to reach a common goal, appearing as a
    single computing system
                                                                   Distributed System
            Users
                                  COMMUNICATION
                                     NETWORK
                                     (Internet)
    How does it do that?
    • Running distributed algorithm (i.e., a piece of software) that takes care of the
      the mentioned issues.
*[embedded images: img-002-000.png (261x321), img-002-001.png (261x321), img-002-002.png (146x217), img-002-003.png (146x217), img-002-004.png (146x217), img-002-005.png (146x217), img-002-006.png (146x217), img-002-007.png (146x217), img-002-008.png (146x217), img-002-009.png (146x217), img-002-010.png (60x142), img-002-011.png (60x142), img-002-012.png (60x95), img-002-013.png (60x95), img-002-014.png (241x241), img-002-015.png (241x241), img-002-016.png (202x250), img-002-017.png (202x250), img-002-018.png (133x198), img-002-019.png (133x198), img-002-020.png (296x153), img-002-021.png (296x153)]*

## Page 3 — System deployment
    System deployment
    The actual realization of a distributed system requires that we instantiate and
    place software components on real machines
    There are many different choices that can be made in doing so
    The final instantiation of a software architecture is also referred to as a system
    architecture
        Centralized                                                      Fully Distributed

## Page 4 — More about this
                                                                                More about this
    Architectural Style                                                          in Software
                                                                                 Engineering
    A style is formulated in terms of
     ◦ components
      ◦ i.e, a modular unit with well-defined required and provided interfaces that is replaceable within its
        environment
     ◦ the way in which components are connected to each other
     ◦ the data exchanged between components
     ◦ how these elements are jointly configured into a system
    Components can be abstracted by their specification and their interfaces
                                        We will focus in this course on
                                        DISTRIBUTED abstractions and
                                           their algorithmic aspects
*[embedded images: img-004-022.png (245x199), img-004-023.png (245x199), img-004-024.png (434x162), img-004-025.png (434x162)]*

## Page 5 — Why abstractions are so
    Why abstractions are so
    important?
    1.   capture properties that are common to a large and significant range of
         systems
    2.   help distinguish the fundamental from the accessory
    3.   prevent system designers and engineers from reinventing, over and over, the
         same solutions for slight variants of the very same problems.

## Page 6 — The road to build a distributed
    The road to build a distributed
    abstraction
    Step 1: definition of the system model
       ◦ A system model must:
         ➢ describe the relevant elements in an abstract way
         ➢ identify their intrinsic properties
         ➢ characterize their interactions
    Step 2: build a distributed abstraction
    ◦ understand how to design a protocol that capture recurring interaction patterns in
      distributed applications
    Step 3: implement and deploy the distributed algorithm (potentially as part of
    your middleware)
     ◦ This last step is system dependent                                 More about this
      ◦ you should choose the language, the architectural pattern, etc…     in Software
                                                                          Engineering and
                                                                                Lab
*[embedded images: img-006-026.png (265x141), img-006-027.png (265x141)]*

## Page 7 — Composition Model
    Composition Model
    The protocols we will consider in this course are presented in pseudo-code
    The pseudo code reflects a reactive computing model where
     ◦ components of the same process communicate by exchanging events
     ◦ the algorithm is described as a set of event handlers
     ◦ handlers react to incoming events and possibly trigger new events.

## Page 8 — Composition Model and its code
    Composition Model and its code
*[embedded images: img-008-028.png (383x399)]*

## Page 9 — Composition Model and its code
    Composition Model and its code
*[embedded images: img-009-029.png (383x399)]*

## Page 10 — Programming Interface
    Programming Interface
                                   • used by a component c1 to request a
                                     service to component c2
               Request events      • e.g., c1 may ask to c2 to disseminate a
                                     message in a group
                                   • used by a component to confirm the
             Confirmation events     completion of a request
                                   • used by a component c1 to deliver
                                     information to a component c2
              Indication events    • e.g., the notification of a message
                                     delivery
*[embedded images: img-010-030.png (431x148), img-010-031.png (431x148), img-010-032.png (283x145), img-010-033.png (283x145), img-010-034.png (431x149), img-010-035.png (431x149), img-010-036.png (283x146), img-010-037.png (283x146), img-010-038.png (431x148), img-010-039.png (431x148), img-010-040.png (283x145), img-010-041.png (283x145)]*

## Page 11 — Example - Job handler
    Example - Job handler
                            Submit (job)    Confirm (job)
                                       JH

## Page 12 — Example – Job handler
    Example – Job handler
    (synchronous implementation)
                            Submit (job)    Confirm (job)
                                       JH

## Page 13 — Example – Job handler
    Example – Job handler
    (asynchronous implementation)
                            Submit (job)    Confirm (job)
                                       JH

## Page 14 — Example - Layering
    Example - Layering
                         Submit (job)       Error (job)
                                   Confirm (job)
                                        TH
                            Submit (job)     Confirm (job)
                                        JH

## Page 15 — Example - Layering
    Example - Layering
                         Submit (job)       Error (job)
                                   Confirm (job)
                                        TH
                            Submit (job)     Confirm (job)
                                        JH

## Page 16 — Modelling Distributed
    Modelling Distributed
    Computations
       Modelling Processes and their interactions
          Specification in terms of Safety and Liveness Property
          Modelling Failures
       Timing Assumptions

## Page 17 — Processes
    Processes
    o  denotes the set of processes
    o Unless stated otherwise, this set is static and
     does not change, and every process knows the
     identities of all processes.
     o Sometimes, a function rank : Π → {1, . . . , N } is used   
       to associate every process with a unique index
       between 1 and N
    oIn the description of an algorithm, the special
     process name self denotes the name of the
     process that executes the code

## Page 18 — Processes’ interactions and
    Processes’ interactions and
    Messages
    o Processes in  communicate by exchanging messages
    o Messages are uniquely identified
     o e.g., using a sequence number or a local clock, together with the process identifier.
    o All messages that are ever exchanged by some distributed algorithm are unique.
    o Messages are exchanged by the processes through communication links.
                     s                                           t
*[embedded images: img-018-042.png (121x92), img-018-043.png (121x92)]*

## Page 19 — Distributed Algorithms
    Distributed Algorithms
    A distributed algorithm consists of a distributed collection of automata, one per
    process.
    The automaton at a process regulates the way the process executes its
    computation steps, i.e., how it reacts to a message.
    Every process is implemented by the same automaton
    The execution of a distributed algorithm is represented by a sequence of steps
    executed by the processes.

## Page 20 — Safety and Liveness
    Safety and Liveness
         Safety properties state that the algorithm should not do anything wrong
    ➢ a safety property is a property of a distributed algorithm that can be violated at
    some time t and never be satisfied again after that time
    ➢ a safety property is a property such that, whenever it is violated in some
    execution E of an algorithm, there is a partial execution E′ of E such that the
    property will be violated in any extension of E′
            Liveness properties ensure that eventually something good happens
    ➢ a liveness property is a property of a distributed system execution such that, for
    any time t, there is some hope that the property can be satisfied at some time t′
    ≥ t.

## Page 21 — Failure Models
             Failure Models
                                     Arbitrary (or
                                      Byzantine)
    a process leaks information
    obtained in an algorithm to     Eavesdropping
    an outside entity
                                      Crash &
                                      Recovery
                                                        a process can crash and
                                      Omission          stop to send messages,
    a process does not send (or                         but might recover later
    receive) a message that it is
       supposed to send (or
      receive) according to its         Crash
             algorithm
                                                     the process stops
                                                     its execution

## Page 22 — Crash Fault
    Crash Fault
    The crash-stop process abstraction model a process that crashes at time t and
    never recovers after that time
    A process is said to be
     ◦ faulty if it crashes at some time during the execution
     ◦ correct if it never crashes and executes an infinite number of steps
      pi
      pj

## Page 23 — Dependability and crash fault
    Dependability and crash fault
          RECALL: fault-tolerance is one of the main technique used to achieve
                                      dependability
    To achieve fault-tolerance we need to design a distributed algorithm that is
    working despite the presence of faults
    This is done by assuming that only a limited number f of processes are faulty
    The relation between the number f of potentially faulty processes and the total
    number N of processes in the system is generally called resilience.
                 Assuming an upper bound on the number of faulty processes f
                 means that any number of processes up to f may fail
*[embedded images: img-023-044.png (150x131), img-023-045.png (150x131)]*

## Page 24 — Crash-stop vs crash-recovery
    Crash-stop vs crash-recovery
    process abstraction
         OBSERVATION: processes that crash can be restarted and hence may recover
    With the crash-stop abstraction, a recovered process is no longer part of the system
    However, the crash-stop process abstraction
     ◦ does not preclude the possibility of recovery
     ◦ does not imply that recovery should be prevented for a given algorithm to behave correctly
    It simply means that the algorithm should not rely on some of the processes to
    recover in order to pursue its execution

## Page 25 — Crash-recovery fault
    Crash-recovery fault
    A process is faulty if
     ◦ the process crashes and never recovers or
     ◦ the process keeps infinitely often crashing and recovering
    A process that is not faulty is said to be correct
     ◦ Note that a process that crashes and recovers a finite number of time is considered
       correct in this model
      pi
      pj
      pk
      ph

## Page 26 — Crash-recovery fault
    Crash-recovery fault
    A characteristic of this model is that a process might suffer amnesia
     ◦ i.e., it crashes and lose its internal state
    This significantly complicates the design of algorithms
     ◦ upon recovery, the process might send new messages that contradict messages that it might
       have sent prior to the crash
    To cope with this issue, we may assume that every process has a stable storage (also
    called a log) which can be accessed through store() and retrieve() operations
    Upon recovery, we assume that a process is aware that it has crashed and recovered

## Page 27 — Timing Assumptions
    Timing Assumptions
         Synchronous
          Partially Synchronous
         Asynchronous

## Page 28 — Synchronous System
    Synchronous System
    Characterized by three properties
    1.       Synchronous processing
         •     Known Upper Bound on the time taken by a process to execute a basic
               step
    2.       Synchronous Communication
         •     Known Upper Bound on the time taken by a message to reach a
               destination
    3.       Synchronous physical clocks
         •     Known Upper Bound on drift of a local clock wrt real time

## Page 29 — Services provided in Synchronous
    Services provided in Synchronous
    systems
    o Timed failure detection
    o Measure of transit delay
    o Coordination based on time
    o Worst case performance (e.g., response time of a service in case of failures)
    o Synchronized clocks
    A Major problem is the coverage of the synchrony assumption!!!!
    This turns out in the difficulty of building a system where timing assumptions hold
    with high probability

## Page 30 — Asynchronous Systems
    Asynchronous Systems
    Assuming an asynchronous distributed system means to not make any timing
    assumption about processes and links
    Even without access to physical clocks, it is still possible to measure the passage
    of time based on the transmission and delivery of messages
     ◦ time is defined with respect to communication
    Time measured in this way is called logical time, and the resulting notion of a
    clock is called a logical clock.

## Page 31 — Partial (eventual) synchrony
    Partial (eventual) synchrony
    Generally distributed systems are synchronous most of the time and then they
    experience bounded asynchrony periods
    One way to capture partial synchrony is “eventual synchrony”
     ◦ i.e., there is an unknown time t after which the system becomes synchronous
    This assumption captures the fact that the system does not behave always as
    synchronous
    WARNING: Assuming Partial synchrony does not mean that
    ➢ After t all the system (including hardware, software and network components) becomes
      synchronous forever
    ➢ The system starts asynchronous and then after some (may be long) time it becomes
      synchronous

## Page 32 — What do we expect from partial
    What do we expect from partial
    synchrony
    There is a period of synchrony long enough to terminate the distributed
    algorithm
     synch   asynch
                                                                              t

## Page 33 — Summary on Timing Assumptions
          Summary on Timing Assumptions
                                                     Timing
                                                   Assumption
                         Synchrony                              Partial Synchrony       Asynchrony
                        Known Upper                             there exists a time
      Known Upper                      Known Upper
                          bound on                                 t after which
        bound on                       bound on drift                                 No Known bound
                       communication                            synchrony bounds
    computation time                       rate
                            time                                        hold
*[embedded images: img-033-048.png (360x54), img-033-049.png (360x54), img-033-052.png (153x54), img-033-053.png (153x54), img-033-054.png (215x55), img-033-055.png (215x55), img-033-058.png (204x55), img-033-059.png (204x55), img-033-060.png (307x54), img-033-061.png (307x54), img-033-062.png (183x121), img-033-063.png (183x121), img-033-064.png (185x123), img-033-065.png (185x123), img-033-066.png (175x113), img-033-067.png (175x113), img-033-068.png (185x123), img-033-069.png (185x123), img-033-070.png (175x113), img-033-071.png (175x113), img-033-072.png (185x123), img-033-073.png (185x123), img-033-074.png (175x113), img-033-075.png (175x113), img-033-076.png (185x124), img-033-077.png (185x124), img-033-078.png (175x113), img-033-079.png (175x113), img-033-080.png (185x123), img-033-081.png (185x123), img-033-082.png (175x113), img-033-083.png (175x113), img-033-084.png (185x123), img-033-085.png (185x123), img-033-086.png (175x113), img-033-087.png (175x113), img-033-088.png (191x124), img-033-089.png (191x124), img-033-090.png (175x113), img-033-091.png (175x113), img-033-092.png (185x123), img-033-093.png (185x123), img-033-094.png (175x113), img-033-095.png (175x113), img-033-096.png (185x123), img-033-097.png (185x123)]*

## Page 34 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 2, Sections 1, 2, 5

## Page 35 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    ABSTRACTING COMMUNICAT IONS

## Page 36 — Link Abstraction
    Link Abstraction
    The abstraction of a link is used to represent the network components of the dis-
    tributed system
    Every pair of processes is connected by a bidirectional link
     ◦ it could be possible that processes are arranged in a complex topology, and you need
       to implement a routing algorithm to realize such abstraction
        2.4 Abstracting Communication                                                   33
                 (a)                    (b)                 (c)                   (d)
                       Figure 2.4: The link abstraction and different instances

## Page 37 — Link Abstractions under crash
    Link Abstractions under crash
    failure assumption
    1.   fair-loss links (captures the basic idea that messages might be lost but the
         probability for a message not to be lost is nonzero).
    2.   Stubborn links
    3.   Perfect links

## Page 38 — System Model
    System Model
    ◦ Two processes (sender and receiver)
    ◦ Messages
     ◦ can be lost
     ◦ experience an unpredictable time to reach the destination
    ◦ Processes
     ◦ can crash
     ◦ The time taken by each process to execute an operation is bounded (such a bound
       can be unknown)
                                Model of the computation
        sender                        LINK                           receiver

## Page 39 — A generic link interface
    A generic link interface
                                            Pay Attention!
                                       Deliver is different from
                                                receive
      Send (msg)     Deliver(msg)
                                    A message is typically received at a given port of
         Point-to-point Link        the network and stored within some buffer, and
                                    then some algorithm is executed to make sure
                                    the properties of the required link abstraction
                                    are satisfied, before the message is actually
                                    delivered.
*[embedded images: img-039-098.png (136x123)]*

## Page 40 — Fair-loss Point-to-Point Link:
    Fair-loss Point-to-Point Link:
    Specification

## Page 41 — Fair-loss Point-to-Point Link: Issues
    Fair-loss Point-to-Point Link: Issues
    The sender must take care of the retransmissions if it wants to be sure that a
    message m is delivered at its destination.
                              Stub b o r n L i nk
    The specification does not guarantee that the sender can stop the retransmission
    of each message
                                         m enta ti o n
                                I m p l e
                 Qu    iescient
    Each message may be delivered more than once.
                                              c t Li n k
                                        Per fe
*[embedded images: img-041-099.png (285x65), img-041-100.png (285x65), img-041-101.png (220x72), img-041-102.png (220x72), img-041-103.png (326x89), img-041-104.png (326x89), img-041-105.png (149x69), img-041-106.png (149x69), img-041-107.png (91x56), img-041-108.png (91x56)]*

## Page 42 — Stubborn Point-to-Point Link:
    Stubborn Point-to-Point Link:
    Specification

## Page 43 — Stubborn Point-to-Point Link:
    Stubborn Point-to-Point Link:
    Implementation
                          sp2pSend (msg) sp2pDeliver(msg)
                              Stubborn Point-to-point
                                       Link
                             flSend (msg)    flDeliver(msg)
                              Fair Loss Point-to-point
                                        Link

## Page 44 — Perfect Point-to-Point Link:
    Perfect Point-to-Point Link:
    Specification

## Page 45 — Perfect Point-to-Point Link:
    Perfect Point-to-Point Link:
    Implementation           pp2pSend (msg) pp2pDeliver(msg)
                                 Perfect Point-to-point Link
                             sp2pSend (msg) sp2pDeliver(msg)
                                 Stubborn Point-to-point
                                          Link
                                flSend (msg)     flDeliver(msg)
                                  Fair Loss Point-to-point
                                            Link

## Page 46 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 2, Sections 4 up to 2.4.4
