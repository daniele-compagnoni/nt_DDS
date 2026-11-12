## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 16 & 17: REGISTERS

## Page 2 — Register: definition
    Register: definition
    A register is a shared variable accessed by processes through read and write
    operations
*[embedded images: img-002-000.png (442x298), img-002-001.png (442x298)]*

## Page 3 — Distributed Systems: register abstraction
    Distributed Systems: register abstraction
    • Multiprocessor machine:                              • Distributed message passing system:
         ◦ Processes typically communicate through             ◦   no physical shared memory
           registers at hardware level                         ◦   Processes communicate exchanging msg over a
                                                                   network
        p1         p2      ...   pi    ...    pn                   p1        p2               pi        pn
                                             Bus
                                                                                  NETWORK
                      Hw
                      register                                                    Register
                                                                                  (abstraction)
                                                           • Register abstraction support the design of
    • The set of these registers constitute the physical   distributed solution, by hiding the complexity of
    memory                                                 the underlying message passing system and the
                                                           distribution of the data

## Page 4 — Register operations
    Register operations
    A process accesses a register through:
     ◦ Read operation, read()→v: it returns the “current” value v of the
       register; this operation does not modify the content of the register;
     ◦ Write operation, write(v): it writes the value v in the register and
        returns true at the end of the operation
    Each operation starts with an invocation and terminates when the corresponding
    response is received

## Page 5 — Register: Assumption
    Register: Assumption
    • A register stores only positive integers and it is initialize to 0
    • Each value written is univocally identified
    • Processes are sequential: a process cannot invoke a new operation
     before the one it previously invoked (if any) returned
*[embedded images: img-005-002.png (55x67), img-005-003.png (55x67), img-005-004.png (48x67), img-005-005.png (48x67), img-005-006.png (745x67), img-005-007.png (745x67), img-005-008.png (55x67), img-005-009.png (55x67), img-005-010.png (48x67), img-005-011.png (48x67), img-005-012.png (524x67), img-005-013.png (524x67), img-005-014.png (55x67), img-005-015.png (55x67), img-005-016.png (48x67), img-005-017.png (48x67), img-005-018.png (328x67), img-005-019.png (328x67)]*

## Page 6 — Register: Notation
    Register: Notation
    (X,Y) denotes a register where X processes can write and
    Y processes can read
     ◦ (1,1) denotes a register where only a process can write and only a
       process can read. It is a priori known which process can write and
       which can read
     ◦ (1,N) denotes a register where a single process, a priori known,
       can write, and N processes can read

## Page 7 — Operations
     Operations
    • Every operation is characterized by two events:
     ◦ Invocation
                                                                             Op
     ◦ Return (Confirmation for the write operation and a value for the                     t
       read)
    • Each of these events occur at a single indivisible point of         Invocation   Return
    time
    • An operation is complete if both the invocation and the
    return events are occurred                                                          Crash
                                                                             Op’
                                                                                            t
    • A Failed operation is an operation invoked by some process
    pi that crashes before obtaining a return
                                                                          Invocation

## Page 8 — Precedence between Operations
    Precedence between Operations
    • The execution of an operation invoked by a process p, is the time interval
    defined by the invocation event and the return event
    • Given two operations o e o’, o precedes o’ if the response event of o
    precedes the invocation event of o’
    • An operation o invoked by a process p may precedes an operation o’
    invoked by p’ only if o completes
    • If it is not possible to define a precedence relation between two
    operations, they are said to be concurrent
*[embedded images: img-008-020.png (198x67), img-008-021.png (198x67)]*

## Page 9 — Example
    Example
           Op1                       Op1
     p1                       p1
                       Op2                 Op2
     p2                       p2
    Op1 precedes Op2         Op1 is concurrent Op2

## Page 10 — Register Semantics: Serial System, No failures
    Register Semantics: Serial System, No failures
     Assumptions:
    • serial access: a process does not invoke an operation on the register if there is another
    process that previously invoked an operation on it and this latter does not yet complete
    •no failures
     Sequential Specification
    ▪ Liveness. Each operation eventually terminates
    ▪ Safety. Each read operation returns the last value written
                           write(5)                                           read()→8
                   p1
                                             read()→5              write(8)
                   p2
*[embedded images: img-010-022.png (273x55), img-010-023.png (273x55), img-010-024.png (40x48), img-010-025.png (40x48), img-010-026.png (107x52), img-010-027.png (107x52), img-010-030.png (40x48), img-010-031.png (40x48), img-010-032.png (92x52), img-010-033.png (92x52)]*

