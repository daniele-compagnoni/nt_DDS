## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2023/2024
    LECTURE 23 : BUILDING A PERFORMANCE MODEL 1 –
    OPERATIONAL LAWS AND QUEUEING THEORY
                      Part of the material inside is taken from slides of profs Menascé, Almeida, Ciciani, Blefari

## Page 2 — Course Roadmap: Connecting Foundations to Advanced
    Course Roadmap: Connecting Foundations to Advanced
    Evaluation
              PHASE 1 (DEP1)                PHASE 2 (DEP2–DEP4)                 PHASE 3 (DEP5–DEP6)
          Foundations &               Workload & Queueing                 Formal Evaluation &
            Taxonomy                        Models                               Sim
    • Dependability & Service Trust   • Capacity Planning & Elasticity    • Combinatorial Availability: A =
    definitions                       SLAs                                MTBF/(MTBF+MTTR)
    • Attributes: Availability,       • Workload Characterization         • Chaos Engineering & Cloud
    Reliability, Security             (Arrival λ, Service S)              Resilience
    • Threat Chain: Faults → Errors   • Operational Laws (Little's Law,   • Discrete-Event Simulation
    → Failures                        Utilization)                        (e.g. SimPy)
    • Transparency & System           • Queueing Networks (M/M/1,
    Challenges                        M/M/k)
*[embedded images: img-002-000.png (602x1000), img-002-001.png (602x1000), img-002-002.png (915x347), img-002-003.png (915x347), img-002-004.png (602x1000), img-002-005.png (602x1000), img-002-006.png (915x347), img-002-007.png (915x347), img-002-008.png (602x1000), img-002-009.png (602x1000), img-002-010.png (915x347), img-002-011.png (915x347)]*

## Page 3 — Master Concept & Lecture Index (DEP1–DEP6)
    Master Concept & Lecture Index (DEP1–DEP6)
    Core Concept Category Key Sub-Topics & Formulas                                                     Treated In
    Taxonomy & Threats          Attributes (Availability, Reliability, Security), Threat Chain          DEP1
                                (Fault→Error→Failure)
    Capacity & SLAs             Service Level Agreements, Over/Under-Provisioning, Elasticity &         DEP2
                                Scalability
    Workload Modeling           Arrival Rates (λ), Service Demands (S), Inter-arrival Distributions,    DEP3
                                Clustering
    Operational Laws & Queues   Throughput (X), Utilization Law (U=S·X), Little's Law (N=R·X), M/M/1,   DEP4
                                Jackson Nets
    Reliability & Resilience    MTBF, MTTR, Series/Parallel Availability A=MTBF/(MTBF+MTTR), Chaos      DEP5
                                Engineering
    Discrete Simulation         State Variables, Event Lists, Simulation Clock, SimPy & OMNeT++         DEP6
                                Frameworks

## Page 4 — Recall: Ways to evaluate a system
    Recall: Ways to evaluate a system
                                     Model the
                                   behaviour of the
                                       system
*[embedded images: img-004-012.png (933x727)]*

## Page 5 — Recall: Very Basics for Dependability Evaluation
    Recall: Very Basics for Dependability Evaluation
                                                 Collect
                                                 measures
        Note that it is
      assumed that the
     system is available
    for measurements!
*[embedded images: img-005-013.png (903x680)]*

## Page 6 — Introduction
    Introduction
    Performance evaluation is required at every stage in the life cycle of a computer
    system:
    ● Design: compare alternatives designs and find the best design
    ● Operation: determining how well it is performing and whether any improvements need to be
       made
    ● Maintenance: compare systems and decide which one is best for a given set of applications
    NOTE: the types of applications of computers are so numerous that it is not possible to have a
    standard measure of performance, a standard measurement environment (application), or a
    standard technique for all cases
    To measure the performance of a computer system, you need at least two tools:
    ● a tool to load the system (load generator)
    ● a tool to measure the results (monitor)

