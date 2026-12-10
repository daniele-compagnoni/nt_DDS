## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2026/2027
    INTRODUCTION

## Page 2 — General Information
    General Information
    • 9 CFU all in the first semester
     •   September 23rd – December 22nd
    • Instructors
     • Silvia Bonomi
       https://bonomi.diag.uniroma1.it
     • Andrea Vitaletti
       https://andreavitaletti.github.io
*[embedded images: img-002-000.png (256x202), img-002-001.png (140x140)]*

## Page 3 — General Information
    General Information
    Schedule
    ◦ Monday 12:00 - 14:00 room 29
    ◦ Wednesday 10:00 - 13:00 room 11
    ◦ Thursday 12:00 - 15:00 room 29
    ◦ all lectures will be in San Pietro in Vincoli, Via Eudossiana 18

## Page 4 — General Information
    General Information
    Course Material
     ◦ all the material will be made available on Google Classroom
     ◦ Classroom code:   jeskyplw
*[embedded images: img-004-002.png (1079x689), img-004-003.png (357x360)]*

## Page 5 — General Information
    General Information
    Material
    ◦ Main Textbooks
     ◦ C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and
       Secure Distributed Programming, Springer, 2011
        (Available for reference at the DIAG library)
    ◦ Scientific papers
    ◦ Supporting Slides
*[embedded images: img-005-003.png (200x215), img-005-004.png (200x215)]*

## Page 6 — General Information
    General Information
    Students' hours
     ◦ Request an appointment by email
       ◦ NOTE: use a proper subject to write your email
     ◦ Use classroom messages … the answer might help others
     ◦ For brief questions
       ◦ At the beginning/end of every lecture
       ◦ During breaks
    Where we are
     ◦ DIAG, Via Ariosto 25
       ◦ Silvia Bonomi: Room B114, 1st floor, B wing
       ◦ Andrea Vitaletti: Room B206, 2nd floor, B wing

## Page 7 — General Information
    General Information
    Exam
    ◦ The exam is made of a written test
    ◦ Questions may cover any topic
      contained in the final syllabus
      ◦ STAY TUNED: the final syllabus will be
        made available at the end of course,
        based on the topics we will manage to
        cover during lectures
*[embedded images: img-007-005.png (922x806)]*

## Page 8 — Distributed Systems
    Distributed Systems

## Page 9
*[embedded images: img-009-004.png (202x250), img-009-005.png (202x250), img-009-006.png (960x960)]*

## Page 10 — From concurrent to distributed
    From concurrent to distributed
    systems
    CONCURRENT SYSTEMS   DISTRIBUTED SYSTEMS
         Memory   CPU
                  CPU
                   CPU
*[embedded images: img-010-006.png (202x250), img-010-007.png (202x250), img-010-008.png (202x250), img-010-009.png (72x89), img-010-010.png (71x89), img-010-011.png (71x89), img-010-012.png (72x89), img-010-013.png (72x89), img-010-014.png (72x89), img-010-015.png (72x89), img-010-016.png (217x232), img-010-017.png (217x232)]*

## Page 11 — From concurrent to distributed
    From concurrent to distributed
    systems
    CONCURRENT SYSTEMS   DISTRIBUTED SYSTEMS
         Memory   CPU
                  CPU
                   CPU
*[embedded images: img-011-009.png (202x250), img-011-010.png (202x250), img-011-011.png (202x250), img-011-012.png (202x250), img-011-013.png (202x250), img-011-014.png (202x250), img-011-015.png (202x250), img-011-016.png (202x250), img-011-017.png (202x250), img-011-018.png (202x250), img-011-019.png (217x232), img-011-020.png (217x232), img-011-021.png (162x174), img-011-022.png (148x159), img-011-023.png (148x159), img-011-024.png (136x146), img-011-025.png (136x146), img-011-026.png (72x89), img-011-027.png (72x89), img-011-028.png (71x89), img-011-029.png (71x89), img-011-030.png (72x89), img-011-031.png (72x89), img-011-032.png (72x89), img-011-033.png (72x89)]*

## Page 12 — From concurrent to distributed
    From concurrent to distributed
    systems
    CONCURRENT SYSTEMS   DISTRIBUTED SYSTEMS
         Memory   CPU
                  CPU
                   CPU
*[embedded images: img-012-021.png (202x250), img-012-022.png (202x250), img-012-023.png (217x232), img-012-024.png (217x232), img-012-025.png (217x232), img-012-026.png (217x232), img-012-027.png (217x232), img-012-028.png (217x232), img-012-029.png (202x250), img-012-030.png (202x250), img-012-031.png (202x250), img-012-032.png (202x250), img-012-033.png (202x250), img-012-034.png (202x250), img-012-035.png (202x250), img-012-036.png (202x250)]*

## Page 13 — Definitions
            Definitions
              A distributed system is a set of spatially separate entities, each of these with
              a certain computational power that are able to communicate and to
              coordinate among themselves for reaching a common goal
                                                 A distributed system consists of a collection of autonomous
                                                  computers, connected through a network and distribution
                                         middleware, which enables computers to coordinate their activities
                                         and to share the resources of the system, so that users perceive the
                                                            system as a single, integrated computing facility
                                                                                        (Wolfgang Emmerich)
    A distributed system is a piece of software that
    ensures that a collection of independent
    computers appear to its users as a single coherent      A distributed system is one in which the failure of
    system                                                      a computer you didn't even know existed can
    (Maarten van Steen)                                                  render your own computer unusable
                                                                                              (Leslie Lamport)
*[embedded images: img-013-034.png (133x104), img-013-035.png (133x104), img-013-036.png (78x85), img-013-037.png (78x85), img-013-038.png (79x85), img-013-039.png (79x85), img-013-040.png (79x85), img-013-041.png (79x85), img-013-042.png (78x84), img-013-043.png (78x84), img-013-044.png (79x84), img-013-045.png (79x84), img-013-046.png (79x84), img-013-047.png (79x84), img-013-048.png (171x167), img-013-049.png (171x167)]*

## Page 14 — Common points across
    Common points across
    definitions
    • Set of entities/computes/machines
    • Communication, coordination, resource sharing
    • Common Goal
    • Appear as a single computing system