## Page 11 — Register semantics: Concurrency
    Register semantics: Concurrency
    Assumptions:
    • several processes can access the register
    • concurrent access
    • no failures
             write(5)                                      write(5)     read()→?
                         read()→?
     p1                                           p1
                         write(8)                            write(8)
     p2                                           p2
    • Which value does the read operation has to return?

## Page 12 — Register semantics: failures
    Register semantics: failures
    Assumptions:
    • several processes can access the register
    • serial access
    • processes can fail by crashing, i.e. after some point in time they stop to run their algorithm forever
                                     write(5)                      read()→?
                            p1
                                                   write(8)
                            p2
    Failed operation: a process fails at some time in between the invocation and the response of the
    operation
    Which value does the read operation has to return?

## Page 13 — Register Semantics: Concurrency & Failures
    Register Semantics: Concurrency & Failures
                                  write(5)       write(8)
                       p1
                                                      read()→?
                       p2
     A process can invokes a write operation and then crash before the
    corresponding response event is generated. The write operation could
    have taken place or not
    Register semantics: a read may return both:
    ◦ The value written by the last write operation which completes
    ◦ The value given as input to the last write operation, even though this operation will fail

## Page 14 — Register Specification
    Register Specification
    REGULAR AND ATOMIC

## Page 15 — (1,N) Regular Register: Specification
    (1,N) Regular Register: Specification
     Termination. If a correct process invokes an operation, then the operation
     eventually receives the corresponding confirmation
      Validity. A read operation returns the last value written or the value
     concurrently written
          write(5)                                     write(5)
    p1                                           p1
                     read()→0 read()→5                    read()→0      read()→5
    p2                                           p2
         No regular                                   Regular
*[embedded images: img-015-034.png (189x67), img-015-035.png (189x67), img-015-036.png (47x67), img-015-037.png (47x67), img-015-038.png (44x62), img-015-039.png (44x62), img-015-040.png (44x62), img-015-041.png (44x62), img-015-042.png (133x67), img-015-043.png (133x67)]*

## Page 16 — (1,N) Regular Register: Scenario
     (1,N) Regular Register: Scenario
                             write(5)                write(6)
                     p1
                                read()→5        read()→6        read()→5
                     p2
     NOTE: In a regular register, a process can read a value v and then a value v’, even if the
    writer has written v’ and then v, as long as the write and the read operations are concurrent
     This behavior is not allowed in an ATOMIC register
*[embedded images: img-016-044.png (89x56), img-016-045.png (89x56)]*

## Page 17 — (1,N) Atomic Register: Specification
    (1,N) Atomic Register: Specification
    IDEA: regular register+ ordering.
    Properties:
     Termination. If a correct process invokes an operation, then the
    operation eventually receives the corresponding confirmation.
     Validity. A read operation returns the last value written or the value
    concurrently being written.
     Ordering. If a read returns v2 after a read that it precedes it has returned
    v1, then v1 cannot be written after v2
*[embedded images: img-017-046.png (104x67), img-017-047.png (104x67), img-017-048.png (47x67), img-017-049.png (47x67), img-017-050.png (347x67), img-017-051.png (347x67), img-017-052.png (169x67), img-017-053.png (169x67), img-017-054.png (48x67), img-017-055.png (48x67), img-017-056.png (54x67), img-017-057.png (54x67), img-017-058.png (182x67), img-017-059.png (182x67), img-017-060.png (54x67), img-017-061.png (54x67), img-017-062.png (44x62), img-017-063.png (44x62), img-017-064.png (50x62), img-017-065.png (50x62), img-017-066.png (116x62), img-017-067.png (116x62), img-017-068.png (45x62), img-017-069.png (45x62), img-017-070.png (144x67), img-017-071.png (144x67), img-017-072.png (48x67), img-017-073.png (48x67)]*

## Page 18 — (1,N) Atomic Register: scenario
     (1,N) Atomic Register: scenario
         es.1
                                                          1. Regular but not atomic
                write(5)       write(6)
                                                             register: Write(5) precedes
    p1                                                       write(6). But process p2
                                                             read first the value 6 and
                           read()→6       read()→5
                                                             then the value 5
    p2
         es.2
                write(5)         write(6)
                                                          2. The register is atomic
    p1
                  read()→5       read()→6      read()→6
    p2