## Page 7 — How to do performance evaluation?
    How to do performance evaluation?
    ❑ Measurement (Benchmarking)
    ❑ Analytical modeling
    ❑ Simulation modeling
    Measurements are possible only if the system already exists
    If it is a new concept, analytical modeling and simulation are the only
    techniques from which to choose
    It would be more convincing to others if the analytical modeling or
    simulation is based on previous measurement

## Page 8 — How to do performance evaluation?
    How to do performance evaluation?
    ❑   Measurement (Benchmarking)
    ❑   Analytical modeling
    ❑   Simulation modeling
*[embedded images: img-008-014.png (1346x491)]*

## Page 9 — Performance Models
    Performance Models
    A model is an abstraction of a generalized overview of a real system
    The level of detail of the model and the specific aspects of the real system that are
    considered in the model depends on the purpose of the model
    → should not be more complex than is necessary to achieve its goal
    Analytical models: set of formulas and/or computational algorithms
     ◦ Lower level of detail -> Less accurate but more efficient
    Simulation models: computer programs, all resources and the dataflow are
    simulated
      ◦ Higher level of detail -> Expensive to run, develop and validate
    There are some system behaviours that analytic models cannot (or very poor)
    capture

## Page 10 — Performance model
    Performance model
    Used to predict performance as function of system description and
    workload parameters
    Estimates performance measures of a computer system for a given set of parameters
    Outputs: response times, throughputs, system resources utilizations, queue lengths, etc.
*[embedded images: img-010-015.png (803x387), img-010-016.png (803x387)]*

## Page 11 — Estimating Performance
    Estimating Performance
            System
           Description                                Performance
                                                       Measures
       • System parameters
       • Resources                               •   Response time
         parameters                              •   Throughput
       • Workload            Performance Model   •   Utilization
         parameters                              •   Queue length
          ▪ service                              •   …
             demands
          ▪ workload
             intensity
          ▪ burstiness

## Page 12 — Basics for performance evaluations
    Basics for performance evaluations
                Arrivals       System/Component            Completions
    The performance of a system that gives services could be seen from two
    different viewpoints:
     ▪ user: the time to obtain a service or the waiting time before getting a
    service
    ▪ system: the number of users served in the unit time or the resources
    utilization level
*[embedded images: img-012-017.png (626x626), img-012-018.png (512x512), img-012-019.png (512x512)]*

## Page 13 — Measurable Quantities
    Measurable Quantities
                 Arrivals     System/Component        Completions
      T: system observation interval;
                                               A(t)
      A: number of arrivals in the period T;
                                                                    t
                                                            T
*[embedded images: img-013-020.png (727x631)]*

## Page 14 — Measurable Quantities
    Measurable Quantities
                Arrivals      System/Component   Completions
      T: system observation interval;
                                          C(t)
      C: number of completions in the
      period T;
                                                               t
                                                       T
*[embedded images: img-014-021.png (739x628)]*

## Page 15 — Basic Relations (Valid for Every Performance Model)
    Basic Relations (Valid for Every Performance Model)
    T: system observation interval
                                                          System/Compon
    A: number of arrivals in the period T      Arrivals                   Completions
    C: number of completions in the period T
                                                                ent
    X: throughput                              X = C/T
*[embedded images: img-015-022.png (1410x302), img-015-023.png (1410x302), img-015-024.png (1297x139), img-015-025.png (1297x139)]*

## Page 16 — Utilization Law
           Utilization Law
           B: busy period time in the period T; the time the component (e.g. server) remains
           continuously busy, starting when it becomes busy and ending when it becomes idle again.
           It can include the processing of several requests.
    A(t)
                                 t
                   T
    C(t)
                                                                                 t
                             t
                   T
*[embedded images: img-016-026.png (868x515), img-016-027.png (868x515), img-016-028.png (727x631), img-016-029.png (739x628)]*

## Page 17 — Utilization Law
    Utilization Law
    B: busy period time in the period T;
          U: system/component utilization       U = B/T
          S: average service time per completion S = B/C
                                            Utilization Law