*[embedded images: img-014-037.png (900x704), img-014-038.png (900x704), img-014-039.png (217x232), img-014-040.png (217x232), img-014-041.png (217x232), img-014-042.png (217x232), img-014-043.png (217x232), img-014-044.png (217x232), img-014-045.png (217x232), img-014-046.png (217x232), img-014-047.png (217x232), img-014-048.png (217x232), img-014-049.png (217x232), img-014-050.png (217x232), img-014-051.png (301x167), img-014-052.png (301x167)]*

## Page 15 — Why Distributed Systems?
     Why Distributed Systems?
    1.       To Increase Performance
         ◦     To cope with the increasing demand of users in both processing power and data
               storage
         ◦     To reduce latency (users are spread all over the world and you want to provide
               them best user experience by reducing the response time)
    2.       To Build Dependable Services
         ◦     To cope with failures
*[embedded images: img-015-050.png (155x144), img-015-051.png (218x145), img-015-052.png (140x91), img-015-053.png (235x150), img-015-054.png (235x150), img-015-055.png (133x119), img-015-056.png (239x179)]*

## Page 16 — To cope with increasing
                           To cope with increasing
                           demand
    Surce:
    https://epoch.ai/publications/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year
*[embedded images: img-016-053.png (977x544), img-016-054.png (726x417)]*

## Page 17 — To reduce latency
           To reduce latency
    Source: https://newsletter.scalablethread.com/p/understanding-latency-in-distributed
*[embedded images: img-017-055.png (1456x1012), img-017-056.png (2048x1602)]*

## Page 18 — To cope with failures
              To cope with failures
    https://arpitbhayani.me/blogs/master-replica-replication/
*[embedded images: img-018-057.png (1200x628), img-018-058.png (610x286)]*

## Page 19 — Distributed Systems: examples
    Distributed Systems: examples
    Internet
*[embedded images: img-019-058.png (233x216), img-019-059.png (275x183), img-019-060.png (140x91), img-019-061.png (1252x798), img-019-062.png (1252x798), img-019-063.png (133x119), img-019-064.png (260x194), img-019-065.png (454x84), img-019-066.png (104x103), img-019-067.png (104x103), img-019-068.png (481x84), img-019-069.png (481x84), img-019-070.png (104x103), img-019-071.png (104x103)]*

## Page 20 — Both Distributed Systems, but
            Both Distributed Systems, but
            quite different, Why?
    Source: https://www.weetech.de/en/news-info/tester-abc/distributed-system-1/
*[embedded images: img-020-065.png (556x400), img-020-066.png (1000x667), img-020-072.png (78x85), img-020-073.png (78x85), img-020-074.png (79x85), img-020-075.png (79x85), img-020-076.png (79x85), img-020-077.png (79x85), img-020-078.png (78x84), img-020-079.png (78x84), img-020-080.png (79x84), img-020-081.png (79x84), img-020-082.png (79x84), img-020-083.png (79x84)]*

## Page 21 — Some relevant questions
    Some relevant questions
    ●   Are nodes known in advance?
    ●   Are nodes always active?
    ●   Can I guarantee messages arrive?
    ●   After how much time?
    ●   Can I guarantee message integrity?
    ●   Can I guarantee the origin of a message?
    ●   Can I order messages?
    ●   Can I expect malicious behaviors?
    ●   …
*[embedded images: img-021-067.png (556x400), img-021-068.png (1000x667)]*

## Page 22 — Distributed Systems
    Distributed Systems
    CHARACTERISTIC 1: Collection of autonomous computing elements
    CHALLENGES
     ◦ absence of a global clock
     ◦ group membership
      ◦ open groups vs closed groups
     ◦ overlay network
      ◦ structured vs unstructured
*[embedded images: img-022-084.png (563x328), img-022-085.png (563x328)]*

## Page 23 — Distributed Systems
    Distributed Systems
    CHARACTERISTIC 2: Single coherent system
     ◦ a distributed system is coherent if it behaves according to the expectations of its users
       ◦ the collection of nodes as a whole operates the same, no matter where, when, and how interaction between
         a user and the system takes place
    CHALLENGE
     ◦ Failures

## Page 24 — Middleware and distributed
    Middleware and distributed
    systems
    The distributed system
     ◦ Allows inter-process communication
       ◦ to components of a single distributed application to communicate with each other
       ◦ to different applications
     ◦ hides, as best and reasonably as possible, the differences in hardware and operating systems
       from each application
*[embedded images: img-024-069.png (1458x685), img-024-070.png (1458x685)]*

## Page 25 — Primary Goal: Overcome the
    Primary Goal: Overcome the
    limitation of centralized environment
    PROBLEMS
          Connectivity and Communication
            Synchronization
          Coordination
*[embedded images: img-025-071.png (311x221), img-025-072.png (1000x171), img-025-073.png (1000x171), img-025-074.png (306x306), img-025-075.png (306x306), img-025-076.png (1000x182), img-025-077.png (1000x182), img-025-078.png (306x306), img-025-079.png (306x306), img-025-080.png (1000x171), img-025-081.png (1000x171), img-025-082.png (306x306), img-025-083.png (306x306), img-025-086.png (506x287), img-025-087.png (506x287), img-025-088.png (300x278)]*

## Page 26 — Primary Goal: Overcome the
    Primary Goal: Overcome the
    limitation of centralized environment
    Coordination has to be implemented taking into account the following
    conditions that deviate from centralized systems:
       1.    Temporal (pipeline) and spatial concurrency (parallel)
       2.    No global Clock
       3.    Failures
       4.    Unpredictable latencies
    These limitations restrict the set of coordination problems we can be solve in a
    distributed setting
*[embedded images: img-026-084.png (217x232), img-026-085.png (217x232), img-026-086.png (217x232), img-026-087.png (217x232), img-026-088.png (217x232), img-026-089.png (217x232), img-026-090.png (217x232), img-026-091.png (217x232), img-026-092.png (217x232), img-026-093.png (217x232), img-026-094.png (217x232), img-026-095.png (217x232)]*

