## Slide 1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Science  AA 2023/2024
- LECTURE 23 : BUILDING A PERFORMANCE MODEL 1 – OPERATIONAL LAWS AND QUEUEING THEORY
- Part of the material inside is taken from slides of profs Menascé, Almeida, Ciciani, Blefari

## Slide 2 — Recall: Ways to evaluate a system
- Model the behaviour of the system
*[images: s002_k1.png (933x727)]*

## Slide 3 — Recall: Very Basics for Dependability Evaluation
- Collect measures
- Note that it is assumed that the system is available for measurements!
*[images: s003_k1.png (903x680)]*

## Slide 4 — Introduction
- Performance evaluation is required at every stage in the life cycle of a computer system:
- Design: compare alternatives designs and find the best design
- Operation: determining how well it is performing and whether any improvements need to be made
- Maintenance: compare systems and decide which one is best for a given set of applications
- NOTE: the types of applications of computers are so numerous that it is not possible to have a standard measure of performance, a standard measurement environment (application), or a standard technique for all cases
- To measure the performance of a computer system, you need at least two tools:
- a tool to load the system (load generator)
- a tool to measure the results (monitor)

## Slide 5 — How to do performance evaluation?
- Measurement (Benchmarking)
- Analytical modeling
- Simulation modeling
- Measurements are possible only if the system already exists
- If it is a new concept, analytical modeling and simulation are the only techniques from which to choose
- It would be more convincing to others if the analytical modeling or simulation is based on previous measurement

## Slide 6 — How to do performance evaluation?
- Measurement (Benchmarking)
- Analytical modeling
- Simulation modeling
*[images: s006_k1.png (1346x491)]*

## Slide 7 — Performance Models
- A model is an abstraction of a generalized overview of a real system
- The level of detail of the model and the specific aspects of the real system that are considered in the model depends on the purpose of the model
- → should not be more complex than is necessary to achieve its goal
- Analytical models: set of formulas and/or computational algorithms
  - Lower level of detail -> Less accurate but more efficient
- Simulation models: computer programs, all resources and the dataflow are simulated
  - Higher level of detail -> Expensive to run, develop and validate
- There are some system behaviours that analytic models cannot (or very poor) capture
*Notes:* Stressare sul parallelism con I modelli di sistema di DS

## Slide 8 — Performance model
- Used to predict performance as function of system description and workload parameters
- Estimates performance measures of a computer system for a given set of parameters
- Outputs: response times, throughputs, system resources utilizations, queue lengths, etc.
*[images: s008_k1.png (803x387)]*

## Slide 9 — Estimating Performance
- System Description
- Performance Measures
- System parameters
- Resources parameters
- Workload parameters
  - service demands
  - workload intensity
  - burstiness
- Response time
- Throughput
- Utilization
- Queue length
- …
- Performance Model
*Notes:* Descrizione di cosa voglia dire stimare le performance. Sottolineare che l’obiettivo è rispondere a delle domande (slide prima), altrimenti non è chiaro cosa bisogna misurare, stimare etc

## Slide 10 — Basics for performance evaluations
- System/Component
- Arrivals
- Completions
- The performance of a system that gives services could be seen from two different viewpoints:
- user: the time to obtain a service or the waiting time before getting a service
- system: the number of users served in the unit time or the resources utilization level
*[images: s010_k1.png (626x626), s010_k2.png (512x512)]*

## Slide 11 — Measurable Quantities
- T: system observation interval;
- System/Component
- Arrivals
- Completions
- A: number of arrivals in the period T;
- T
- t
- A(t)
*[images: s011_k1.png (727x631)]*
*Notes:* By simply counting the jobs that enters and leaves the system in the considered time frame, we can determine its main parameters and performance indices Know measurable variable

## Slide 12 — Measurable Quantities
- T: system observation interval;
- System/Component
- Arrivals
- Completions
- C: number of completions in the period T;
- T
- t
- C(t)
*[images: s012_k1.png (739x628)]*
*Notes:* By simply counting the jobs that enters and leaves the system in the considered time frame, we can determine its main parameters and performance indices Know measurable variable