*[embedded images: img-017-030.png (1233x568), img-017-031.png (1233x568), img-017-032.png (512x512), img-017-033.png (512x512)]*

## Page 18 — Little Law                GOAL: How many requests are in the system?
     Little Law                GOAL: How many requests are in the system?
                    Arrivals         System/Component       Completions
                                               1 unit of
                                                 time
    W: the sum of the amount of time
    spent by all the request in the            3 units of
    system in T (sum of shaded areas)            time
                                                                            t
                                               2 units of
                                                 time
*[embedded images: img-018-034.png (384x384), img-018-035.png (384x384), img-018-036.png (886x488)]*

## Page 19 — Little Law
    Little Law
    At any instant in time, the height is
    equal to the number of requests in the
    system at that instant in time n(t)
                                                                                   t
     N=W/T
     N: average number of requests in the system
                                             1 request   0 requests   2 requests
*[embedded images: img-019-037.png (886x488), img-019-038.png (1956x708), img-019-039.png (1956x708)]*

## Page 20 — Little Law
    Little Law
    W: “the sum of the amount of time spent
    by all the requests in the system in T”
                                           1 unit of
                                             time
    How many requests are in the system?
                                           3 units of
                                             time
                                                        t
    R: average response time
                                           2 units of
    (or residence time),                     time
    waiting time + service time
    R = W/C
*[embedded images: img-020-040.png (886x488)]*

## Page 21 — Little Law
    Little Law
      W: “the sum of the amount of time spent by all the requests in the
      system in T”
      N: average number of requests in the system N = W/T
      R: average response time. Average total time a request spends
      inside the entire system, including queue.             R = W/C
      X: throughput X = C/T
      How many requests are in the system?
*[embedded images: img-021-041.png (691x404), img-021-042.png (691x404)]*

## Page 22 — Common Performance Measures
    Common Performance Measures
    If the system performs correctly the service, its performance is
    mainly measured by the time taken to perform the service, the
    rate at which the service is performed, and the resources
    consumed while performing the service.
    The utilization gives an indication of the percentage of time a
    resource is busy for a given workload
    The resource with the highest utilization is called the bottleneck

## Page 23 — stable when its queue length and response
                          stable when its queue length and response
    Stability condition   time remain finite over the long run
                                             S: average service time per
                                             completion. Average time
                                             the server actively works
                                             on one request (no
                                             queue).
*[embedded images: img-023-043.png (1404x722), img-023-044.png (1404x722), img-023-045.png (516x108), img-023-046.png (516x108)]*

## Page 24 — Recap Operational Laws (valid for all performance
    Recap Operational Laws (valid for all performance
    models)
                      Arrivals        System/Component          Completions
    𝝀: arrival rate, X: throughput
    S: average service time per completion
    R: average response time (or residence time), waiting time + service time
        U = S · X (Utilization Law)
        N = R · X (Little Law, number of requests in the system)
    Stability condition: 𝝀 ≤ 𝟏/𝑺

## Page 25 — Arrivals examples
    Arrivals examples
                        t   t
*[embedded images: img-025-047.png (767x598), img-025-048.png (767x598), img-025-049.png (766x598), img-025-050.png (766x598), img-025-051.png (941x89), img-025-052.png (941x89)]*

## Page 26 — Deterministic Inter-arrival
    Deterministic Inter-arrival
                                  Service time is assumed
                                  constant in the figure
*[embedded images: img-026-053.png (1066x600), img-026-054.png (1066x600), img-026-055.png (562x477), img-026-056.png (562x477)]*

## Page 27 — Random Inter-arrival
    Random Inter-arrival
                           Service time is assumed
                           constant in the figure
                           Non-determinism
                           in the arrivals
                           creates queuing
*[embedded images: img-027-057.png (1037x558), img-027-058.png (1037x558)]*

## Page 28 — Service Features
    Service Features
    The same as arrivals:
    -   Their rate (i.e. how fast requests are served)
    -   Their regularity (i.e. the time that passes between two served requests)
    -   Their correlation (informally, subsequent service time are correlate?)