## Page 27 — Trends in Distributed Systems
    Trends in Distributed Systems
    Distributed systems are undergoing a period of significant change, and this can
    be traced back to several influential trends:
     ◦ the emergence of pervasive networking technology
     ◦ the emergence of ubiquitous computing coupled with the desire to support user
       mobility in distributed systems
     ◦ the increasing demand for multimedia services
     ◦ the view of distributed systems as a utility

## Page 28 — Pervasive networking and the
                 Pervasive networking and the
                 modern Internet
                   CHARACTERISTICS
                     ◦ Scale
                     ◦ Heterogeneity in
                         ◦ Devices (e.g. servers, workstations, tiny devices)
                         ◦ Communication Protocols (wired vs wireless)
                         ◦ Available services
                     ◦ Absence of time and space limitation to connection requests
    Figure taken from Couloris, Dollimore, Kindberg, Blair Distributed Systems: Concepts and Design, 5th Edition
*[embedded images: img-028-096.png (1308x764), img-028-097.png (1308x764)]*

## Page 29 — Mobile and Ubiquitous
    Mobile and Ubiquitous
    Computing
    Mobile computing is the performance of computing tasks while the user is on the
    move, or visiting places other than their usual environment
    Ubiquitous computing is the harnessing of many small, cheap computational
    devices that are present in users’ physical environments, including the home,
    office and even natural settings
    COMMON PROBLEMS
     ◦ System scale
     ◦ Dynamicity in the system
     ◦ Heterogeneity of participants
     ◦ Security Issues
*[embedded images: img-029-089.png (200x190), img-029-090.png (200x190), img-029-091.png (131x100), img-029-092.png (131x100), img-029-093.png (200x190), img-029-094.png (200x190), img-029-095.png (148x100), img-029-096.png (148x100), img-029-097.png (367x106), img-029-098.png (367x106), img-029-099.png (58x75), img-029-100.png (58x75), img-029-101.png (73x68), img-029-102.png (73x68)]*

## Page 30 — Distributed Multimedia Systems
    Distributed Multimedia Systems
    Multimedia support is the ability of a system to support a range of media types in
    an integrated manner
     ◦ It should be able to perform the same functions for continuous media types such as
       audio and video
    CHALLENGES
     ◦ Temporal dimension
     ◦ Quality of Service is a strong requirement
*[embedded images: img-030-103.png (57x75), img-030-104.png (57x75), img-030-105.png (73x68), img-030-106.png (73x68), img-030-107.png (58x75), img-030-108.png (58x75), img-030-109.png (72x68), img-030-110.png (72x68)]*

## Page 31 — Distributed computing as a utility
                 Distributed computing as a utility
                 CLOUD COMPUTING
                    ◦ IaaS
                    ◦ PaaS
                    ◦ SaaS
    Figure taken from Couloris, Dollimore, Kindberg, Blair Distributed Systems: Concepts and Design, 5th Edition
*[embedded images: img-031-098.png (1327x753), img-031-099.png (1327x753), img-031-100.png (300x278), img-031-111.png (537x91), img-031-112.png (537x91), img-031-113.png (360x88), img-031-114.png (360x88), img-031-115.png (537x91), img-031-116.png (537x91), img-031-117.png (360x88), img-031-118.png (360x88), img-031-119.png (537x91), img-031-120.png (537x91), img-031-121.png (360x88), img-031-122.png (360x88), img-031-123.png (537x90), img-031-124.png (537x90), img-031-125.png (360x87), img-031-126.png (360x87), img-031-127.png (537x90), img-031-128.png (537x90), img-031-129.png (360x87), img-031-130.png (360x87)]*

## Page 32 — Data Centers
           Data Centers
    https://www.parkplacetechnologies.com/blog/data-center-network-architecture/
*[embedded images: img-032-101.png (820x350), img-032-131.png (537x133), img-032-132.png (537x133), img-032-133.png (360x130), img-032-134.png (360x130)]*

## Page 33 — Data Centers
           Data Centers
    https://www.parkplacetechnologies.com/blog/data-center-network-architecture/
*[embedded images: img-033-102.png (1456x1135), img-033-103.png (1456x1135), img-033-104.png (1721x1135), img-033-105.png (1721x1135), img-033-135.png (188x79), img-033-136.png (188x79), img-033-137.png (81x58), img-033-138.png (81x58), img-033-139.png (188x79), img-033-140.png (188x79), img-033-141.png (82x58), img-033-142.png (82x58), img-033-143.png (188x79), img-033-144.png (188x79), img-033-145.png (97x58), img-033-146.png (97x58), img-033-147.png (120x79), img-033-148.png (120x79), img-033-149.png (99x58), img-033-150.png (99x58), img-033-151.png (144x71), img-033-152.png (144x71), img-033-153.png (128x58), img-033-154.png (128x58)]*

## Page 34 — Blockchain
                 Blockchain
                A prominent very challenging distributed system used to discuss relevant issues
    https://www.researchgate.net/figure/Transaction-flow-in-a-Blockchain_fig1_342012510
*[embedded images: img-034-106.png (850x424), img-034-155.png (445x95), img-034-156.png (445x95), img-034-157.png (255x115), img-034-158.png (255x115), img-034-159.png (445x95), img-034-160.png (445x95), img-034-161.png (255x115), img-034-162.png (255x115), img-034-163.png (445x95), img-034-164.png (445x95), img-034-165.png (255x115), img-034-166.png (255x115), img-034-167.png (445x95), img-034-168.png (445x95), img-034-169.png (255x115), img-034-170.png (255x115)]*

## Page 35 — Dependability
    Dependability
*[embedded images: img-035-171.png (156x69), img-035-172.png (156x69), img-035-173.png (156x69), img-035-174.png (156x69), img-035-175.png (156x69), img-035-176.png (156x69), img-035-177.png (156x69), img-035-178.png (156x69), img-035-179.png (156x69), img-035-180.png (156x69), img-035-181.png (156x69), img-035-182.png (156x69), img-035-183.png (156x69), img-035-184.png (156x69), img-035-185.png (156x69), img-035-186.png (156x69), img-035-187.png (98x54), img-035-188.png (98x54), img-035-189.png (98x54), img-035-190.png (98x54), img-035-191.png (98x54), img-035-192.png (98x54)]*

