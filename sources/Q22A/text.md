## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2023/2024
    LECTURE 22A - OVERVIEW ON CAPACITY PLANNING
                 Part of the material inside is taken from slides of profs Menascé, Almeida, Cardellini, and Ciciani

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

## Page 4 — Dependability
    Dependability
    Dependability is the ability of a system to deliver a service that can
    justifiably be trusted (METRICS)
    it is the ability to avoid service failures that are more frequent and more
    severe than is acceptable
    A service failure is an event that occurs when the delivered service deviates
    from correct service
    A correct service is delivered when the service implements its functional
    specifications in terms of
    ● functionality
    ● performance

## Page 5
*[embedded images: img-005-012.png (768x432)]*

## Page 6 — Service Level Agreement (SLA)
    Service Level Agreement (SLA)
    ❏ SLA: We guarantee 99.5% uptime per month. If violated, customers
      get a refund.
       ❏ It is a contractual obligation with consequences
       ❏ Considering a month of 30 days → 43200 minutes
       ❏ Max downtime = 0.5% * 43200 = 216 minutes

## Page 7 — SLA life cycle
    SLA life cycle
                      Runtime
                     monitoring
*[embedded images: img-007-013.png (505x444)]*

## Page 8 — A conceptual Model
    A conceptual Model
*[embedded images: img-008-014.png (790x423)]*

## Page 9 — Measures: the raw
    Measures: the raw
    collected data
    metrics: quantitative
    descriptions of system
    behaviour or
    performance
    KPIs: a subset of metrics
    explicitly associated
    with objectives and
    targets.
*[embedded images: img-009-015.png (794x600)]*

## Page 10 — Why do performance affect correct service?
    Why do performance affect correct service?
    Users' expectation
                               Users' expectation varies
                               depending on what type
                               of application they are
                               using and even what
                               portion of the application
                               they are interacting with
*[embedded images: img-010-016.png (594x334), img-010-017.png (626x461), img-010-018.png (500x500), img-010-019.png (500x500)]*

## Page 11 — Examples of SLAs
      Examples of SLAs
    Service              SLA Metric               Example Target
    Video streaming      Video startup time       95% of streams start within 2 seconds
    Video streaming      Rebuffering ratio        Less than 0.5% of playback time
    Video streaming      Content availability     99.9%
    Web service          Availability             99.95% per month
    Web service          Response time            95% of requests served within 300 ms
    Web service          Error rate               Less than 0.1% failed requests
    VoIP / Video calls   One-way latency          Less than 150 ms
    VoIP / Video calls   Jitter                   Less than 30 ms
    VoIP / Video calls   Packet loss              Less than 1%
    Online gaming        Round-trip latency       Less than 50 ms
    Online gaming        Packet loss              Less than 0.1%
    Online gaming        Server availability      99.9%
    Cloud storage        Availability             99.99%
    Cloud storage        Data durability          99.999999999% (11 nines)
                                                  95% of requests completed within 100
    Cloud storage        Data retrieval latency   ms
                                                  99% of sensor readings delivered
    IoT monitoring       Data delivery            within 5 seconds
    IoT monitoring       Data freshness           Data no older than 10 seconds
    IoT monitoring       Service availability     99.9% per month

## Page 12 — Ways to evaluate a system
    Ways to evaluate a system
                                Models the relevant
                                 behaviours of the
                                     system
*[embedded images: img-012-020.png (933x727)]*

## Page 13 — Dependability Evaluation
    Dependability Evaluation
                               Collect
                               measures
        Note that it is
      assumed that the
     system is available
    for measurements!
*[embedded images: img-013-021.png (903x680)]*

## Page 14 — How to achieve SLOs? Capacity Planning
    How to achieve SLOs? Capacity Planning
    IT capacity planning consists in estimating the storage, hardware, software
    and connection infrastructure resources required over some future period
    to correctly support service provisioning
                                     Alternatively
    IT capacity planning is the process of predicting when the service levels will
    be violated as a function of the workload evolution, as well as the
    determination of the most cost-effective way of delaying system saturation
    → Adequate capacity
       Properly handle peaks and average behaviour

## Page 15 — Why Do Capacity Planning?
    Why Do Capacity Planning?
    Naive solution, over-provisioning : resource provisioning by considering
    peak loads
    ❏ under-utilization
    ❏ higher costs than required
                      over-provisioning           optimum
*[embedded images: img-015-022.png (538x806)]*