*[embedded images: img-028-059.png (892x489), img-028-060.png (892x489)]*

## Page 29 — Note for Capacity Planning
    Note for Capacity Planning
    The maximum achievable throughput
    under ideal workload conditions is called
    nominal capacity of the system
    Often the response time at maximum
    throughput is too high to be acceptable.
    In such cases, it is more interesting to know
    the maximum throughput achievable
    without exceeding a prespecified response
    time limit.
    This may be called the usable capacity of
    the system.
    In many applications, the knee of the
    throughput or the response-time curve is
    considered the optimal operating point.
    This is the point beyond which the response
                                                      More load
    time increases rapidly as a function of the     More throughput
                                                                                 More load
    load but the gain in throughput is small.                             Little more throughput
                                                                      Large increase in response time
*[embedded images: img-029-061.png (760x547)]*

## Page 30 — Analytical Performance Model: Queuing Model
    Analytical Performance Model: Queuing Model
    Computer systems, including software systems, are composed of a collection
    of resources (e.g., processors, disks, communication links, process threads,
    critical sections, database locks) that are shared by various requests (e.g.,
    transactions, web requests, batch processes).
    Usually, there are several requests running concurrently and many of them
    may want to access the same resource at the same time.
    Since resources have a finite capacity of performing work (e.g., CPU finite
    number of instructions per seconds, disk transfers a certain amount of data per
    second, a communication link …) waiting lines often build up in front of these
    resources.

## Page 31 — Queuing Model
    Queuing Model
                    Computer System
                    Network of queues
*[embedded images: img-031-062.png (551x169)]*

## Page 32 — Exponential Distribution
    Exponential Distribution
                               Plots taken from Wikipedia
*[embedded images: img-032-063.png (1520x442), img-032-064.png (1714x428), img-032-065.png (325x260), img-032-066.png (325x260), img-032-067.png (325x260), img-032-068.png (325x260), img-032-069.png (581x438)]*

## Page 33 — Single Open Queue – M/M/1
    Single Open Queue – M/M/1
    • The inter-arrival time of the request is distributed in accordance to the exponential
      distribution, with arrival rate equal to λ (M) (Poisson process)
         (Poisson process, i.e., a process in which events occur continuously and Independently
    at a constant average rate)
    • The service time is distributed in accordance to the exponential distribution (load
      independent), with service time equals to 1/μ (M)
    • One single server (1)
    • The requests are statistically indistinguishable: single class, or homogeneous workload,
      or single workload component
    • The server does not refuse any request: infinite queue
*[embedded images: img-033-070.png (498x186), img-033-071.png (498x186)]*

## Page 34 — Note
    Note
    λ and μ are rates (respectively, arrival rate and service rate)
    e.g. λ = 10 requests/sec, μ = 15 requests/sec
    The average inter-arrival time and the average service are
    multiplicative inverse (reciprocal)
    S = 1/ μ
    Average inter-arrival time = 1/ λ
    λ = 10 requests/sec –> average inter-arrival time = 1/λ = 0,1
    seconds
    μ = 15 requests/sec –> average service time = 1/μ = 0,067
    seconds

## Page 35 — Single Open Queue – M/M/1
    Single Open Queue – M/M/1
                                                        X
       X: throughput
       Stability condition: 𝜆=X
       R: average response time (or residence time), waiting time +
       service time
       Little Law: Number of requests in the system N = R * X = R *𝜆
       R= N/𝜆
*[embedded images: img-035-072.png (498x186), img-035-073.png (498x186)]*

## Page 36 — Number of requests in the system
    Number of requests in the system
                                                   Markov Chain
    Utilization →
    Stationary distribution →
            The probability P_i of being in a state i remains constant over time.
                  It is the average time spent in state i in the long term
                    NOTE: The system keep to change states over time!
*[embedded images: img-036-074.png (960x107), img-036-075.png (960x107), img-036-076.png (498x186), img-036-077.png (498x186), img-036-078.png (161x77), img-036-079.png (311x77)]*