## Page 19 — (1,N) Atomic register: scenario
    (1,N) Atomic register: scenario
                             write(5)        write(6)
                     p1
                                        read()→6
                     p2
                                                   read()→5
                     p3
      Not atomic register: the precedence relation also refers to read operations
    issued by different processes

## Page 20 — Scenario 1
    Scenario 1
                  write(5)   write(6)
             p1
                                        read()→5
             p2
    ATOMIC and REGULAR.
*[embedded images: img-020-074.png (176x76), img-020-075.png (176x76), img-020-076.png (201x76), img-020-077.png (201x76)]*

## Page 21 — Scenario 2
    Scenario 2
               write(5)              write(6)
         p1
                          read()→6
         p2
    NOT ATOMIC and NOT REGULAR
*[embedded images: img-021-078.png (216x74), img-021-079.png (216x74), img-021-080.png (234x74), img-021-081.png (234x74)]*

## Page 22 — Scenario 3
    Scenario 3
                 write(5)
           p1
                                   read()→0
           p2
    ATOMIC and so REGULAR. write(5) executed by p1
    fails. So, it does not complete and it is concurrent
    with the read by p2. Validity is respected.
*[embedded images: img-022-082.png (176x76), img-022-083.png (176x76), img-022-084.png (202x76), img-022-085.png (202x76)]*

## Page 23 — Scenario 4
    Scenario 4
               write(5)
          p1
                          read()→5
          p2
                                     read()→0
          p3
    REGULAR but non ATOMIC. The ordering property
    is violated.
*[embedded images: img-023-086.png (213x76), img-023-087.png (213x76), img-023-088.png (172x76), img-023-089.png (172x76), img-023-090.png (175x76), img-023-091.png (175x76)]*

## Page 24 — Scenario 5
    Scenario 5
               write(5)              write(6)
         p1
                          read()→6
         p2
                          read()→5
         p3
    ATOMIC and REGULAR
*[embedded images: img-024-092.png (151x75), img-024-093.png (151x75), img-024-094.png (170x75), img-024-095.png (170x75)]*

## Page 25 — Regular Register
    Regular Register
    IMPLE ME NTATION

## Page 26 — (1,N) Regular Register: Interface
    (1,N) Regular Register: Interface
                                  Read()                   Write(v) WriteReturn()
                                           ReadReturn(v)
                                               Regular Register

## Page 27 — Fail-Stop Algorithm:
    Fail-Stop Algorithm:
    Read-One-Write-All Regular Register
     Fail-Stop Algorithm:processes can crash but the crashes can be
    reliably detected by all the other processes
    • failure model: crash
    • perfect failure detector:
     ▪ Strong completeness. The crash of a process is eventually detected
     by every correct process
     ▪ Strong accuracy. No process is detected to have crashed until it has
     really crashed
*[embedded images: img-027-096.png (83x62), img-027-097.png (83x62), img-027-098.png (50x62), img-027-099.png (50x62), img-027-100.png (239x62), img-027-101.png (239x62), img-027-102.png (44x53), img-027-103.png (44x53), img-027-104.png (289x56), img-027-105.png (289x56), img-027-106.png (44x53), img-027-107.png (44x53), img-027-108.png (228x56), img-027-109.png (228x56)]*

## Page 28 — Read-One-Write-All RR: Communication Primitives
    Read-One-Write-All RR: Communication Primitives
          Perfect point-point links:
     1.   Reliable delivery - Let pi be any process that sends a message m to a
          process pj. If neither pi nor pj crashes, then pj eventually delivers m.
     2.   No duplication – No message is delivered by a process more than once.
     3.   No creation – If a message m is delivered by some process pj, then m was
          previously sent to pj by some process pi.
          Best-Effort Broadcast (bebBroadcast):
     1.   Best-effort validity –For any two processes pi and pj . If pi and pj are
          correct, then every message broadcast by p i is eventually delivered by pj.
     2.   No duplication- No message is delivered more than once
     3.   No creation- If a message m is delivered by some process pj, then m was
          previously broadcast by some process pi