## Page 36 — Dependability Definition
    Dependability Definition
             Such other systems are called
                     Environment
                                                A system is an entity that interacts with other
                                                    entities, i.e., other systems, including
                                                hardware, software, humans, and the physical
                                                      world with its natural phenomena.
     Dependability is the ability of a system to deliver a service that can justifiably
                                         be trusted
*[embedded images: img-036-193.png (775x53), img-036-194.png (775x53), img-036-195.png (65x66), img-036-196.png (65x66), img-036-197.png (736x54), img-036-198.png (736x54), img-036-199.png (66x65), img-036-200.png (66x65), img-036-201.png (714x53), img-036-202.png (714x53), img-036-203.png (65x66), img-036-204.png (65x66), img-036-205.png (707x54), img-036-206.png (707x54), img-036-207.png (65x65), img-036-208.png (65x65), img-036-209.png (714x53), img-036-210.png (714x53), img-036-211.png (65x66), img-036-212.png (65x66), img-036-213.png (736x54), img-036-214.png (736x54), img-036-215.png (66x65), img-036-216.png (66x65), img-036-217.png (775x53), img-036-218.png (775x53), img-036-219.png (65x66), img-036-220.png (65x66)]*

## Page 37 — An Alternative Dependability
    An Alternative Dependability
    Definition
      Dependability is the ability of a system to avoid service failures that are more
                      frequent and more severe than is acceptable
    A service failure (or simply failure) is an event that occurs when the delivered
    service deviates from correct service
     ◦ A correct service is delivered when the service implements its functional specification
       in terms of
       ◦ functionality
       ◦ performance
*[embedded images: img-037-221.png (244x197), img-037-222.png (244x197), img-037-223.png (171x187), img-037-224.png (171x187)]*

## Page 38 — Service Failure
    Service Failure
                        FAILURE
            Correct                 Incorrect
            Service                  Service
                      RESTORATION
*[embedded images: img-038-107.png (593x561), img-038-108.png (593x561), img-038-109.png (593x561), img-038-110.png (593x561), img-038-111.png (1000x284), img-038-112.png (1000x284), img-038-113.png (164x216), img-038-114.png (164x216), img-038-115.png (167x155), img-038-116.png (167x155), img-038-225.png (189x188), img-038-226.png (189x188), img-038-227.png (86x86), img-038-228.png (86x86), img-038-229.png (188x188), img-038-230.png (188x188), img-038-231.png (85x71), img-038-232.png (85x71), img-038-233.png (188x188), img-038-234.png (188x188), img-038-235.png (374x204), img-038-236.png (374x204), img-038-237.png (378x184), img-038-238.png (378x184), img-038-239.png (374x204), img-038-240.png (374x204), img-038-241.png (357x184), img-038-242.png (357x184), img-038-243.png (313x110), img-038-244.png (313x110), img-038-245.png (231x110), img-038-246.png (231x110), img-038-247.png (313x111), img-038-248.png (313x111), img-038-249.png (221x84), img-038-250.png (221x84), img-038-251.png (312x90), img-038-252.png (312x90), img-038-253.png (224x105), img-038-254.png (224x105)]*

## Page 39 — Service Failure
    Service Failure
         SERVICE OUTAGE            SERVICE OUTAGE    time
                          PROBLEM
              How to design, develop and deploy a
             system that is dependable and secure?
*[embedded images: img-039-117.png (164x216), img-039-118.png (164x216), img-039-119.png (167x155), img-039-120.png (167x155), img-039-121.png (164x216), img-039-122.png (164x216), img-039-123.png (167x155), img-039-124.png (167x155), img-039-255.png (660x84), img-039-256.png (660x84), img-039-257.png (218x81), img-039-258.png (218x81), img-039-259.png (660x85), img-039-260.png (660x85), img-039-261.png (218x82), img-039-262.png (218x82), img-039-263.png (660x84), img-039-264.png (660x84), img-039-265.png (218x81), img-039-266.png (218x81), img-039-267.png (660x84), img-039-268.png (660x84), img-039-269.png (218x81), img-039-270.png (218x81), img-039-271.png (660x85), img-039-272.png (660x85), img-039-273.png (218x82), img-039-274.png (218x82), img-039-275.png (660x84), img-039-276.png (660x84), img-039-277.png (218x81), img-039-278.png (218x81)]*

## Page 40 — Dependability Attributes (or
    Dependability Attributes (or
    requirements)
        Availability            Readiness of correct service
        Reliability             Continuity of correct service
                        Absence of catastrophic consequences on the
          Safety               user(s) and the environment
         Integrity        Absence of improper system alterations
      Maintainability   Ability to undergo modifications and repairs
*[embedded images: img-040-125.png (1000x163), img-040-126.png (1000x163), img-040-127.png (1000x239), img-040-128.png (1000x239), img-040-129.png (1000x163), img-040-130.png (1000x163), img-040-131.png (1000x239), img-040-132.png (1000x239), img-040-133.png (1000x163), img-040-134.png (1000x163), img-040-135.png (1000x239), img-040-136.png (1000x239), img-040-137.png (1000x163), img-040-138.png (1000x163), img-040-139.png (1000x239), img-040-140.png (1000x239), img-040-141.png (1000x163), img-040-142.png (1000x163), img-040-143.png (1000x239), img-040-144.png (1000x239), img-040-279.png (360x111), img-040-280.png (360x111), img-040-281.png (360x110), img-040-282.png (360x110), img-040-283.png (360x110), img-040-284.png (360x110), img-040-285.png (313x91), img-040-286.png (313x91), img-040-287.png (202x96), img-040-288.png (202x96), img-040-289.png (303x165), img-040-290.png (303x165), img-040-291.png (227x135), img-040-292.png (227x135)]*

## Page 41 — Secondary Dependability
    Secondary Dependability
    Attributes
                    Dependability with respect to external faults
       Robustness    which characterizes a system reaction to a
                              specific class of faults
