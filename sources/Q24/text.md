## Slide 1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Science  AA 2022/2023
- LECTURE 24 : DEPENDABILITY EVALUATION

## Slide 2 — Recall: Very Basics for Dependability Evaluation
- Collect measures
- Note that it is assumed that the system is available for measurements!
*[images: s002_k1.png (903x680)]*

## Slide 3 — Recalls: Dependability
- Dependability is the ability of a system to deliver a service that can justifiably be trusted, it is the ability to avoid service failures that are more frequent and more severe than is acceptable.
- Availability: readiness for correct service
- Reliability: continuity of correct service
- Integrity: absence of improper service
- …
- Robustness: Dependability with respect to external faults which characterizes a system reaction to a specific class of faults
*Notes:* Dire qualcosa sulle security metrics

## Slide 4 — Recalls: Threats
- Having a service failure means that there exists at least a deviation of the system behavior from the correct service state
- The deviation from the correct state is called an error
- The adjudged or hypothesized cause of an error is called a fault
*[images: s004_k1.jpg (1339x99), s004_k2.png (2048x484)]*

## Slide 5 — Recalls: Means
  - Prevent the occurrence or introduction of faults
- Fault Prevention
  - Avoid service failures in the presence of faults
- Fault Tolerance
  - Reduce the number and severity of faults
- Fault Removal
  - Estimate the present number, the future incidence and the likely consequences of faults
- Fault Forecasting
- Aim to provide the ability to deliver a service that can be trusted
- Aim to justify that the system is likely to meet its functional, dependability and security requirements
*Notes:* Domanda: cosa avete visto finora negli esempi?

## Slide 6 — Example: Registers
- Which means are applied (Prevention, Tolerance, Removal, Forecasting)?
*[images: s006_k1.png (2048x1127), s006_k2.png (2048x1033)]*
*Notes:* Domanda: far ragionare sulla capacità di tolleranza ai guasti ed i fault

## Slide 7 — Downtime Cost
- https://medium.com/@FedakV/how-much-does-your-server-downtime-cost-it-outsourcing-company-it-svit-9cf2a206f28
- “Instead of minimizing the downtime cost, minimize the chance of it happening!”
*[images: s007_k1.png (1140x595), s007_k2.jpg (755x779)]*

## Slide 8 — Why (again) fault tolerance?
- Should we necessarily care about making a system fault tolerant?
- Think about the number of involved component and their scale
- The probability of a single fault occurrence
- X number of “components”
- X dependencies ( _> cascading effects)
- “at Google’s scale failures with one in a million odds are occurring several times a second”

## Slide 9 — Redundancy
- Fault tolerance in computer system is achieved through redundancy in hardware, software, information, and/or time.
- Redundancy is simply the addition of information, resources, or time beyond what is needed for normal system operation.
- Redundancy can provide additional capabilities within a system. But, redundancy can have very important impact on a system's performance, size, weight and power consumption.

## Slide 10 — Redundancy
- Hardware redundancy is the addition of extra hardware, usually for the purpose either detecting or tolerating faults.
- Software redundancy is the addition of extra software, beyond what is needed to perform a given function, to detect and possibly tolerate faults.
- Information redundancy is the addition of extra information beyond that required to implement a given function; for example, error detection codes.
- Time redundancy uses additional time to perform the functions of a system such that fault detection and often fault tolerance can be achieved. Transient faults are tolerated by this approach.

## Slide 11 — Redundancy vs Diversity
- Redundancy contributes to improve the system dependability…
- … but it does not guarantee alone a higher level of security (robustness)
  - If you replicate using exact clones, the attacker will not have a harder time.
- To improve security you need to apply diversity in
  - Hardware
  - Software
  - Network configuration

## Slide 12 — Techniques for Dependability Evaluation
- The dependability evaluation of a system can be carried out either:
- experimentally (heuristic): a system prototype is built, and empirical statistical data are used to evaluate the system’s metrics:
  - by far more expensive and complex than the analytic approach
  - building a system prototype may be impossible
  - experimental evaluation of dependability requires long observation periods