*[embedded images: img-028-110.png (187x56), img-028-111.png (187x56), img-028-112.png (46x56), img-028-113.png (46x56), img-028-114.png (170x56), img-028-115.png (170x56), img-028-116.png (57x55), img-028-117.png (57x55), img-028-118.png (219x54), img-028-119.png (219x54), img-028-120.png (57x55), img-028-121.png (57x55), img-028-122.png (195x54), img-028-123.png (195x54), img-028-124.png (57x55), img-028-125.png (57x55), img-028-126.png (164x54), img-028-127.png (164x54), img-028-128.png (87x56), img-028-129.png (87x56), img-028-130.png (46x56), img-028-131.png (46x56), img-028-132.png (434x56), img-028-133.png (434x56), img-028-134.png (57x55), img-028-135.png (57x55), img-028-136.png (82x54), img-028-137.png (82x54), img-028-138.png (43x54), img-028-139.png (43x54), img-028-140.png (185x54), img-028-141.png (185x54), img-028-142.png (57x55), img-028-143.png (57x55), img-028-144.png (195x54), img-028-145.png (195x54), img-028-146.png (44x54), img-028-147.png (44x54), img-028-148.png (41x54), img-028-149.png (41x54), img-028-150.png (57x55), img-028-151.png (57x55), img-028-152.png (164x54), img-028-153.png (164x54)]*

## Page 29 — Fail-Stop Algorithm, Read-One-Write-All: (1,N)
    Fail-Stop Algorithm, Read-One-Write-All: (1,N)
    Regular Register
     Algorithm Idea:
      ▪ Each process stores a local copy of the register
      ▪ Read-One: each read operation returns the value stored
      in its local copy of the register
      ▪ Write-All: each write operation updates the value locally
      stored at each process the writer consider to have not
      crashed
      ▪ A write completes when the writer receives an ack from
      each process that has not crashed
*[embedded images: img-029-154.png (52x62), img-029-155.png (52x62), img-029-156.png (112x67), img-029-157.png (112x67), img-029-158.png (54x67), img-029-159.png (54x67), img-029-160.png (99x67), img-029-161.png (99x67), img-029-162.png (52x62), img-029-163.png (52x62), img-029-164.png (117x67), img-029-165.png (117x67), img-029-166.png (53x67), img-029-167.png (53x67), img-029-168.png (77x67), img-029-169.png (77x67)]*

## Page 30 — (1,N) regular register
    (1,N) regular register
                         Read()                         Write(v) WriteReturn()
                                    ReadReturn()
                                           Regular Register
                     BeBcast(m) BeBDeliver()       Crash(p)      send(m)    Deliver()
                              BeB                   P                  pp2p

## Page 31 — (1,N) regular register
    (1,N) regular register
                             Read() operation
                             Implementation
                             Write() operation
                             Implementation

## Page 32 — Example
             Example
    Correct = {p1, p2, p3, p4}              Writeset={p2}
    Val =0                                           Writeset={p2, p4}
                                          Write (3)
                                 <3>                                 Writeset={p2, p3, p4, p1}
                                           val2=3
                                               val3=3
                                 val4=3

## Page 33 — Example
             Example
    Correct = {p1, p2, p3, p4}              Writeset={p2}
    Val =0                                           Writeset={p2, p4}
                                          Write (3)
                                 <3>                                 Writeset={p2, p3, p4}
                                           val2=3
                                                       Read
                                                      () -> 0
                                                                val3=3
                                          Read () -
                                            >3
                                 val4=3

## Page 34 — Example
             Example
    Correct = {p1, p2, p3, p4}              Writeset={p2}
    Val =0                                           Writeset={p2, p4}
                                          Write (3)
                                 <3>                                 Writeset={p2, p3, p4}
                                           val2=3
                                                                                        Read () -> 3
                                               val3=3
                                 val4=3

## Page 35 — Example
             Example
    Correct = {p1, p2, p3, p4}               Writeset={p2}
    Val =0                                            Writeset={p2, p4}
                                           Write (3)
                                  <3>                                 Writeset={p2, p3, p4}
                                            val2=3
                                                           Read () -> 3
                                                val3=3
                   Read () -> 0
                                  val4=3

## Page 36 — Example
             Example
    Correct = {p1, p2, p3, p4}              Writeset={p2}
    Val =0                                           Writeset={p2, p4}
                                          Write (3)
                                 <3>
                                                                 Read() -> 3
                                           val2=3
                                                                               Read() -> 0
                                 val4=3

## Page 37 — Example
             Example
    Correct = {p1, p2, p3, p4}             Writeset={p2}          Writeset={p2, p3}
    Val =0
                                                      Write (3)
                                 <3>
                                                                                      Crash(p4)
                                          val2=3
                                             val3=3
                                 val4=3