*[embedded images: img-041-145.png (1000x241), img-041-146.png (1000x241), img-041-147.png (1000x356), img-041-148.png (1000x356), img-041-293.png (361x111), img-041-294.png (361x111), img-041-295.png (361x110), img-041-296.png (361x110), img-041-297.png (361x110), img-041-298.png (361x110), img-041-299.png (303x165), img-041-300.png (303x165), img-041-301.png (227x135), img-041-302.png (227x135)]*

## Page 42 — Failures, Errors and Faults
    Failures, Errors and Faults
    OBSERVATION: having a service failure means that there exists at least a
    deviation of the system behaviour from the correct service state.
    The deviation from the correct state is called an error
    The adjudged or hypothesized cause of an error is called a fault
     ◦ A Fault can be internal or external of a system
       Fault            Causes               Error       Generates        Failure
*[embedded images: img-042-149.png (557x229), img-042-150.png (557x229), img-042-151.png (557x229), img-042-152.png (557x229), img-042-153.png (557x229), img-042-154.png (557x229), img-042-155.png (353x229), img-042-156.png (353x229), img-042-157.png (425x205), img-042-158.png (425x205), img-042-303.png (296x69), img-042-304.png (296x69), img-042-305.png (289x63), img-042-306.png (289x63), img-042-307.png (199x79), img-042-308.png (199x79), img-042-309.png (294x66), img-042-310.png (294x66), img-042-311.png (293x67), img-042-312.png (293x67), img-042-313.png (296x69), img-042-314.png (296x69), img-042-315.png (290x63), img-042-316.png (290x63), img-042-317.png (167x79), img-042-318.png (167x79), img-042-319.png (294x67), img-042-320.png (294x67), img-042-321.png (296x69), img-042-322.png (296x69), img-042-323.png (288x63), img-042-324.png (288x63), img-042-325.png (240x78), img-042-326.png (240x78)]*

## Page 43 — The Means to Attain
        The Means to Attain
        Dependability
    Fault Prevention    Prevent the occurrence or introduction of faults
                                                                           Aim to provide the
                                                                           ability to deliver a
                                                                           service that can be
                                                                           trusted
    Fault Tolerance     Avoid service failures in the presence of faults
     Fault Removal         Reduce the number and severity of faults
                                                                           Aim to justify that the
                                                                           system is likely to meet its
                                                                           functional, dependability
                            Estimate the present number, the future        and security requirements
    Fault Forecasting   incidence and the likely consequences of faults
*[embedded images: img-043-159.png (1000x211), img-043-160.png (1000x211), img-043-161.png (757x339), img-043-162.png (757x339), img-043-163.png (1000x211), img-043-164.png (1000x211), img-043-165.png (757x339), img-043-166.png (757x339), img-043-167.png (1000x211), img-043-168.png (1000x211), img-043-169.png (757x339), img-043-170.png (757x339), img-043-171.png (1000x211), img-043-172.png (1000x211), img-043-173.png (757x339), img-043-174.png (757x339), img-043-327.png (76x67), img-043-328.png (76x67), img-043-329.png (259x199), img-043-330.png (259x199), img-043-331.png (239x292), img-043-332.png (239x292), img-043-333.png (58x86), img-043-334.png (58x86), img-043-335.png (76x93), img-043-336.png (76x93), img-043-337.png (295x207), img-043-338.png (295x207), img-043-339.png (206x109), img-043-340.png (206x109), img-043-341.png (76x94), img-043-342.png (76x94), img-043-343.png (58x86), img-043-344.png (58x86), img-043-345.png (76x94), img-043-346.png (76x94), img-043-347.png (58x87), img-043-348.png (58x87), img-043-349.png (76x94), img-043-350.png (76x94), img-043-351.png (58x86), img-043-352.png (58x86), img-043-353.png (76x93), img-043-354.png (76x93), img-043-355.png (58x87), img-043-356.png (58x87), img-043-357.png (71x104), img-043-358.png (71x104)]*

## Page 44 — https://ivctechnologies.com/2017/08/29/reactive-preventive-predictive-maintenance/
    https://ivctechnologies.com/2017/08/29/reactive-preventive-predictive-maintenance/
*[embedded images: img-044-175.png (800x551), img-044-359.png (238x435), img-044-360.png (238x435), img-044-361.png (259x443), img-044-362.png (259x443), img-044-363.png (75x93), img-044-364.png (75x93), img-044-365.png (75x94), img-044-366.png (75x94), img-044-367.png (75x94), img-044-368.png (75x94), img-044-369.png (58x86), img-044-370.png (58x86), img-044-371.png (88x130), img-044-372.png (88x130), img-044-373.png (88x130), img-044-374.png (88x130), img-044-375.png (88x130), img-044-376.png (88x130), img-044-377.png (88x130), img-044-378.png (88x130), img-044-379.png (57x217), img-044-380.png (57x217), img-044-381.png (58x127), img-044-382.png (58x127), img-044-383.png (58x51), img-044-384.png (58x51), img-044-385.png (58x87), img-044-386.png (58x87), img-044-387.png (58x86), img-044-388.png (58x86), img-044-389.png (296x207), img-044-390.png (296x207), img-044-391.png (206x110), img-044-392.png (206x110), img-044-393.png (67x66), img-044-394.png (67x66), img-044-395.png (67x67), img-044-396.png (67x67), img-044-397.png (67x66), img-044-398.png (67x66), img-044-399.png (67x67), img-044-400.png (67x67)]*

## Page 45 — Threats to Dependability during
             Threats to Dependability during
             its life cycle
             THE LIFE CYCLE OF A SYSTEM CONSISTS OF TWO MAIN PHASES
                   USE                                                         DEVELOPMENT
                                                                                                        Initial Idea &
    Review          Maintenance        Deployment   Testing      Development        Design   Analysis   Requirement
                                                                                                          Elicitation
                  Service
                  Delivery                                    DEVELOPMENT FAULTS MAY BE
                                                              INTRODUCED INTO THE SYSTEM BY THE
                                                              ENVIRONMENT
                                                                ◦ i.e., physical world, human
        Service              Service
                                                                  developers, development tools,
       Shutdown              Outage                               production and test facilities.