- analytical: dependability metrics are obtained by a mathematical model of the system:
  - mathematical models may not adequately represent the real system’s structure or the behavior of its components
  - simulation models may be a complementary helpful tool

## Slide 13 — Definition of Dependability Attributes
*[images: s013_k1.png (2048x1050)]*
*Notes:* Domanda: dato l’approccio che abbiamo avuto finora in valutare Workload e Performance, come immaginate

## Slide 14 — Definition of Dependability Attributes
- 𝝀(t) failure rate: the rate at which a component fails
*[images: s014_k1.png (548x113), s014_k2.png (2048x823), s014_k3.png (705x158), s014_k4.png (97x69)]*
*Notes:* Domanda: dato l’approccio che abbiamo avuto finora in valutare Workload e Performance, come immaginate

## Slide 15 — Example
- Let us assume we have 20 independent replicas of a component
- Let them operate for a period of time, let us say 1000 hours
- During the period of 1000 hours, 6 of them fail.
- Specifically, they fail at the following hours (assuming t0 = 0h):
- 550, 480, 680, 790, 860, 620
- Operating time:
- 20 - 6 non failing components working 1000 hours (the whole period)
*[images: s015_k1.png (1775x265), s015_k2.png (548x113)]*

## Slide 16 — Bathtube Curve – Hardware Failure Frequency
*[images: s016_k1.png (1220x696)]*

## Slide 17 — Definitions
- Failure Function Q(t):
- probability that a component fails for the first time in the time interval (0,t)
- it’s a cumulative distribution function:
*[images: s017_k1.png (611x191), s017_k2.png (356x334)]*

## Slide 18 — Definitions: Reliability function
- Reliability Function R(t):
- probability that a component functions correctly in the time interval (0,t)
*[images: s018_k1.png (226x71), s018_k2.png (592x170), s018_k3.png (357x333)]*

## Slide 19 — Definitions: Reliability function
- For the special case in which 𝝀(t) is a constant and independent of time
- MTTF
- MTTF
- MTTF
- It is possible to evaluate the reliability of a component also cases where 𝝀(t) is not constant through the Weibull distribution
*[images: s019_k1.png (340x97), s019_k2.png (154x63), s019_k3.jpg (1444x938)]*

## Slide 20 — Example ([1] Section 6.4)
*[images: s020_k1.png (675x646), s020_k2.png (357x333)]*

## Slide 21 — Software Failure Rate over Lifetime
*[images: s021_k1.png (1770x750)]*

## Slide 22 — Repairable Systems
- In the case of repairable systems, besides the “fault occurrence” event, the event “repairing” or “replacement” of the faulty components has to be considered:
- MTBF (Mean Time Between Fault): Expected time before a new failure
- MTTR (Mean Time To Repair): The average time to repair or replace a faulty entity
*[images: s022_k1.png (1294x728)]*

## Slide 23 — Availability
*[images: s023_k1.png (1653x828)]*

## Slide 24 — (Steady-State) Availability Combinatorial Evaluation
- Availability is the the fraction of time that a component/system is operational
- MTBF
- MTBF
- MTBF
*[images: s024_k1.png (1294x728), s024_k2.png (133x53), s024_k3.png (135x52), s024_k4.png (195x25), s024_k5.png (173x25), s024_k6.png (87x25), s024_k7.png (250x55)]*

## Slide 25 — (Steady-State) Availability Combinatorial Evaluation
- Availability is the the fraction of time that a component/system is operational
- Steady state:
- Availability
- Eigenvalue = 1
*[images: s025_k1.png (1294x728), s025_k2.png (198x77), s025_k3.png (252x74), s025_k4.png (368x60), s025_k5.png (215x40), s025_k6.png (365x72), s025_k7.png (123x35), s025_k8.png (192x69), s025_k9.png (191x70)]*

## Slide 26
*[images: s026_k1.png (514x195), s026_k2.png (510x291), s026_k3.png (510x291), s026_k4.png (510x291), s026_k5.png (260x76)]*

## Slide 27 — Reliability/Availability Combinatorial Evaluation - Interconnections
- Most common component interconnections are:
- – Serial
- – Parallel
- – Hybrid M out of N