## Page 38 — (1,N) regular register
    (1,N) regular register
    Correctness:
    Termination –
    ▪ read: trivial, it is local.
    ▪ write: from the properties of the communication primitives and from the
      completeness property of the perfect failure detector.
    ▪ Validity – Because of the strong accuracy property of the perfect failure
      detector, each write operation can complete only after all processes that do
      not crash have updated their local copy of the register. So, the two following
      cases can hold:
        ▪ The read operation is not concurrent with the last write that has been invoked,the
          process will read the last value written
        ▪ The read operation is concurrent with the last write. For the no creation property
          of the channels, the value returned is either the last value written or the one
          being written. This latter is concurrent with the read operation
    Performance:
    ▪ Write – At most 2N messages.
    ▪ Read – 0 msg, it is local
*[embedded images: img-038-170.png (208x62), img-038-171.png (208x62)]*

## Page 39 — Read-One-Write-All RR: problem
    Read-One-Write-All RR: problem
    • The algorithm does not ensure validity if the failure detector is not perfect. The
    following scenario could happen:
                        write(5)              write(6)
                p1
                                                            read()→5
                p2
    • P1 invokes write(6) and then falsely suspects p2. Thus, p1 completes the write
    operation without waiting for the ack of p2, i.e. without being sure that the value
    6 has been written in the local copy of the register at p2

## Page 40 — Fail-silent algorithm:
    Fail-silent algorithm:
    Majority Voting Regular Register
    Fail-silent algorithm:”process crashes can never be reliably detected”
      ◦   Failure model: crash
      ◦   No perfect failure detector
    Assumptions:
      ◦   N processes whose 1 writer and N readers
      ◦   A majority of correct processes
    Communication Primitives:
      ◦   Perfect point-to-point link
      ◦   Best-effort broadcast

## Page 41 — Fail-silent algorithm:
    Fail-silent algorithm:
    Majority Voting Regular Register
    IDEA:
      ▪ Each process locally stores a copy of the current value of the
        register
      ▪ Each written value is univocally associated to a timestamp
      ▪ The writer and the reader processes use a set of witness
        processes, to track the last value written
      ▪ Quorum: the intersection of any two sets of witness processes is
        not empty
      ▪ “Majority Voting”: each set is constituted by a majority of
        processes
*[embedded images: img-041-172.png (44x53), img-041-173.png (44x53), img-041-174.png (239x56), img-041-175.png (239x56)]*

## Page 42 — (1,N) regular register
    (1,N) regular register
                              Read()                    Write(v) WriteReturn()
                                        ReadReturn()
                                             Regular Register
                             BeBcast(m) BeBDeliver()     send(m) Deliver()
                                       BeB                      pp2p

## Page 43 — (1, N) Regular Register:
    (1, N) Regular Register:
    write() operation

## Page 44 — (1,N) regular register:
    (1,N) regular register:
    Read() operation

## Page 45 — Functioning Scenario
    Functioning Scenario
               Write Quorum                Write Quorum   (1,3) regular
               write(5)                    write(6)       register
      p1   I       v=5    R     I   v=6
                                                      R   • ={p1,p2,p3}
                   sn=1             sn=2
                                                          •p1 is the writer
                                                          •I=invokation
                   v=5          I   v=5 R
      p2
                   sn=1             sn=1                  •R=response
                   v=5                         v=6
      p3           sn=1                        sn=2
                           Read Quorum
                          read()→5

## Page 46 — Example
             Example
    Val =0                       ack=3
    Ts =0
                     Write (3)                                Write (7)
                        <3, 1>       1               <7, 2>
                                         1
                         <val, ts>2=<3, 1>
                 <val, ts>3=<3, 1>
                                             1                <val, ts>4=<7, 2>
                   <val, ts>4=<3, 1>
                                                         2
                                                 <val, ts>5=<7, 2>

## Page 47 — Example
             Example
    Val =0                       ack=3
    Ts =0
                     Write (3)                                Write (7)
                        <3, 1>       1               <7, 2>
                                         1
                         <val, ts>2=<3, 1>
                 <val, ts>3=<3, 1>
                                             1                <val, ts>4=<7, 2>
                   <val, ts>4=<3, 1>
                                                         2
                                                 <val, ts>5=<7, 2>

## Page 48 — (1,N) regular register
    (1,N) regular register
     Correctness:
      ▪ Termination – from the properties of the
        communication primitives and the assumption of a
        majority of correct processes
      ▪ Validity – from the intersection property of the
        quorums
     Performance:
      ▪ Write –at most 2N messages
      ▪ Read - at most 2N messages