*[embedded images: img-045-176.png (464x200), img-045-177.png (464x200), img-045-178.png (464x200), img-045-179.png (464x200), img-045-180.png (464x200), img-045-181.png (464x200), img-045-182.png (464x200), img-045-183.png (464x200), img-045-184.png (464x200), img-045-185.png (464x200), img-045-186.png (464x200), img-045-187.png (464x200), img-045-188.png (464x200), img-045-189.png (464x200), img-045-190.png (464x200), img-045-191.png (464x200), img-045-192.png (289x157), img-045-193.png (289x157), img-045-194.png (289x157), img-045-195.png (289x157), img-045-196.png (289x157), img-045-197.png (289x157), img-045-403.png (66x67), img-045-404.png (66x67)]*

## Page 46 — Dependable Distributed Systems
    Dependable Distributed Systems
    Characteristics and Challenges
      Heterogeneity
         Openness
          Security
           Scalability
          Fault Tolerance
         Concurrency
      Transparency
*[embedded images: img-046-198.png (1000x67), img-046-199.png (1000x67), img-046-200.png (192x192), img-046-201.png (192x192), img-046-202.png (1000x71), img-046-203.png (1000x71), img-046-204.png (192x192), img-046-205.png (192x192), img-046-206.png (1000x73), img-046-207.png (1000x73), img-046-208.png (192x192), img-046-209.png (192x192), img-046-210.png (1000x74), img-046-211.png (1000x74), img-046-212.png (192x192), img-046-213.png (192x192), img-046-214.png (1000x73), img-046-215.png (1000x73), img-046-216.png (192x192), img-046-217.png (192x192), img-046-218.png (1000x71), img-046-219.png (1000x71), img-046-220.png (192x192), img-046-221.png (192x192), img-046-222.png (1000x67), img-046-223.png (1000x67), img-046-224.png (192x192), img-046-225.png (192x192), img-046-405.png (652x93), img-046-406.png (652x93), img-046-407.png (260x90), img-046-408.png (260x90), img-046-409.png (652x92), img-046-410.png (652x92), img-046-411.png (260x89), img-046-412.png (260x89), img-046-413.png (652x93), img-046-414.png (652x93), img-046-415.png (260x90), img-046-416.png (260x90), img-046-417.png (652x93), img-046-418.png (652x93), img-046-419.png (260x90), img-046-420.png (260x90), img-046-421.png (66x58), img-046-422.png (66x58)]*

## Page 47 — Heterogeneity
    Heterogeneity
    Heterogeneity impacts at different layers
     ◦ Networks
     ◦ Hardware
     ◦ Operating Systems
     ◦ Programming Language
     ◦ Implementations from different Developers
    SOLUTIONS                                                         Many
                                                                  technological
     ◦ Middleware (from RPC to Service oriented Architectures)
                                                                 aspects will be
     ◦ Mobile code and Virtual Machine                              Studied in
                                                                    Software
                                                                   Engineering
*[embedded images: img-047-226.png (722x583), img-047-227.png (722x583), img-047-423.png (657x106), img-047-424.png (657x106), img-047-425.png (131x131), img-047-426.png (131x131), img-047-427.png (622x106), img-047-428.png (622x106), img-047-429.png (131x131), img-047-430.png (131x131), img-047-431.png (657x106), img-047-432.png (657x106), img-047-433.png (131x131), img-047-434.png (131x131)]*

## Page 48 — Openness
           Openness
                Openness is the capability of a system to be extended and re-implemented
                   Specification                    Interface                         Openness
    A specification of a service/component      An Interface describes:                 High-level interfaces
    is well-formed if it is :                    • the syntax and the semantic of a      will be part of DDS
     • Complete i.e., everything related to          service/component
        the behaviour has been specified         • available functions/services
     • Neutral i.e., it does not offer any       • input parameters, exceptions         Technological aspects
        detail on a possible implementation     It can be realized through an IDL         will be Studied in
                        How to work with                                                Software Engineering
                       specifications will be
                              part of DDS
*[embedded images: img-048-228.png (560x560), img-048-229.png (560x560), img-048-230.png (253x253), img-048-231.png (253x253), img-048-232.png (560x560), img-048-233.png (560x560), img-048-234.png (253x207), img-048-235.png (253x207), img-048-236.png (560x560), img-048-237.png (560x560), img-048-238.png (1000x545), img-048-239.png (1000x545), img-048-240.png (1000x545), img-048-241.png (1000x545), img-048-242.png (931x324), img-048-243.png (931x324), img-048-244.png (931x324), img-048-245.png (931x324), img-048-246.png (931x263), img-048-247.png (931x263), img-048-435.png (152x81), img-048-436.png (152x81)]*

## Page 49 — Openess
     Openess
                       Capability of two systems to cooperate by using services/components
    Interoperability    specified by a common standard
                       Capability of a service/component implemented on a distributed system A
      Portability      to work on a system B without doing any modification
                       Capability of a system to configure/ orchestrate components developed by
       Flexibility     various programmers
                       Capability of a distributed system of adding components/services and be
    Add-on Features    integrating in a running system
                       Capability of a system to evolve in time (e.g., leaving active two different
      Evolvability     version of the same service)
                       Capability of a system to reconfigure, to manage itself without human
         Self-*        intervention
*[embedded images: img-049-248.png (1000x123), img-049-249.png (1000x123), img-049-250.png (650x239), img-049-251.png (650x239), img-049-252.png (1000x123), img-049-253.png (1000x123), img-049-254.png (650x239), img-049-255.png (650x239), img-049-256.png (1000x123), img-049-257.png (1000x123), img-049-258.png (650x239), img-049-259.png (650x239), img-049-260.png (1000x123), img-049-261.png (1000x123), img-049-262.png (650x239), img-049-263.png (650x239), img-049-264.png (1000x123), img-049-265.png (1000x123), img-049-266.png (650x239), img-049-267.png (650x239), img-049-268.png (1000x123), img-049-269.png (1000x123), img-049-270.png (650x239), img-049-271.png (650x239), img-049-437.png (152x81), img-049-438.png (152x81), img-049-439.png (66x57), img-049-440.png (66x57)]*

## Page 50 — Security
    Security
                                 Absence of unauthorized disclosure of
      Confidentiality                         information
           Integrity           Absence of unauthorized system alterations
         Availability            Availability for authorized actions only
                                                                   You will study how to
      DDS will look at these                                        technically manage
       attributes from the                                              security in
      design point of view                                         Cybersecurity course