## Slide 13 — Basic Relations (Valid for Every Performance Model)
- T: system observation interval
- A: number of arrivals in the period T
- C: number of completions in the period T
- X: throughput			       X = C/T
*[images: s013_k1.png (1410x302), s013_k2.png (1297x139)]*
*Notes:* By simply counting the jobs that enters and leaves the system in the considered time frame, we can determine its main parameters and performance indices Know measurable variable

## Slide 14 — Utilization Law
- B: busy period time in the period T;
- t
- T
- t
- A(t)
- T
- t
- C(t)
*[images: s014_k1.png (868x515), s014_k2.png (727x631), s014_k3.png (739x628)]*

## Slide 15 — Utilization Law
- B: busy period time in the period T;
- U: system/component utilization		U = B/T
- S: average service time per completion	S = B/C
*[images: s015_k1.png (1233x568), s015_k2.png (626x626), s015_k3.png (512x512)]*
*Notes:* time spent while being serviced Say that in case the system Is stable labda can be used instead of X

## Slide 16 — Little Law
- System/Component
- Arrivals
- Completions
- How many requests are in the system?
- W: “the sum of the amount of time spent by all the request in the system in T”
- t
- 2 units of time
- 3 units of time
- 1 unit of time
*[images: s016_k1.png (384x384), s016_k2.png (886x488)]*
*Notes:* W è il tempo totale spesso da tutte le richieste nel sistema, non è B! perchè in W se due richieste sono contemporaneamente nel il loro tempo di permanenza di somma. Far vedere per per in singolo time interval si può vedere quanti utenti ci sono nel sistma

## Slide 17 — Little Law
- W: “the sum of the amount of time spent by all the requests in the system in T”
- t
- How many requests are in the system?
- N: average number of requests in the system
- N = W/T
- 1 request
- 0 requests
- 2 requests
*[images: s017_k1.png (886x488)]*
*Notes:* W è il tempo totale spesso da tutte le richieste nel sistema, non è B! perchè in W se due richieste sono contemporaneamente nel il loro tempo di permanenza di somma. Far vedere per per in singolo time interval si può vedere quanti utenti ci sono nel sistma

## Slide 18 — Little Law
- t
- R: average response time (or residence time),
- waiting time + service time
- R = W/C
- 2 units of time
- 3 units of time
- 1 unit of time
- W: “the sum of the amount of time spent by all the requests in the system in T”
- How many requests are in the system?
*[images: s018_k1.png (886x488)]*
*Notes:* W è il tempo totale spesso da tutte le richieste nel sistema, non è B! perchè in W se due richieste sono contemporaneamente nel il loro tempo di permanenza di somma. Far vedere per per in singolo time interval si può vedere quanti utenti ci sono nel sistma

## Slide 19 — Little Law
- W: “the sum of the amount of time spent by all the requests in the system in T”
- N: average number of requests in the system	N = W/T
- R: average response time				R = W/C
- X: throughput	X = C/T
- How many requests are in the system?
*[images: s019_k1.png (691x404), s019_k2.png (626x626)]*
*Notes:* W è il tempo totale spesso da tutte le richieste nel sistema, non è B! perchè in W se due richieste sono contemporaneamente nel il loro tempo di permanenza di somma. Argomentare sul perchè utile

## Slide 20 — Common Performance Measures
- If the system performs correctly the service, its performance is mainly measured by the time taken to perform the service, the rate at which the service is performed, and the resources consumed while performing the service.
- The utilization gives an indication of the percentage of time a resource is busy for a given workload
- The resource with the highest utilization is called the bottleneck

## Slide 21 — Stability condition
*[images: s021_k1.png (1404x722)]*

## Slide 22 — Recap Operational Laws (valid for all performance models)
- System/Component
- Arrivals
- Completions
- 𝝀: arrival rate,  X: throughput
- S: average service time per completion
- R: average response time (or residence time), waiting time + service time
- U = S ∙ X (Utilization Law)
- N = R ∙ X  (Little Law, number of requests in the system)
- Stability condition: 𝝀 ≤ 𝟏/𝑺
*[images: s022_k1.png (626x626), s022_k2.png (512x512)]*
*Notes:* By simply counting the jobs that enters and leaves the system in the considered time frame, we can determine its main parameters and performance indices Know measurable variable