## Page 16 — Why Do Capacity Planning?
    Why Do Capacity Planning?
    On the other hand, in case of under-provisioning
     - Overload
     - Poor performance
     - Losses (users and SLA violations)
*[embedded images: img-016-023.png (538x806)]*

## Page 17 — Why Do Capacity Planning?
    Why Do Capacity Planning?
    ● Avoid financial losses
    ● Ensure customer satisfaction
    ● Preserve company’s external image
    ● It cheaper compared to deploying and testing
    ● Often you are in the design phase of a system
    ● Capacity planning problem cannot be solved instantaneously

## Page 18 — A methodology for Capacity Planning
    A methodology for Capacity Planning
*[embedded images: img-018-024.png (1352x940), img-018-025.png (1352x940)]*

## Page 19 — Understanding the environment
    Understanding the environment
    The goal is to learn what kind of
    ● hardware (clients and servers)
    ● software (OS, middleware, applications)
    ● network connectivity and protocols
    ● SLA
    ● … (whatever may have an impact on the considered performance
      metrics)
    are present in the environment

## Page 20 — Workload model
    Workload model
    The workload of a system is the set of all inputs that the system
    receives from its environment in a given period of time.
*[embedded images: img-020-026.png (765x385), img-020-027.png (765x385)]*

## Page 21 — Performance model
    Performance model
    Predicts performance metrics based on system description and
    workload parameters
    Estimates performance measures of a computer system for a given set of parameters
    Outputs: response times, throughputs, system resources utilizations, queue lengths, etc.
*[embedded images: img-021-028.png (803x387), img-021-029.png (803x387)]*

## Page 22 — Estimating performance measures
    Estimating performance measures
*[embedded images: img-022-030.png (1589x420), img-022-031.png (1589x420)]*

## Page 23 — Parameters affecting performance metrics
    Parameters affecting performance metrics
     System parameters examples:             Workload parameters examples
     ●   load-balancing disciplines          ● WL intensity parameters:
     ●   network protocols                       ○   num. of requests
     ●   max. num of connections supported       ○   num. of clients running an application
     ●   …                                       ○   Burstiness
                                                 ○   …
     Resource parameters examples:           ●   WL service demand parameters:
     ●   disk latency, transfer rate             ○   CPU time per request
                                                 ○   Disk usage per request
     ●   network bandwidth;                      ○   …
     ●   CPU speed
     ●   …

## Page 24 — Cost model
    Cost model
                 Categories:
                  - Hardware cost: machines, disks, routers,
                     etc.
                  - Software cost: operating systems,
                     middleware, etc.
                  - Telecommunication cost
                  - …
*[embedded images: img-024-032.png (423x537), img-024-033.png (423x537)]*

## Page 25 — Cost/performance analysis
    Cost/performance analysis
     ➔   Assess possible scenarios
     ➔   For each scenario, predicts performance metrics and costs
     ➔   Comparing scenarios, get configuration, investment and personnel plans
     ➔   Assess payback: ROI (return of investment), company’s image, etc.
*[embedded images: img-025-034.png (1352x564), img-025-035.png (1352x564)]*

## Page 26 — Elasticity
    Elasticity
    Elasticity is the degree to which a system can adapt to workload
    changes by provisioning and de-provisioning resources in an
    autonomic manner, such that at each point in time the available
    resources match the current demand as closely as possible
*[embedded images: img-026-036.png (546x794)]*

## Page 27 — Elasticity Metrics
    Elasticity Metrics
                         Inaccuracy ;-)
*[embedded images: img-027-037.png (546x794)]*

## Page 28 — Scalability
    Scalability
    Scalability is the property of a system to handle a growing amount of
    work
*[embedded images: img-028-038.png (537x813), img-028-039.png (537x813)]*

## Page 29 — Scalability: Vertical VS Horizontal
    Scalability: Vertical VS Horizontal
                                          - Increased complexity
    - Less complex
                                          - No limit to the number
    - Upgrade limitations
                                            of processes
    - Single point of failure
                                          - Increased resilience
                                            and fault tolerance
                                          - Horizontal scale ⇏
                                            Increase in
                                            performance metrics
*[embedded images: img-029-040.png (782x614)]*

## Page 30 — Reference
    Reference
    - D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services:
      metrics, models and methods. Chapter 5 (Available in the library inside
      Dipartimento di Ingegneria informatica, automatica e gestionale
      Antonio Ruberti)