## Slide 28 — Serial Interconnection
- “The probability of an event expressed as the intersection of independent event is the product of the probabilities of the independent events”
*[images: s028_k1.png (727x514), s028_k2.png (368x115)]*

## Slide 29 — Parallel Interconnection
*[images: s029_k1.png (753x525), s029_k3.png (598x102)]*

## Slide 30 — Evaluation Example
- Which solution is more available?
- s
*[images: s030_k1.png (612x495), s030_k2.png (814x402), s030_k6.png (162x54), s030_k7.png (228x51), s030_k8.png (248x53), s030_k9.png (264x54)]*

## Slide 31 — Hybrid M out of N
*[images: s031_k1.png (737x501), s031_k3.png (219x82)]*

## Slide 32 — SLA – Classes of Availability
*[images: s032_k1.png (586x289)]*

## Slide 33 — Standard Techniques to Increase a component Availability
- Hot-Standby: A working replica ready to be part of the system
- Cold-Standby: A replica that can be started and, after a period of time, is ready to be part of the system.

## Slide 34 — Performability in a nutshell
- Informally: aggregated measure of availability and performances
- Identify the states in which the system can be found (with respect to possible faults)
- Compute the probability of being in every of these states
- Compute the performance metrics in every of these states
- Aggregate
*[images: s034_k1.png (574x463)]*

## Slide 35 — Example
- A service is provided by 3 types of components (e.g., database, web server, and an application), referred to as A, B, and C. At least one instance of each component must be available to provide the service. Only one instance is deployed for components A and C, while two instances of component B are deployed.
- Assuming that all failures and recoveries are independent of each other, that the failure rates of the three components A, B, and C are 0.2, 0.5, and 0.3 failures per day, respectively, and that the average time to repair components A, B, and C is 2 hours, 3 hours, and 1.5 hours, respectively, is the service available at least 98% of the time? If not, is the availability target met by adding an additional instance of one of the components?

## Slide 36
*[images: s036_k1.png (708x585)]*

## Slide 37 — Extra Material

## Slide 38 — Intro to Chaos Engineering
- Solutions to distributed system problems are designed over a set of assumptions (the system model)
- _> their correctness rely on these assumptions.
- What events can invalidate an assumption?
- What is the probability of occurrence of such events?
- What happens if part of them are not verified?

## Slide 39 — Intro to Chaos Engineering
- Practically, how dependability is evaluated and proven today by the bigger tech companies:
- Netflix, Google, Amazon, Microsoft, Dropbox, Yahoo!, Uber, cars.com, Gremlin Inc., University of California, Santa Cruz, SendGrid, North Carolina State University, Sendence, Visa, New Relic, Jet.com, Pivotal, ScyllaDB, GitHub, DevJam, HERE, Cake Solutions, Sandia National Labs, Cognitect, Thoughtworks, and O’Reilly Media …
- It follows dependability evaluation and testing
- Prerequisites for Chaos Engineering:
  - Be almost sure that the system is resilient to real-world events such as service failures and network latency spikes
  - Have a monitoring system that can be used to determine the current state of the system

## Slide 40 — Intro to Chaos Engineering
- It is still a relatively new discipline within software development
- “Over the past three years, the question has changed from “Should we do Chaos Engineering?” to “What’s the best way to get started doing Chaos Engineering?””
- The story begins at Netflix in 2008,
- moving from their datacenter to the cloud: necessitate horizontally scaled components + the single points of failure.
- It took eight years to fully extract themselves from the datacenter.
- AWS: instances occasionally blinked out of existence with no warning.
- The streaming service was facing availability deficits due to the high frequency of instance instability events.

## Slide 41 — Intro to Chaos Engineering
- Chaos Monkey, a very simple app: go through a list of clusters, pick one instance at random from each cluster, and at some point, during business hours, turn it off without warning (vanishing instances affected service availability).
- Chaos Monkey gave them a way to proactively test everyone’s resilience to the failure and do it during business hours so that people could respond to any potential fallout when they had the resources to do so.
- Chaos Monkey forced everyone to be highly aligned toward the goal of being robust enough to handle vanishing instances, it doesn’t suggest the solution.