*[embedded images: img-048-176.png (309x91), img-048-177.png (309x91)]*

## Page 49 — Atomic Register Implementation
    Atomic Register Implementation
                                     49

## Page 50 — (1,N) Atomic Register: Interface
    (1,N) Atomic Register: Interface
                                  Read()                  Write(v) WriteReturn()
                                           ReadReturn()
                                              Atomic Register

## Page 51 — From (1,N) Regular to (1,N) Atomic Register
    From (1,N) Regular to (1,N) Atomic Register

## Page 52 — (1,N) Atomic Register
    (1,N) Atomic Register
    The algorithm consists of two phases
    PHASE 1. We use a (1,N) regular register to build a (1,1) atomic register
    PHASE 2. We use a set of (1,1) atomic registers to build a (1,N) atomic register
    NOTATION:
    Hereafter, rr and ra, will be sometimes used to respectively denote regular
    register and atomic register
*[embedded images: img-052-178.png (118x67), img-052-179.png (118x67), img-052-180.png (47x67), img-052-181.png (47x67), img-052-182.png (56x67), img-052-183.png (56x67), img-052-184.png (48x67), img-052-185.png (48x67), img-052-186.png (118x67), img-052-187.png (118x67), img-052-188.png (47x67), img-052-189.png (47x67), img-052-190.png (56x67), img-052-191.png (56x67), img-052-192.png (48x67), img-052-193.png (48x67), img-052-194.png (151x62), img-052-195.png (151x62), img-052-196.png (45x62), img-052-197.png (45x62)]*

## Page 53 — (1,N) Regular Register→(1,1) Atomic Register: PHASE 1
    (1,N) Regular Register→(1,1) Atomic Register: PHASE 1
     IDEA:
      ▪ p1 is the writer and p2 is the reader of the (1,1) atomic register, we aim to
        implement
      ▪ We use a (1,N) regular register where p1 is the writer and p 2 is the reader
      ▪ Each write operation on the atomic register writes the pair (value, timestamp) into
        the underlying regular register
      ▪ The reader tracks the timestamp of previously read values to avoid to read
        something old
*[embedded images: img-053-198.png (97x62), img-053-199.png (97x62)]*

## Page 54 — (1,N)Regular Register→ (1,1)Atomic Register
    (1,N)Regular Register→ (1,1)Atomic Register
                                       Read()                    Write(v) WriteReturn()
                                                ReadReturn(v)
                                                  (1, 1) Atomic Register
                                       Read()                    Write(v) WriteReturn()
                                                 ReadReturn(v)
                                                  (1, N) Regular Register

## Page 55 — (1,N) Regular Register → (1,1) Atomic Register
    (1,N) Regular Register → (1,1) Atomic Register
     Correctness:
       ◦ Termination – from the termination property of the regular register
       ◦ Validity – from the validity property of the regular register
       ◦ Ordering – from the validity property and from the fact that the read tracks the last value
         read and its timestamp. A read operation always returns a value with a timestamp greater
         or equal to the one of the previously read value
     Performance:
       ◦ Write – Each write operation requests a write on a (1,N) regular register
       ◦ Read - Each read operation requests a read on a (1,N) regular register
       ◦ NOTE: no more msg w.r.t. (1,1) regular register implementation
*[embedded images: img-055-200.png (198x64), img-055-201.png (198x64), img-055-202.png (67x84), img-055-203.png (67x84), img-055-204.png (40x53), img-055-205.png (40x53), img-055-206.png (88x52), img-055-207.png (88x52)]*

## Page 56 — <v ts> = <0, 0>
     <v ts> = <0, 0>
     wts=0
                    Write (5)
    pw
         wtsw=1                                                         Read()                    Write(v) WriteReturn()
                                                                                 ReadReturn(v)
                                      Read() -> 5
    pr
                                                     <v ts>r = <5, 1>
                                                                                   (1, 1) Atomic Register
                                                                        Read()                    Write(v) WriteReturn()
                 Write (<5, 1>)                                                   ReadReturn(v)
    pw
                                  Read() -> <5, 1>                                 (1, N) Regular Register
    pr