## Slide 23 — Arrivals examples
- t
- t
*[images: s023_k1.png (767x598), s023_k2.png (766x598), s023_k3.png (941x89)]*
*Notes:* The second is a random arrival

## Slide 24 — Deterministic Inter-arrival
- Service time is assumed constant in the figure
*[images: s024_k1.png (1066x600), s024_k2.png (562x477)]*

## Slide 25 — Random Inter-arrival
- Service time is assumed constant in the figure
- Non-determinism in the arrivals creates queuing
*[images: s025_k1.png (1037x558)]*

## Slide 26 — Service Features
- The same as arrivals:
- Their rate (i.e. how fast requests are served)
- Their regularity (i.e. the time that passes between two served requests)
- Their correlation (informally, subsequent service time are correlate?)
*[images: s026_k1.png (892x489)]*

## Slide 27 — Note for Capacity Planning
- The maximum achievable throughput under ideal workload conditions is called nominal capacity of the system
- Often the response time at maximum throughput is too high to be acceptable.
- In such cases, it is more interesting to know the maximum throughput achievable without exceeding a prespecified response time limit.
- This may be called the usable capacity of the system.
- In many applications, the knee of the throughput or the response-time curve is considered the optimal operating point.
- This is the point beyond which the response time increases rapidly as a function of the load but the gain in throughput is small.
*[images: s027_k1.png (760x547)]*

## Slide 28 — Analytical Performance Model: Queuing Model
- Computer systems, including software systems, are composed of a collection of resources (e.g., processors, disks, communication links, process threads, critical sections, database locks) that are shared by various requests (e.g., transactions, web requests, batch processes).
- Usually, there are several requests running concurrently  and many of them may want to access the same resource at the same time.
- Since resources have a finite capacity of performing work (e.g., CPU finite number of instructions per seconds, disk transfers a certain amount of data per second, a communication link …) waiting lines often build up in front of these resources.

## Slide 29 — Queuing Model
- Computer System
- Network of queues
*[images: s029_k1.png (551x169)]*
*Notes:* A model is an abstraction of generalized overview of a real system

## Slide 30 — Exponential Distribution
- Plots taken from Wikipedia
*[images: s030_k1.png (1520x442), s030_k2.png (1714x428), s030_k3.png (325x260), s030_k4.png (325x260), s030_k5.png (581x438)]*
*Notes:* Non spiegare

## Slide 31 — Single Open Queue – M/M/1
- The inter-arrival time of the request is distributed in accordance to the exponential distribution, with arrival rate equal to λ (M) (Poisson process)
- (Poisson process, i.e., a process in which events occur continuously and Independently at a constant average rate)
- The service time is distributed in accordance to the exponential distribution (load independent), with service time equals to 1/μ (M)
- One single server (1)
- The requests are statistically indistinguishable: single class, or homogeneous workload, or single workload component
- The server does not refuse any request: infinite queue
*[images: s031_k1.png (498x186)]*

## Slide 32 — Note
- λ and μ are rates (respectively, arrival rate and service rate)
- e.g. λ = 10 requests/sec, μ = 15 requests/sec
- The average inter-arrival time and the average service are multiplicative inverse (reciprocal)
- S = 1/ μ
- Average inter-arrival time = 1/ λ
- λ = 10 requests/sec _> average inter-arrival time = 1/λ = 0,1 seconds
- μ = 15 requests/sec _> average service time = 1/μ = 0,067 seconds

## Slide 33 — Single Open Queue – M/M/1
- X: throughput
- Stability condition: A=C → 𝜆=X
- Little Law: Number of requests in the system N = R * X = R *𝜆
- R= 𝜆 / N
*[images: s033_k1.png (498x186)]*

## Slide 34 — Number of requests in the system
- Utilization →
- Stationary distribution →
*[images: s034_k1.png (960x107), s034_k2.png (498x186), s034_k3.png (161x77), s034_k4.png (311x77)]*

## Slide 35 — In a single slide!!!!
*[images: s035_k1.png (568x534), s035_k2.png (612x537), s035_k3.png (626x611)]*