*[embedded images: img-050-272.png (1000x303), img-050-273.png (1000x303), img-050-274.png (1000x303), img-050-275.png (1000x303), img-050-276.png (1000x303), img-050-277.png (1000x303), img-050-278.png (931x263), img-050-279.png (931x263), img-050-280.png (901x488), img-050-281.png (901x488), img-050-441.png (775x53), img-050-442.png (775x53), img-050-443.png (65x66), img-050-444.png (65x66), img-050-445.png (736x54), img-050-446.png (736x54), img-050-447.png (66x65), img-050-448.png (66x65), img-050-449.png (714x53), img-050-450.png (714x53), img-050-451.png (65x66), img-050-452.png (65x66), img-050-453.png (707x54), img-050-454.png (707x54), img-050-455.png (65x65), img-050-456.png (65x65), img-050-457.png (714x53), img-050-458.png (714x53), img-050-459.png (65x66), img-050-460.png (65x66), img-050-461.png (736x54), img-050-462.png (736x54), img-050-463.png (66x65), img-050-464.png (66x65), img-050-465.png (775x53), img-050-466.png (775x53), img-050-467.png (65x66), img-050-468.png (65x66), img-050-471.png (46x45), img-050-472.png (46x45), img-050-475.png (58x45), img-050-476.png (58x45), img-050-479.png (46x45), img-050-480.png (46x45), img-050-483.png (58x45), img-050-484.png (58x45), img-050-487.png (58x45), img-050-488.png (58x45), img-050-491.png (47x45), img-050-492.png (47x45), img-050-495.png (58x45), img-050-496.png (58x45), img-050-499.png (58x45), img-050-500.png (58x45), img-050-503.png (58x46), img-050-504.png (58x46), img-050-507.png (46x46), img-050-508.png (46x46)]*

## Page 51 — Secondary Security Attributes
    Secondary Security Attributes
                         Availability and integrity of the identity of the
      Accountability           person who performed an operation
                         Integrity of a message content and origin, and
       Authenticity      possibly of some other information, such as the
                                         time of emission
                         availability and integrity of the identity of the
     Non-repudiability      sender of a message or of the receiver
                                                                You will study how to
                                                                 technically manage
                                                                     security in
                                                                Cybersecurity course
*[embedded images: img-051-282.png (1000x303), img-051-283.png (1000x303), img-051-284.png (1000x303), img-051-285.png (1000x303), img-051-286.png (1000x303), img-051-287.png (1000x303), img-051-288.png (901x488), img-051-289.png (901x488)]*

## Page 52 — Dependability & Security
        Dependability & Security
                    Maintainability
                      Reliability
    Dependability       Safety
                       Integrity
                      Availability    Security
                    Confidentiality
*[embedded images: img-052-290.png (879x199), img-052-291.png (879x199), img-052-292.png (861x182), img-052-293.png (861x182), img-052-294.png (875x195), img-052-295.png (875x195), img-052-296.png (875x195), img-052-297.png (875x195), img-052-298.png (879x199), img-052-299.png (879x199), img-052-300.png (861x182), img-052-301.png (861x182), img-052-302.png (875x195), img-052-303.png (875x195), img-052-304.png (879x199), img-052-305.png (879x199), img-052-306.png (855x182), img-052-307.png (855x182)]*

## Page 53 — Scalability
    Scalability
    A system is scalable if it remains running with adequate performance even if
     the number of resources and/or the number of users grow up of orders of
                                       magnitude
                       Centralization is against scalability
                                                                      APPLICATION/
                               COMMUNICATION                            SERVICE
                                  NETWORK
                                  (Internet)
*[embedded images: img-053-308.png (820x694), img-053-309.png (820x694), img-053-310.png (771x588), img-053-311.png (771x588), img-053-312.png (709x868), img-053-313.png (709x868), img-053-314.png (247x204), img-053-315.png (247x204), img-053-316.png (202x250), img-053-317.png (202x250), img-053-318.png (879x615), img-053-319.png (879x615), img-053-320.png (202x250), img-053-321.png (202x250), img-053-322.png (247x204), img-053-323.png (247x204), img-053-324.png (202x250), img-053-325.png (202x250), img-053-326.png (247x204), img-053-327.png (247x204), img-053-328.png (202x250), img-053-329.png (202x250), img-053-330.png (247x204), img-053-331.png (247x204), img-053-332.png (202x250), img-053-333.png (202x250), img-053-334.png (247x204), img-053-335.png (247x204), img-053-336.png (880x880), img-053-337.png (880x880)]*

## Page 54 — Scalability
    Scalability
              THE SOLUTION IS IN REPLICATION
                                               APPLICATION/
                                                 SERVICE
                    COMMUNICATION
                       NETWORK
                       (Internet)
*[embedded images: img-054-338.png (547x1000), img-054-339.png (547x1000), img-054-340.png (584x1000), img-054-341.png (584x1000), img-054-342.png (202x250), img-054-343.png (202x250), img-054-344.png (202x250), img-054-345.png (202x250), img-054-346.png (202x250), img-054-347.png (202x250), img-054-348.png (247x204), img-054-349.png (247x204), img-054-350.png (880x880), img-054-351.png (880x880), img-054-352.png (880x880), img-054-353.png (880x880), img-054-354.png (880x880), img-054-355.png (880x880), img-054-356.png (880x880), img-054-357.png (880x880), img-054-358.png (174x645), img-054-359.png (174x645), img-054-360.png (174x376), img-054-361.png (174x376), img-054-362.png (240x210), img-054-363.png (240x210), img-054-364.png (247x204), img-054-365.png (247x204), img-054-366.png (247x204), img-054-367.png (247x204), img-054-368.png (879x615), img-054-369.png (879x615), img-054-370.png (384x384), img-054-371.png (384x384), img-054-372.png (384x384), img-054-373.png (384x384), img-054-374.png (384x384), img-054-375.png (384x384), img-054-376.png (384x384), img-054-377.png (384x384)]*