## Slide 42 — Intro to Chaos Engineering
- December 24, 2012, Christmas Eve. AWS suffered a rolling outage of elastic load balancers (ELBs). These components connect requests and route traffic to the compute instances where services are deployed.
- Could something similar be built to solve the problem of vanishing regions?
- AWS wouldn’t allow Netflix to take a region offline (something about having other customers in the region) so instead this was simulated.
- Chaos Kong were routinely conducted to verify that Netflix had a plan of action in case a single region went down.
- 2015: Netflix had Chaos Monkey and Chaos Kong, working on the small scale of vanishing instances and the large scale of vanishing regions, respectively.

## Slide 43 — Dependability of Complex Systems
- Chaos Engineering was born of necessity in a complex distributed software system.
- A simple system is one in which a person can comprehend all of the parts, how they work, and how they contribute to the output.
- A complex system, by contrast, has so many moving parts, or the parts change so quickly that no person is capable of holding a mental model of it in their head.
- In simple systems, one person, usually an experienced engineer, can orchestrate the work of several engineers.
*[images: s043_k1.png (644x194)]*

## Slide 44 — Birth of Chaos Engineering
- Principles of Chaos Engineering https://principlesofchaos.org/
- The discipline was officially formalized.
- Chaos Engineering is the discipline of experimenting on a distributed system in order to build confidence in the system’s capability to withstand turbulent conditions in production.
- The facilitation of experiments to uncover systemic weaknesses

## Slide 45 — Principles lists
- The Principles lists five advanced practices that set the gold standard for a Chaos Engineering practice:
- • Build a hypothesis around steady-state behavior
- • Vary real-world events
- • Run experiments in production
- • Automate experiments to run continuously
- • Minimize blast radius

## Slide 46 — 1) Hypothesize about steady state
- Model with a steady state = Expected values of the business metrics
- Balance for the choice of the metrics _> Relationship between the chosen metric and the impact on the clients
- Engineering effort required to collect the data : measurability and accuracy
- _> Latency between the metric and the ongoing behavior of the system (almost) real time
- 1. Start by defining “steady state” as some measurable output of a system that indicates normal behavior.
- 2. Hypothesize that this steady state will continue in both the control group and the experimental group.
- _> focusing on the way the system is expected to behave and capturing that in a measurement.

## Slide 47 — 2) Vary Real-World Events
- Introduce variables that reflect real-world events like servers that crash, hard drives that malfunction, network connections that are severed, etc.
- From the distributed system perspective, almost all interesting availability experiments can be driven by affecting latency or response type.
- Terminating an instance is a special case of infinite latency.
- It follows that most availability experiments can be constructed with a mechanism to vary latency and change status codes.
- _> Try to disprove the hypothesis by looking for a difference in steady state

## Slide 48 — 3) Run Experiments in Production
- Experimentation teaches you about the system you are studying.
- If you are experimenting on a Staging environment, then you are building confidence in that environment.
- This principle is not without controversy. Certainly, in some fields there are regulatory requirements that preclude the possibility of affecting the Production systems. In some situations, there are insurmountable technical barriers to running experiments in Production.
- In most situations, it makes sense to start experimenting on a Staging system, and gradually move over to Production once the kinks of the tooling are worked out.

## Slide 49 — Experimentation, not testing
- Testing, strictly speaking, does not create new knowledge.
- Testing requires that the engineer writing the test knows specific properties about the system that they are looking for.
- Complex systems are opaque to that type of analysis.
- Tests make an assertion, based on existing knowledge, and then running the test collapses the valence of that assertion, usually into either true or false.
- Experimentation, on the other hand, creates new knowledge.
- Experiments propose a hypothesis, and as long as the hypothesis is not disproven, confidence grows in that hypothesis. If it is disproven, then we learn something new.

## Slide 50 — 4) Automate Experiments to Run Continuously
- To cover a larger set of experiments than humans can cover manually.
- Automation provides a means to scale out the search for vulnerabilities that could contribute to undesirable systemic outcomes.
- To empirically verify our assumptions over time, as unknown parts of the system are changed.

## Slide 51 — 5) Minimize Blast Radius
- By using a tightly orchestrated control experiments can be constructed in such a way that the impact of a disproved hypothesis on customer traffic in Production is minimal.