## Page 57 — <v ts> = <0, 0>
     <v ts> = <0, 0>
     wts=0
                                 Write (5)
    pw
         wtsw=1                                                   Read()                    Write(v) WriteReturn()
                                                                           ReadReturn(v)
                       Read() -> 5                 Read() -> 5
    pr
                            <v ts>r = <5, 1>
                                                                             (1, 1) Atomic Register
                                                                  Read()                    Write(v) WriteReturn()
                              Write (<5, 1>)                                ReadReturn(v)
    pw
                  Read() -> <5, 1>             Read() -> <0, 0>              (1, N) Regular Register
    pr

## Page 58 — (1,1)Atomic Register → (1,N) Atomic Register:
    (1,1)Atomic Register → (1,N) Atomic Register:
    Phase 2
                                        Read()                     Write(v)
                                                 ReadReturn(v)                WriteReturn()
                                                   (1, N) Atomic Register
                                        Read()                     Write(v) WriteReturn()
                                                  ReadReturn(v)
                                                        (1,
                                                    (1,(1,   !)Atomic
                                                                Atomic
                                                         1)!)Atomic    Register
                                                                      Register
                                                                    Register

## Page 59 — (1,1)Atomic Register → (1,N) Atomic Register:
    (1,1)Atomic Register → (1,N) Atomic Register:
    Phase 2

## Page 60 — (1,1)Atomic Register → (1,N) Atomic Register:
    (1,1)Atomic Register → (1,N) Atomic Register:
    Phase 2

## Page 61 — reader
                                                    reader
                                                                pw      pr1       pr2
                          Write (5)             writer
      pw                                             pw
                         Ackw=1 Ackw=2 Ackw=3                <5, 1>   <5, 1>   <5, 1>
      pr1                                           pr1
                                                    pr2
      pr2
                      Write (<5, 1>)
    pw - pw
               Write (<5, 1>)
    pw – pr1
               Write (<5, 1>)
    pw – pr2

## Page 62 — writer    reader pw       pr1       pr2
                                                                   writer    reader pw       pr1       pr2
                            Write (5)                                       pw    <5, 1>   <5, 1>   <5, 1>
      pw
                           Ackw=1 Ackw=2 Ackw=3                             pr1
      pr1                                                                         <5, 1>   <5, 1>   <5,1>
                                                                            pr2
                                                            Read()
      pr2
                                                     <v, ts>r2 = <5, 1>
                        Write (<5, 1>)
    pw - pw
                 Write (<5, 1>)
    pw – pr1
                                             Read() - >
                 Write (<5, 1>)               <5, 1>
    pw – pr2
                                            Read() -> <0, 0>
    pr1 – pr2
                                             Read() -> <0, 0>    Write (<5, 1>)
    pr2 – pr2
                                                                 Write (<5, 1>)
     pr2 – pr1
                                                                Write (<5, 1>)
    pr2 – pw

## Page 63 — writer    reader pw       pr1       pr2
                                                                       writer    reader pw       pr1       pr2
                                      Write (5)                                 pw    <5, 1>            <5, 1>
      pw
                          Ackw=1 Ackw=2                         Ackw=3          pr1
      pr1                                               Read() -> 5
                                                                                pr2   <5, 1>   <5, 1>   <5,1>
                              Read() -> 5
      pr2
                                                      <v, ts>r2 = <5, 1>
                                    Write (<5, 1>)
    pw - pw
                                     Write (<5, 1>)       Read() - >
    pw – pr1                                               <0, 0>
                 Write (<5, 1>)
    pw – pr2         Read() - >
                       <5, 1>
    pr1 – pr2    Read() -> <0, 0>
    pr2 – pr2    Read() -> <0, 0>   Write (<5, 1>)
                                                        Read() - >
     pr2 – pr1                      Write (<5, 1>)       <5, 1>
    pr2 – pw                        Write (<5, 1>)

## Page 64 — (1,1) Atomic Register→ (1,N) Atomic Register
    (1,1) Atomic Register→ (1,N) Atomic Register
     Correctness:
     Termination – from the termination of the (1,1) atomic register
     Validity – from the validity of the (1,1) atomic register.
    Ordering - Consider a write operation w1 which writes value v1 with timestamp s1. Let w2 be a write which
    precedes w1. Let v2 and s2 (s1 < s2) be the value and the timestamp corresponding to w2.
     Let assume that a read returns v2: by the algorithm, for each j in [1;N], pi has written (s2,v2) in readers[r; i;
    j].
    For the ordering property of the underlying (1,1) atomic registers, each successive read will return a value
    with timestamp greater or equal to s2. Then s1 cannot be returned.
     Performance:
         ◦ Write – each write operation on a (1,N) atomic register requests N write operationsi on the (1,1) atomic registers.
         ◦ Read – Each read operation on a (1,N) atomic register requests to read N (1,1) atomic registers and to write N (1,1)
           atomic registers.