## Slide 36 — Single Open Queue – M/M/1
- X: throughput
- Stability condition: A=C → 𝜆=X
- Little Law: Number of requests in the system N = R * X = R *𝜆
- R= 𝜆 / N
*[images: s036_k1.png (498x186), s036_k2.png (966x468)]*

## Slide 37 — Single Open Queue – M/M/1
- Expected response time
- Expected number of requests in the system
- Utilization (load)
- Utilization (load)
- Response time
*[images: s037_k1.png (498x186), s037_k2.png (966x468), s037_k3.png (448x436), s037_k4.png (453x434)]*

## Slide 38 — Kendall's notation
- A special notation, composed by 3 to 6 terms, is used to identify the behavior of a single queue
- A / S / c [/ k [/ p]] [/ Q]
*[images: s038_k1.png (498x186)]*

## Slide 39 — Kendall's notation
- A / S / c [/ k [/ p]] [/ Q]
- The first term defines the arrival process
- The second corresponds to the service time distribution.
- c reports the number of servers
- Most common acronyms for
- Inter-arrival and service time
- distributions:
*[images: s039_k1.png (1886x626)]*

## Slide 40 — Kendall's notation
- A / S / c [/ k [/ p]] [/ Q]
- k the maximum capacity of the station (queues + service centers)
- p If the population from which the jobs that enter the system is finite
- Q The Service Discipline or Priority, order that jobs in the queue:
- Default values are: k = ∞, p = ∞, Q = FIFO
*[images: s040_k1.png (1214x336)]*

## Slide 41 — M/M/k
- Waiting time in queue
- Service time
- There is no free server for you. You must join the line and wait for someone else to finish before your processing can start
*[images: s041_k1.png (1950x868), s041_k2.png (1088x252)]*
*Notes:* Far notare che > è negativo in questo caso Stressare sul fatto che le stesse soluzioni non hanno tutte lo stesso costo implementativo

## Slide 42 — Approximation of M/M/K
- ~
- An M/M/1 k times faster + a constant value (no queue)
- Mean
- Service
- Time
*[images: s042_k1.png (271x68), s042_k2.png (1950x868), s042_k3.png (209x138), s042_k4.png (43x70), s042_k5.png (120x70)]*

## Slide 43 — Comparing Server Organizations in terms of Response time
- same load
- Which solution provides lower response time R?
*[images: s043_k1.png (1950x868), s043_k2.png (176x119)]*
*Notes:* La teoria delle code ci permette di rispondere ad alcune domande più semplici

## Slide 44 — Comparing Server Organizations
- Response time:
- - FDM > M/M/1:one server might be idle whileanother has a long line
- - Low load, M/M/1 k times < M/M/k: processing is dominant on queueing
- - High load, M/M/1 ≈ M/M/k: queuing is dominant
*[images: s044_k1.png (1088x252), s044_k2.png (1950x868), s044_k3.png (582x228)]*
*Notes:* Far notare che > è negativo in questo caso Stressare sul fatto che le stesse soluzioni non hanno tutte lo stesso costo implementativo

## Slide 45 — Comparing Server Organizations
*[images: s045_k1.png (1088x252), s045_k2.png (582x228), s045_k3.png (411x196), s045_k4.png (983x270), s045_k5.png (1950x868), s045_k6.png (328x95)]*
*Notes:* Far notare che > è negativo in questo caso Stressare sul fatto che le stesse soluzioni non hanno tutte lo stesso costo implementativo

## Slide 46 — Queuing Networks
*[images: s046_k1.png (1766x1396)]*

## Slide 47 — Open Jackson Networks (simplified)
- An open queueing network composed by M/M/k queues can be analyzed piecewise, namely the performance metrics of the single queues can be computed independently and the performance metrics for the entire network can be obtained by composition
- All queues receives the same arrivals at rate λ
- _> it is possible to assume that a request passes through a queue multiple times
- _> it is possible to associate probabilities to the arrows interconnecting queues

## Slide 48 — Visits
- p = 0.3
- V = 0.3
- p = 0.5
*[images: s048_k1.png (1609x293), s048_k2.png (639x458), s048_k3.png (885x438), s048_k4.png (1030x419)]*