## Slide 52 — About Minimize Blasting Radius
- The Chernobyl disaster of 1986 is one of the most infamous examples of a catastrophic industrial failure. Workers at the nuclear power plant were carrying out an experiment to see whether the core could still be sufficiently cooled in the event of a power loss. Despite the potential for grave consequences, safety personnel were not present during the experiment, nor did they coordinate with the operators to ensure that their actions would minimize risk.
- During the experiment, what was supposed to just be a shutdown of power led to the opposite; the power surged and led to several explosions and fires, leading to radioactive fallout that had catastrophic consequences for the surrounding area. Within a few weeks of the failed experiment, thirty-one people died, two of whom were workers at the plant and the rest of whom were emergency workers who suffered from radiation poisoning.

## Slide 53 — 5) Minimize Blasting Radius
- Try to architect your experimentation in a way that lets you have a high level of granularity, and target the smallest possible unit, whatever that is in your system.
- You should always have an eye on your metrics and be able to quickly terminate an experiment if anything seems to be going wrong in unexpected and impactful ways.

## Slide 54 — “Hope is not a strategy”
- Disaster testing helps prove a system’s resilience when failures are handled gracefully and exposes reliability risks in a controlled fashion when things are less than graceful.
- Exposing reliability risks during a controlled incident allows for thorough analysis and preemptive mitigation, as opposed to waiting for problems to expose themselves by means of circumstance alone, when issue severity and time pressure amplify missteps and force risky decisions based on incomplete information
- Becoming familiar with and preparing for uncommon combinations of failures.

## Slide 55 — “Hope is not a strategy”
- As engineers we are frequently unaware of the implicit assumptions that we build into systems until these assumptions are radically challenged by unforeseen circumstances.
- There are events purposefully imposed: software updates, OS patches, regular hardware and facility maintenance, and other threats that commonly occur.
- Need to be open to unexpected consequences, and practice recovery as best we can.
- One of the most difficult aspects of running a successful Chaos Engineering practice is proving that the results have business value.

## Slide 56 — Getting to Basic Fault Tolerance
- First and foremost, keep spare capacity online.
- Once you have spare capacity available, consider how to remove malfunctioning computers from service automatically. Don’t stop at automatic removal,
- Carry on to automatic replacement.
- Replacement instances must enter service in less than the mean time between failures.

## Slide 57 — DiRT (Google)
- DiRT tests must have no service-level objective breaking impact on external systems or users
- Service levels should not be degraded below the standard objectives already set by the owning teams.
- A key point of Google’s approach to Chaos Engineering is that we prefer “controlled chaos” when possible.
- When designing a test, you should weigh the costs of internal user disruptions and loss of goodwill carefully against what you stand to learn.

## Slide 58 — Example of Software Experiments
- Run at service levels
- Run without dependencies
- People outages
- Release and rollback
- Incident management procedures
- Datacenter operations
- Capacity management
- Business continuity plans
- Data integrity
- Networks
- Monitoring and alerting
- Reboot everything

## Slide 59 — Prioritize Experiments
- There is no way to identify all possible incidents in advance, much less to cover them all with chaos experiments.
- To maximize the efficiency of your effort to reduce system failures you should prioritize different classes of incidents.
- How often does this happen?
- How likely are you to deal with the event gracefully?
- There will be events that you don’t need to investigate, since you accept total loss. On the other hand, there will be events you certainly won’t allow to take you down. Prioritize experiments against those to make sure your assumptions on reliability and robustness are being met conscientiously and continuously.
- How likely is this to happen? once the event is imminent, you must prioritize testing against such events ahead of anything else.
- Your answers to these questions should be based on the business needs of your prod‐ uct or service. The satisfaction of reliability goals with respect to business needs should match expectations set with your customers. It’s always best to explicitly check with stakeholders whether your plans for reliability land within acceptable margins.