## Page 37 — Local Balance
    Local Balance
                    Iterate …
                    local balance
*[embedded images: img-037-080.png (960x107), img-037-081.png (960x107), img-037-083.png (1170x896)]*

## Page 38 — In a single slide!!!!
    In a single slide!!!!
*[embedded images: img-038-084.png (568x534), img-038-085.png (612x537), img-038-086.png (626x611), img-038-087.png (960x107), img-038-088.png (960x107)]*

## Page 39 — Single Open Queue – M/M/1
    Single Open Queue – M/M/1
       X: throughput
       Stability condition: 𝜆=X
       R: average response time (or residence time), waiting time +
       service time
       Little Law: Number of requests in the system N = R * X = R *𝜆
       R= N/𝜆
*[embedded images: img-039-089.png (498x186), img-039-090.png (498x186), img-039-091.png (2048x410), img-039-092.png (2048x410), img-039-093.png (228x102)]*

## Page 40 — Kendall's notation
    Kendall's notation
    A special notation, composed by 3 to 6 terms, is used to identify
    the behavior of a single queue
                     A / S / c [/ k [/ p]] [/ Q]
*[embedded images: img-040-094.png (498x186), img-040-095.png (498x186)]*

## Page 41 — Kendall's notation
    Kendall's notation
                             A / S / c [/ k [/ p]] [/ Q]
    The first term defines the arrival process
    The second corresponds to the service time distribution.
    c reports the number of servers
    Most common acronyms for
    Inter-arrival and service time
    distributions:
*[embedded images: img-041-096.png (1886x626)]*

## Page 42 — Kendall's notation
    Kendall's notation
                         A / S / c [/ k [/ p]] [/ Q]
    k the maximum capacity of the station (queues + service centers)
    p If the population from which the jobs that enter the system is finite
    Q The Service Discipline or Priority, order that jobs in the queue:
    Default values are: k = ∞, p = ∞, Q = FIFO
*[embedded images: img-042-097.png (1214x336)]*

## Page 43 — M/M/k
    M/M/k
            Waiting time in queue Service time
                                                 There is no free server for the
                                                 new incoming request. It must
                                                 join the line and wait for
                                                 someone else to finish before
                                                 your processing can start
*[embedded images: img-043-098.png (1950x868), img-043-099.png (1088x252)]*

## Page 44 — Comparing Server Organizations in terms of
    Comparing Server Organizations in terms of
    Response time
             same load    Which solution provides lower response time R?
*[embedded images: img-044-100.png (1950x868), img-044-101.png (176x119), img-044-102.png (176x119)]*

## Page 45 — Comparing Server Organizations
    Comparing Server Organizations
                       Response time:
                       - FDM > M/M/1:one server might be idle while
                       another has a long line
                       - Low load (                           )
                       , M/M/1 k times < M/M/k: processing is dominant on
                       queueing
                       - High load, M/M/1 ≈ M/M/k: queuing is dominant,
                       see next slide
*[embedded images: img-045-103.png (1950x868), img-045-104.png (2048x372), img-045-105.png (2048x372), img-045-106.png (2048x290), img-045-107.png (2048x290), img-045-108.png (2048x213), img-045-109.png (2048x213), img-045-110.png (2048x180), img-045-111.png (2048x180), img-045-112.png (1128x648), img-045-113.png (1128x648)]*

## Page 46 — Approximation of M/M/K (high load)
    Approximation of M/M/K (high load)
*[embedded images: img-046-114.png (2048x290), img-046-115.png (2048x290), img-046-116.png (2048x213), img-046-117.png (2048x213), img-046-118.png (2048x359), img-046-119.png (2048x359), img-046-120.png (2048x318), img-046-121.png (2048x318), img-046-122.png (2048x588), img-046-123.png (2048x588), img-046-124.png (1950x868), img-046-125.png (215x97), img-046-126.png (2048x588), img-046-127.png (2048x588)]*