## Page 55 — Scalability
    Scalability
      REPLICATION ISSUES
       ◦ Service
        ◦ Coordination Problems
       ◦ Data
        ◦ Consistency Problems
       ◦ Computation
        ◦ No node has the current state of the whole system
        ◦ Nodes base their decisions on data they own
        ◦ A failure of a node should not compromise the goal of the algorithm
*[embedded images: img-055-378.png (880x880), img-055-379.png (880x880), img-055-380.png (384x384), img-055-381.png (384x384)]*

## Page 56 — Scalability
    Scalability
    The project of a scalable system shows four main problems
      System Dynamicity       • Adding/removing servers/processes on-the-fly
      Check performance       • Servers/processes have not to interact with all application’ users
           metrics            • Employ algorithms that do not require to use the entire set of data
     Using carefully scarce
                            • e.g., battery drain in embedded systems
           resource
     Avoiding bottlenecks • e.g., Centralized vs distributed DNS
              Note that deployments can impose (for security or business requirements) centralized
                                      solutions under several conditions
*[embedded images: img-056-382.png (1000x137), img-056-383.png (1000x137), img-056-384.png (773x263), img-056-385.png (773x263), img-056-386.png (1000x137), img-056-387.png (1000x137), img-056-388.png (773x263), img-056-389.png (773x263), img-056-390.png (1000x137), img-056-391.png (1000x137), img-056-392.png (773x263), img-056-393.png (773x263), img-056-394.png (1000x137), img-056-395.png (1000x137), img-056-396.png (773x263), img-056-397.png (773x263), img-056-398.png (820x694), img-056-399.png (820x694)]*

## Page 57 — Concurrency
    Concurrency
         Multiple access to shared resources
         • If clients invoke concurrently read and write methods on a
           shared variable, which value returns each read?
             Coordination
         Synchronization
*[embedded images: img-057-400.png (1000x159), img-057-401.png (1000x159), img-057-402.png (389x388), img-057-403.png (389x388), img-057-404.png (1000x168), img-057-405.png (1000x168), img-057-406.png (388x388), img-057-407.png (388x388), img-057-408.png (1000x159), img-057-409.png (1000x159), img-057-410.png (389x388), img-057-411.png (389x388)]*

## Page 58 — Transparency
    Transparency
                                 access remote and local resources with the same
                     Access                        operations
                                   access resources without knowing their physical
                    Location                           location
                                    run concurrently on shared resources without
                   Concurrency             interfering among themselves
    Transparency
                                   mask failures in order that users can complete
                     Failures            remaining requested operations
                                  move resources and users without influencing
                    Mobility               operation issued by users
                   Performance   allow system reconfiguration changing the load
*[embedded images: img-058-412.png (450x237), img-058-413.png (450x237)]*

## Page 59 — “Simple” Models to deal with
    “Simple” Models to deal with
    complexity
*[embedded images: img-059-414.png (250x102), img-059-415.png (250x102), img-059-416.png (232x264)]*

## Page 60 — Transparency
    Transparency
                                                                access remote and local resources with the same
                                    Access                                        operations
                                                                         d  o  na    e ct knowing their physical
                                   Location
                                                                  accesseresources
                                                                     a s        r  p
                                                                                   without
                                                                                 es location
                                                                 n b        t hi
                                                          l u t io        e  w       em
                                                      s o           r ov         syst
                                                o f a        i m  p         e d
                                            n ce lway      s         run
                                                                     ra li z
                                                                           concurrently  on shared resources without
                            Concurrency
                                    r     a
                                      m ot a                   en  t           interfering among themselves
                                fo                       a   c
    Transparency           Per stem n ed on
                           e d sy n bas
                     ib u t          t
                               Failuresi o                           mask failures in order that users can complete
                   r             l u
               dist to a so
                                                                              remaining requested operations
                                                                  move resources and users without influencing
                                   Mobility                                operation issued by users
                                 Performance                     allow system reconfiguration changing the load
*[embedded images: img-060-417.png (450x237), img-060-418.png (450x237), img-060-419.png (820x694), img-060-420.png (820x694)]*

## Page 61 — What will you learn?
    What will you learn?
      Heterogeneity              SE
         Openness           SE   DDS
          Security          CS   DDS
           Scalability           DDS
          Fault Tolerance        DDS
         Concurrency             DDS
      Transparency          SE   DDS
*[embedded images: img-061-421.png (1000x67), img-061-422.png (1000x67), img-061-423.png (192x192), img-061-424.png (192x192), img-061-425.png (1000x71), img-061-426.png (1000x71), img-061-427.png (192x192), img-061-428.png (192x192), img-061-429.png (1000x73), img-061-430.png (1000x73), img-061-431.png (192x192), img-061-432.png (192x192), img-061-433.png (1000x74), img-061-434.png (1000x74), img-061-435.png (192x192), img-061-436.png (192x192), img-061-437.png (1000x73), img-061-438.png (1000x73), img-061-439.png (192x192), img-061-440.png (192x192), img-061-441.png (1000x71), img-061-442.png (1000x71), img-061-443.png (192x192), img-061-444.png (192x192), img-061-445.png (1000x67), img-061-446.png (1000x67), img-061-447.png (192x192), img-061-448.png (192x192), img-061-449.png (181x108), img-061-450.png (181x108), img-061-451.png (244x108), img-061-452.png (244x108), img-061-453.png (181x108), img-061-454.png (181x108), img-061-455.png (244x108), img-061-456.png (244x108), img-061-457.png (244x108), img-061-458.png (244x108), img-061-459.png (181x108), img-061-460.png (181x108), img-061-461.png (244x108), img-061-462.png (244x108), img-061-463.png (244x108), img-061-464.png (244x108), img-061-465.png (244x108), img-061-466.png (244x108), img-061-467.png (181x108), img-061-468.png (181x108)]*

## Page 62 — References
     References
    o Algirdas Avizienis, Jean-Claude Laprie, Brian Randell, Carl E. Landwehr: Basic
      Concepts and Taxonomy of Dependable and Secure Computing. IEEE
      Transactions on Dependable and Secure Computing 1(1): 11-33 (2004)
      https://ieeexplore.ieee.org/document/1335465/