## Slide 60 — The Case for Security Chaos Engineering
- SCE allows teams to proactively, safely discover system weakness before they disrupt business outcomes.
- There is no single root cause for failure
- The reality is that most of the malicious code such as viruses, malware, ransomware, and the like habitually take advantage of low-hanging fruit.
- This can take the form of weak passwords, default passwords, outdated software, unencrypted data, weak security measures in systems, and most of all they take advantage of unsuspecting humans’ lack of understanding of how the complex system actually functions.

## Slide 61 — The Case for Security Chaos Engineering
- Remove the Low-Hanging Fruit!
- If we always operated in a culture where we expect humans and systems to behave in unintended ways, then perhaps we would act differently and have more useful views regarding system behavior.
- Instead of simply reacting to failures, the security industry has been overlooking valuable chances to further understand and nurture incidents as opportunities to proactively strengthen system resilience.

## Slide 62 — The Case for Security Chaos Engineering
- The most common way we discover security failures is when a security incident is triggered.
- Security incidents are not effective signals of detection, because at that point it’s already too late.
- SCE introduces observability plus rigorous experimentation to illustrate the security of the system. Observability is crucial to generating a feedback loop.
- Injecting security events into our systems helps teams understand how their systems function as well as increase the opportunity to improve resilience.
- By running security experiments continuously, we can evaluate and improve our understanding of unknown vulnerabilities before they become crisis situations.

## Slide 63 — The Case for Security Chaos Engineering
- SCE addresses a number of gaps in contemporary security methodologies such as Red and Purple Team exercises.
- The goal of these exercises is the collaboration of offensive and defensive tactics to improve the effectiveness of both groups in the event of an attempted compromise.
- These techniques remain valuable but differ in terms of goals and techniques. Combined with SCE, they provide a more objective and proactive feedback mechanism to prepare a system for an adverse event than when implemented alone.
- SCE utilizes simple isolated and controlled experiments instead of complex attack chains involving hundreds or even thousands of changes.

## Slide 64 — Security Chaos Engineering Tool: ChaoSlingr
- ChaoSlingr was originally designed to operate in Amazon Web Services (AWS).
- It proactively introduces known security failure conditions through a series of experiments to determine how effectively security is implemented.
- ChaoSlingr was developed to uncover, communicate, and address significant weaknesses proactively, before they impacted customers in production.
- ChaoSlingr demonstrates how Chaos Engineering experiments can be constructed and executed to provide security value in distributed systems.
- The majority of organizations utilizing ChaoSlingr have since forked the project and constructed their own series of security chaos experiments using the framework provided by the project as a guide.

## Slide 65 — Final Comments
- All of these advanced principles are presented to guide and inspire, not to dictate.
- It is currently under introduction of several no tech realities
- Chaos Engineering serves as an instrument to discover real systems behavior and real dependency graphs.
- Chaos Engineering is also applied extensively in companies and industries that aren’t considered digital native, like large financial institutions, manufacturing, and healthcare.
- Remember you’re not doing anything that would not happen in real life.

## Slide 66 — Chaos Engineering References
- _> Ali Basiri, Niosha Behnam, Rudd de Rooij, Lorin Hochstein, Luke Kosewski, Justin Reynolds, Casey
- Rosenthal, “Chaos Engineering,” in IEEE Software, vol. 33, no. 3, pp. 35-41, May-June 2016,
- https://doi.org/10.1109/MS.2016.60
- _> Casey Rosenthal, Lorin Hochstein, Aaron Blohowiak, Nora Jones, Ali Basiri,
- Chaos Engineering, O'Reilly  Media, Inc., August 2017
- _> Casey Rosenthal and Nora Jones,
- Chaos Engineering – System Resiliency in practice, O'Reilly Media, Inc., April 2020,
- _> https://www.gremlin.com/state-of-chaos-engineering/2021/

## Slide 67 — References
- Availability, MTTR, and MTBF for SaaS Defined https://medium.com/@daveowczarek/availability-mttr-and-mtbf-for-saas-defined-66b618ac1533
- A. Avizienis, J.-C. Laprie, B. Randell, C. E. Landwehr: Basic Concepts and Taxonomy of Dependable and Secure Computing. https://ieeexplore.ieee.org/document/1335465/
- Billinton, Allan - Reliability Evaluation of Engineering Systems
- D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models and methods. Prentice Hall, PTR