## Page 47 — M/M/K in real world
    M/M/K in real world
    ❏ High Service-Time Variability (Heavy-Tailed Workloads): We assume exponential service times.
      When job sizes have high variance, such as a mix of tiny millisecond requests and massive
      multi-second queries, a single server suffers from Head-of-Line (HoL) blocking. One huge job
      monopolizes the single fast server, stalling hundreds of tiny jobs behind it. With k servers, one
      or two servers can handle the "elephant" jobs while the remaining k-2 servers continue
      clearing small jobs without interruption, drastically lowering both mean and tail latency.
    ❏ Fault Tolerance and Availability: An M/M/1 system has a single point of failure; if that server
      crashes or requires maintenance, total capacity drops to zero. In an M/M/k setup, losing one
      server only reduces capacity, allowing the system to degrade gracefully.
    ❏ Physical and Hardware Scaling Limits: You cannot infinitely speed up a single CPU core due to
      thermal and power constraints. Beyond a certain threshold, buying one server with rate         is
      either physically impossible or exponentially more expensive than buying k commodity
      servers of rate (horizontal scaling).
    ❏ Energy Efficiency (Dynamic Power Scaling): Under low-to-moderate load, an M/M/K cluster
      can power down or put idle servers into low-power sleep states to save energy, whereas
      keeping a single massive, high-frequency processor active often carries a high baseline power
      draw.
    ❏ Non-Preemptive Parallelism: Even when a single M/M/1 server is multi-core under the hood,
      sequential single-threaded tasks cannot utilize     speed unless they are parallelized; serving
      independent requests concurrently across k servers naturally utilizes all available hardware
      without complex parallel programming.
*[embedded images: img-047-129.png (324x264), img-047-130.png (324x264), img-047-131.png (168x192), img-047-132.png (168x192), img-047-133.png (324x264), img-047-134.png (324x264)]*

## Page 48 — Comparing Server
    Comparing Server
    Organizations
*[embedded images: img-048-135.png (411x196), img-048-136.png (983x270), img-048-137.png (1950x868), img-048-138.png (2048x372), img-048-139.png (2048x372), img-048-140.png (2048x290), img-048-141.png (2048x290), img-048-142.png (2048x318), img-048-143.png (2048x318)]*

## Page 49 — Queuing Networks
    Queuing Networks
*[embedded images: img-049-144.png (1766x1396)]*

## Page 50 — Open Jackson Networks (simplified)
    Open Jackson Networks (simplified)
    An open queueing network composed by M/M/k queues can be analyzed
    piecewise, namely the performance metrics of the single queues can be
    computed independently and the performance metrics for the entire network
    can be obtained by composition
    All queues receives the same arrivals at rate λ
    _> it is possible to assume that a request passes through a queue multiple times
    _> it is possible to associate probabilities to the arrows interconnecting queues

## Page 51 — Visits
    Visits
             p = 0.5
                          V = 0.3
                p = 0.3
*[embedded images: img-051-145.png (1609x293), img-051-146.png (1609x293), img-051-147.png (639x458), img-051-148.png (639x458), img-051-149.png (885x438), img-051-150.png (885x438), img-051-151.png (1030x419), img-051-152.png (1030x419)]*

## Page 52 — Service Demand
    Service Demand
*[embedded images: img-052-153.png (1588x207), img-052-154.png (1588x207), img-052-155.png (293x57), img-052-156.png (293x57), img-052-157.png (1599x262), img-052-158.png (1599x262)]*

## Page 53 — Response Time and Residence Time
    Response Time and Residence Time
    Ri average response time is
    the average time spent in
    queue i when a request
    enters the station                      Ri
    R’i average residence time is
    the average time spent by a
    request at queue i during its
    staying in the system                   R’i
    It can be greater or smaller than the
    response time depending on the number
    of visits.
*[embedded images: img-053-159.png (1030x419), img-053-160.png (1030x419), img-053-161.png (1030x419), img-053-162.png (1030x419)]*

## Page 54 — Response, Residence, Service, and Demand
    Response, Residence, Service, and Demand
    Note that the relation between Residence Time and Response Time is the same as the one
    between Demand and Service.