## Page 65 — (1,N) Atomic Register: Fail-Stop Algorithm
    (1,N) Atomic Register: Fail-Stop Algorithm

## Page 66 — Read-Impose Write-All Algorithm
    Read-Impose Write-All Algorithm
    (1,N) Atomic Register
    The algorithm is a modified version of the Read-One Write-All (1,N)
    Regular Register
     IDEA: “the read operation writes”
     The algorithm is called “Read-Impose Write-All” because a read
    operation imposes to all correct processes to update their local copy of
    the register with the value read, unless they store a more recent value

## Page 67 — Read-Impose Write-All (1,N) Atomic Register
    Read-Impose Write-All (1,N) Atomic Register
                                   Read()                         Write(v) WriteReturn()
                                            ReadReturn(v)
                                                   (1, N) Atomic Register
                               BeBcast(m) BeBDeliver(m)     Crash(p)        send(m) Deliver(m)
                                       BeB                    P                  pp2p

## Page 68 — Read-Impose Write-All (1,N)
    Read-Impose Write-All (1,N)
    Atomic Register
                           Read() operation
                           Implementation
                           Write() operation
                           Implementation

## Page 69 — Correct = {p1, p2, p3, p4}                 Writeset={p2}
    Correct = {p1, p2, p3, p4}                 Writeset={p2}
    <Val, ts> =<0, 0>                                   Writeset={p2, p4}
                                                                Write (3)
                                  <3, 1>                                Writeset={p2, p3, p4}
                                           <val, ts>2=<3, 1>
                                             <val, ts>3=<3, 1>                          Read () -> 3
                                                                                   <3, 1>
                                                  Read () - >3
                       <val, ts>4=<3, 1>

## Page 70 — Read-Impose Write-All (1,N) Atomic Register
    Read-Impose Write-All (1,N) Atomic Register
     Correctness:
        ◦ Termination – as for the Read-One Write-All (1,N) Regular Register.
        ◦ Validity - as for Read-One Write-All (1,N) Regular Register.
        ◦ Ordering – to complete a read operation, the reader process has to be sure that every other
          process has in its local copy of the register a value with timestamp bigger or equal of the
          timestamp of the value read. In this way, any successive read could not return an older
          value.
     Performance:
        ◦ Write - a write requests at most 2N messages
        ◦ Read - a read requests at most 2N messages

## Page 71 — (1,N) Atomic Register: Fail-Silent Algorithm
    (1,N) Atomic Register: Fail-Silent Algorithm

## Page 72 — Read-Impose Write-Majority (1,N) Atomic Register
    Read-Impose Write-Majority (1,N) Atomic Register
    Failure model: crash
    A majority of correct processes is assumed.
    The algorithm is a variation of the Majority Voting (1,N) Regular
    Register
    IDEA: A read imposes to a majority of processes to have the
    value read
*[embedded images: img-072-208.png (96x62), img-072-209.png (96x62)]*

## Page 73 — Read-Impose Write-Majority (1,N) Atomic Register
    Read-Impose Write-Majority (1,N) Atomic Register
                                            Read()                   Write(v) WriteReturn()
                                                     ReadReturn(v)
                                                           Atomic Register
                                           BeBcast(m) BeBDeliver(m) send(m) Deliver(m)
                                                     BeB                     pp2p

## Page 74 — Read-Impose Write-Majority (1,N) Atomic Register
    Read-Impose Write-Majority (1,N) Atomic Register

## Page 75 — Read-Impose Write-Majority (1,N) Atomic Register
    Read-Impose Write-Majority (1,N) Atomic Register

## Page 76 — Read-Impose Write-Majority (1,N) Atomic Register
    Read-Impose Write-Majority (1,N) Atomic Register
     Correctness:
        ◦ Termination – as Majority Voting (1,N) Regular Register
        ◦ Validity – as Majority Voting (1,N) Regular Register.
        ◦ Ordering – due to the fact that the read imposes the write of the
          value read to a majority of processes and to the property of
          intersection of quorums.
     Performance:
        ◦ Write – at most 2N messages
        ◦ Read – at most 4N messages
*[embedded images: img-076-210.png (250x94), img-076-211.png (250x94), img-076-212.png (68x94), img-076-213.png (68x94)]*

## Page 77 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 4 - until Section 4.3