## Slide 49 — Service Demand
*[images: s049_k1.png (1588x207), s049_k2.png (293x57), s049_k3.png (1599x262)]*

## Slide 50 — Response Time and Residence Time
- R’i  average residence time is the average time spent by a request at queue i during its staying in the system
- It can be greater or smaller than the response time depending on the number of visits.
- Ri
- R’i
- Ri  average response time is the average time spent in queue i when a request enters the station
*[images: s050_k1.png (1030x419), s050_k2.png (1030x419)]*

## Slide 51 — Response, Residence, Service, and Demand
- Note that the relation between Residence Time and Response Time is the same as the one between Demand and Service.
*[images: s051_k1.png (126x62), s051_k2.png (1585x261)]*

## Slide 52 — Little and Utilization Laws with Visits
*[images: s052_k1.png (374x62)]*

## Slide 53 — Network Performance Indices
- The average total number of requests in the system can be computed as the sum of the average number of requests at each station:
*[images: s053_k1.png (1587x138), s053_k2.png (69x20), s053_k3.png (122x35)]*

## Slide 54 — Network Performance Indices
- The average Response Time represents the average time spent by the requests in the system: it can be computed as the sum of the Residence Times of the jobs at all the stations
- Note the discrepancy: the system response time is the sum of residence times and not of the response times at the stations.
- Note that Little's law continues to be valid system-wise using the network performance indices:
*[images: s054_k1.png (117x35), s054_k2.png (498x35)]*

## Slide 55 — Single Queue Analysis in Open Jackson Network
- Response time i
- Number of requests i
- Utilization/load i
- Residence time i
- Response time network
- NOTE: if all Vi = 1 it is possible to compute the performance metrics using M/M/k formulas, otherwise formulas are slighly different (there are valid for what ever value of Vi
*[images: s055_k1.png (1357x166), s055_k2.png (117x35), s055_k3.png (232x55)]*

## Slide 56 — Bottleneck Identification (open network)
*[images: s056_k1.png (1588x138), s056_k2.png (257x22), s056_k3.png (125x22), s056_k4.png (910x88), s056_k5.png (68x22), s056_k6.png (105x22), s056_k7.png (135x55)]*

## Slide 57 — Open Jackson Networks - Multiple Classes
- (Multiple classes)
- If the arrivals associated to each workload component (more than one) are all exponentially distributed, then the single workload components can be analyzed almost independently
- It is necessary to know:
- All the arrival rates λr
- All the demands associated to each class Di,r
- Details available in Chapter 9 - D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models and methods.
*[images: s057_k1.png (43x40), s057_k2.png (44x40), s057_k3.png (45x40), s057_k4.png (127x43)]*
*Notes:* Una delle cose complicate, può essere definire le units of work. Sono state dette solo alcune delle carattestische delle queuing networks

## Slide 58 — Closed Networks
- Finite population: M source of requests
- Each source submits a request, waits for the response, composes a new request (”thinking”) to be submitted to the system
- The time spent by the source from the time a response to a request is received and the next request is submitted is called think time
- Z = average think time
- Details available in Chapter 9 - D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models and methods.
*[images: s058_k1.png (1710x656)]*

## Slide 59 — Performance model validation and calibration
*[images: s059_k1.png (1069x697)]*
*Notes:* At least two among measurements, analitical models and simulations

## Slide 60 — References
- D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models and methods. Prentice Hall, PTR
- Quantitative System Performance, Computer System Analysis Using Queueing Network Models. Edward D. Lazowska, John Zahorjan, G. Scott Graham, Kenneth C. Sevcik https://homes.cs.washington.edu/~lazowska/qsp/
- L. Kleinrock: Queueing Systems, Vol. 1:Theory, John Wiley & Sons
- Java Modelling Tools – JMT https://jmt.sourceforge.net/
- R. Jain, "The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling,“ https://www.cin.ufpe.br/~rmfl/ADS_MaterialDidatico/PDFs/performanceAnalysis/Art%20of%20Computer%20Systems%20Performance%20Analysis%20Techniques.pdf