*[embedded images: img-054-163.png (126x62), img-054-164.png (126x62), img-054-165.png (1585x261), img-054-166.png (1585x261)]*

## Page 55 — Little and Utilization Laws with Visits
    Little and Utilization Laws with Visits
*[embedded images: img-055-167.png (374x62), img-055-168.png (374x62)]*

## Page 56 — Network Performance Indices
    Network Performance Indices
    The average total number of requests in the system can be computed as the sum of the
    average number of requests at each station:
*[embedded images: img-056-169.png (1587x138), img-056-170.png (1587x138)]*

## Page 57 — Network Performance Indices
    Network Performance Indices
    The average Response Time represents the average time spent by the requests in the
    system: it can be computed as the sum of the Residence Times of the jobs at all the stations
    Note the discrepancy: the system response time is the sum of residence times and not of
    the response times at the stations.
    Note that Little's law continues to be valid system-wise using the network performance
    indices:

## Page 58 — Single Queue Analysis in Open Jackson Network
    Single Queue Analysis in Open Jackson Network
             Response time i                     Number of requests i                 Utilization/load i
                Residence time i
    NOTE: if all Vi = 1 it is possible to compute the performance       Response time network
    metrics using M/M/k formulas, otherwise formulas are slighly
    different (there are valid for what ever value of Vi
*[embedded images: img-058-179.png (1357x166), img-058-182.png (232x55), img-058-183.png (232x55)]*

## Page 59 — Bottleneck Identification (open network)
    Bottleneck Identification (open network)
*[embedded images: img-059-184.png (1588x138), img-059-185.png (1588x138), img-059-190.png (910x88), img-059-191.png (910x88), img-059-196.png (135x55), img-059-197.png (135x55)]*

## Page 60 — Open Jackson Networks - Multiple Classes
    Open Jackson Networks - Multiple Classes
                                                                                    (Multiple classes)
    If the arrivals associated to each workload component (more than one) are
    all exponentially distributed, then the single workload components can be
    analyzed almost independently
    It is necessary to know:
     - All the arrival rates λr
     - All the demands associated to each class Di,r
    Details available in Chapter 9 - D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models
    and methods.
*[embedded images: img-060-198.png (43x40), img-060-199.png (43x40), img-060-200.png (44x40), img-060-201.png (44x40), img-060-202.png (45x40), img-060-203.png (45x40), img-060-204.png (127x43), img-060-205.png (127x43)]*

## Page 61 — Closed Networks
    Closed Networks
    Finite population: M source of requests
    Each source submits a request, waits for the response, composes a new
    request (”thinking”) to be submitted to the system
    The time spent by the source from the time a response to a request is
    received and the next request is submitted is called think time
    Z = average think time
    Details available in Chapter 9 - D. A. Menascé,
    V. A. F. Almeida: Capacity Planning for Web
    Services: metrics, models and methods.
*[embedded images: img-061-206.png (1710x656)]*

## Page 62 — Performance model validation and calibration
    Performance model validation and calibration
*[embedded images: img-062-207.png (1069x697), img-062-208.png (1069x697)]*

## Page 63 — References
    References
    - D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics,
      models and methods. Prentice Hall, PTR
    - Quantitative System Performance, Computer System Analysis Using Queueing
      Network Models. Edward D. Lazowska, John Zahorjan, G. Scott Graham,
      Kenneth C. Sevcik https://homes.cs.washington.edu/~lazowska/qsp/
    - L. Kleinrock: Queueing Systems, Vol. 1:Theory, John Wiley & Sons
    - Java Modelling Tools – JMT https://jmt.sourceforge.net/
    - R. Jain, "The Art of Computer Systems Performance Analysis: Techniques for
      Experimental Design, Measurement, Simulation, and Modeling,“
      https://www.cin.ufpe.br/~rmfl/ADS_MaterialDidatico/PDFs/performanceAnal
      ysis/Art%20of%20Computer%20Systems%20Performance%20Analysis%20Tec
      hniques.pdf
