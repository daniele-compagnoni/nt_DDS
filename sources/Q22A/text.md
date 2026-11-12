## Slide 1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Science  AA 2023/2024
- LECTURE 22A - OVERVIEW ON CAPACITY PLANNING
- Part of the material inside is taken from slides of profs Menascé, Almeida, Cardellini, and Ciciani

## Slide 2 — Dependability
- Dependability is the ability of a system to deliver a service that can justifiably be trusted,
- it is the ability to avoid service failures that are more frequent and more severe than is acceptable
- A service failure is an event that occurs when the delivered service deviates from correct service
- A correct service is delivered when the service implements its functional specifications in terms of
- functionality
- performance

## Slide 3
*[images: s003_k1.png (1200x649)]*

## Slide 4 — Example: online service
- SLA: We guarantee 99.5% uptime per month. If violated, customers get a refund.
  - It is a contractual obligation with consequences
  - Considering a month of 30 days → 43200 minutes
  - Max downtime = 0.5% * 43200 = 216 minutes
- SLO: Target availability: 99.9% per month
  - Max downtime = 0.1% * 43200 = 43.2 minutes
- SLI: What I observed this month
  - In May, the site was up 43170 minutes out of 43200 minutes
  - Uptime = 43170/43200=0.999 → 99.93%

## Slide 5 — SLA life cycle
- Runtime monitoring
*[images: s005_k1.png (505x444)]*

## Slide 6 — Why do performance affect correct service? Users' expectation
- Why do performance affect correct service?
- Users' expectation
- Users' expectation varies depending on what type of application they are using and even what portion of the application they are interacting with
*[images: s006_k1.png (594x334), s006_k2.png (626x461), s006_k3.png (500x500)]*

## Slide 7 — Ways to evaluate a system
- Models the relevant behaviours of the system
*[images: s007_k1.png (933x727)]*

## Slide 8 — Dependability Evaluation
- Collect measures
- Note that it is assumed that the system is available for measurements!
*[images: s008_k1.png (903x680)]*

## Slide 9 — How to achieve SLOs? Capacity Planning
- IT capacity planning consists in estimating the storage, hardware, software and connection infrastructure resources required over some future period to correctly support service provisioning
- Alternatively
- IT capacity planning is the process of predicting when the service levels will be violated as a function of the workload evolution, as well as the determination of the most cost-effective way of delaying system saturation
- → Adequate capacity
- Properly handle peaks and average behaviour

## Slide 10 — Why Do Capacity Planning?
- Naive solution, over-provisioning : resource provisioning by considering peak loads
- under-utilization
- higher costs than required
- over-provisioning
- optimum
*[images: s010_k1.png (538x806)]*

## Slide 11 — Why Do Capacity Planning?
- On the other hand, in case of under-provisioning
- Overload
- Poor performance
- Losses (users and SLA violations)
*[images: s011_k1.png (538x806)]*

## Slide 12 — Why Do Capacity Planning?
- Avoid financial losses
- Ensure customer satisfaction
- Preserve company’s external image
- It cheaper compared to deploying and testing
- Often you are in the design phase of a system
- Capacity planning problem cannot be solved instantaneously

## Slide 13 — A methodology for Capacity Planning
*[images: s013_k1.png (1352x940)]*

## Slide 14 — Understanding the environment
- The goal is to learn what kind of
- hardware (clients and servers)
- software (OS, middleware, applications)
- network connectivity and protocols
- SLA
- … (whatever may have an impact on the considered performance metrics)
- are present in the environment

## Slide 15 — Workload model
- The workload of a system is the set of all inputs that the system receives from its environment in a given period of time.
*[images: s015_k1.png (765x385)]*

## Slide 16 — Performance model
- Predicts performance metrics based on system description and workload parameters
- Estimates performance measures of a computer system for a given set of parameters
- Outputs: response times, throughputs, system resources utilizations, queue lengths, etc.
*[images: s016_k1.png (803x387)]*

## Slide 17 — Estimating performance measures
*[images: s017_k1.png (1589x420)]*

## Slide 18 — Parameters affecting performance metrics
- System parameters examples:
- load-balancing disciplines
- network protocols
- max. num of connections supported
- …
- Resource parameters examples:
- disk latency, transfer rate
- network bandwidth;
- CPU speed
- …
- Workload parameters examples
- WL intensity parameters:
  - num. of requests
  - num. of clients running an application
  - Burstiness
  - …
- WL service demand parameters:
  - CPU time per request
  - Disk usage per request
  - …

## Slide 19 — Cost model
- Categories:
- Hardware cost: machines, disks, routers, etc.
- Software cost: operating systems, middleware, etc.
- Telecommunication cost
- …
*[images: s019_k1.png (423x537)]*

## Slide 20 — Cost/performance analysis
- Assess possible scenarios
- For each scenario, predicts performance metrics and costs
- Comparing scenarios, get configuration, investment and personnel plans
- Assess payback: ROI (return of investment), company’s image, etc.
*[images: s020_k1.png (1352x564)]*

## Slide 21 — Elasticity
- Elasticity is the degree to which a system can adapt to workload changes by provisioning and de-provisioning resources in an autonomic manner, such that at each point in time the available resources match the current demand as closely as possible
*[images: s021_k1.png (546x794)]*

## Slide 22 — Elasticity Metrics
*[images: s022_k1.png (546x794)]*

## Slide 23 — Scalability
- Scalability is the property of a system to handle a growing amount of work
*[images: s023_k1.png (537x813)]*

## Slide 24 — Scalability: Vertical VS Horizontal
- Less complex
- Upgrade limitations
- Single point of failure
- Increased complexity
- No limit to the number of processes
- Increased resilience and fault tolerance
- Horizontal scale ⇏  Increase in performance metrics
*[images: s024_k1.png (782x614)]*

## Slide 25 — Reference
- D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models and methods. Chapter 5 (Available in the library inside Dipartimento di Ingegneria informatica, automatica e gestionale Antonio Ruberti)
