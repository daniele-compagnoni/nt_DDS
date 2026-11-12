## Slide 1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Science  AA 2023/2024
- LECTURE 25 : BUILDING A PERFORMANCE MODEL 2 – SIMULATION

## Slide 2 — Recall: Very Basics for Dependability Evaluation
- Collect measures
- Note that it is assumed that the system is available for measurements!
*[images: s002_k1.png (903x680)]*

## Slide 3 — When analytical models are not enough?
- Many systems are highly complex
- _> Valid mathematical models of them are themselves complex, precluding any possibility of an analytical solution (like the ones we’ve seen for M/M/1 or Jackson’s Networks)
- In this case, the model must be studied by means of simulation, i.e., numerically exercising the model for the inputs in question to see how they affect the output measures of performance
- = Model the main behaviours of the system through a computer program

## Slide 4 — System Simulation Intro
- System
- Discrete
- The state variables change instantaneously at separated points in time
- Continuous
- The state variables change continuously with respect to time
- Hybrid
- Some variables are continuous others are discrete
- A system is defined to be a collection of entities that act and interact together toward the accomplishment of some logical end.
- We define the state of a system to be that collection of variables necessary to describe a system at a particular time, relative to the objectives of a study.
- We categorize systems to be of two types, discrete and continuous.
- A discrete system is one for which the state variables change instantaneously at separated points in time.
- A continuous system is one for which the state variables change continuously with respect to time.
*Notes:* Una BANCA è un Sistema discrete (esempio di variabile #client) Un AEROPLANO è un Sistema continuo (variabili posizione, velocità etc. variano continuamente in funzione del tempo)

## Slide 5 — Simulation Model
- Time
- Static
- Dynamic
- Components Nature
- Deterministic
- Stochastic
- Relevant Variables Nature
- Continuous
- Discrete
- Computer simulation is the process of mathematical modelling, performed on a computer, which is designed to predict the behavior of, or the outcome of, a real-world or physical system
- Simulation = Computer programs (in our context)
*Notes:* Static: indipendenti dal tempo, Dynamic dipendenti dal tempo

## Slide 6 — Discrete-Event Simulation
- Discrete-event simulation concerns the modeling of a system as it evolves over time by a representation in which the state variables change instantaneously at separate points in time (In more mathematical terms, we might say that the system can change at only a countable number of points in time)
- These points in time are the ones at which an event occurs, where an event is defined as an instantaneous occurrence that may change the state of the system
- Between consecutive events, no change in the system is assumed to occur
*[images: s006_k1.png (1078x340)]*

## Slide 7 — Discrete-Event Simulation
- We must keep track of the current value of simulated time as the simulation proceeds, and we also need a mechanism to advance simulated time from one value to another
- simulation clock is the variable in a simulation model that gives the current value of simulated time
- Two principal approaches have been suggested for advancing the simulation clock
- next-event time advance: simulation time can directly jump to the occurrence time of the next event
- fixed-increment time advance: where time is broken up into small time slices and the system state is updated according to the set of events/activities happening in the time slice
- There is generally no relationship between simulated time and the time needed to run a simulation on the computer

## Slide 8 — Components and Organization of a Discrete-Event Simulation Model
- System state
- The collection of state variables necessary to describe the system at a particular time
- Simulation clock
- A variable giving the current value of simulated time
- Event list
- A list containing the next time when each type of event will occur
- Statistical counters
- Variables used for storing statistical information about
- system performance
- Initialization routine
- A subprogram to initialize the simulation model at time 0
- Timing routine
- A subprogram that determines the next event from the event
- list and then advances the simulation clock to the time when that event is to occur

## Slide 9 — Components and Organization of a Discrete-Event Simulation Model
- Event routine
- A subprogram that updates the system state when a particular
- type of event occurs (there is one event routine for each event type)
- Library routines
- A set of subprograms used to generate random observations from probability distributions that were determined as part of the simulation
- model
- Report generator
- A subprogram that computes estimates (from the statistical counters) of the desired measures of performance and produces a report when the simulation ends
- Main program
- A subprogram that invokes the timing routine to determine the next event and then transfers control to the corresponding event routine to update the system state appropriately. The main program may also check for termination and invoke the report generator when the simulation is over.

## Slide 10 — How Simulation Evolves: next-event time progression
- With the next-event time-advance approach, the simulation clock is initialized to zero and the times of occurrence of future events are determined.
- The simulation clock is then advanced to the time of occurrence of the most imminent (first) of these future events, at which point the state of the system is updated to account for the fact that an event has occurred, and our knowledge of the times of occurrence of future events is also updated. Then the simulation clock is advanced to the time of the (new) most imminent event, the state of the system is updated, and future event times are determined, etc.
- This process of advancing the simulation clock from one event time to another continues until some prespecified stopping condition is satisfied. Since all state changes occur only at event times for a discrete event simulation model, periods of inactivity are skipped over by jumping the clock from event time to event time.

## Slide 11 — Example: Simulation of a Single-server Queueing System
- Consider a single-server queueing system for which the interarrival times A1, A2, . . . are independent and identically distributed (IID) random variables
- The simulation will begin in the “empty-and-idle” state, i.e., no customers are present and the server is idle.
- At time 0, we will begin waiting for the arrival of the first customer, which will occur after the first interarrival time A1
- The simulation will stop when the nth customer enters service
*[images: s011_k1.png (498x186)]*

## Slide 12 — Example: Simulation of a Single-server Queueing System
- To measure the performance of this system, we will look at:
  - d(n): the expected average delay in queue of the n customers
  - q(n): average number of customers in the queue (but not being served)
    - Note that indicating n is necessary in the notation to underline that this average is taken over the time period needed to observe the n delays defining our stopping rule.
  - u(n): expected utilization of the server i.e., the expected proportion of time during the simulation that the server is busy (i.e., not idle).

## Slide 13 — Example: Simulation of a Single-server Queueing System
- The events for this system are
  - the arrival of a customer and
  - the departure of a customer (after a service completion)
- The state variables necessary to estimate d(n), q(n), and u(n) are
  - the status of the server (0 for idle and 1 for busy)
  - the number of customers in the queue,
  - the time of arrival of each customer in the queue

## Slide 14 — Example: Simulation of a Single-server Queueing System
- EXAMPLE
- We begin our explanation of how to simulate a single-server queueing system by showing how its simulation model would be represented inside the computer at time e0 = 0 and the times e1, e2, . . . , e13 at which the 13 successive events occur that are needed to observe the desired number ( n = 6) of delays in queue.
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Ai
- 0,4
- 1,2
- 0,5
- 1,7
- 0,2
- 1,6
- 0,2
- 1,4
- 1,9
- …
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Si
- 2,0
- 0,7
- 0,2
- 1,1
- 3,7
- 0,6
- …
- …
- …
- …
- WARNING!
- It is not necessary to declare what the time units are (minutes, hours, etc.), but only to be sure that all time quantities are expressed in the same units
- Inter-arrival times
- Service times
- All these times are computed by the simulation! How to compute them must be coded

## Slide 15 — Example: Simulation of a Single-server Queueing System
- t0
- e1
- Arrival user 1
- e4
- Departure user 1
- e2
- Arrival user 2
- e5
- Departure user 2
- e6
- Dep user 3
- t=0,4
- t=1,6
- t=2,1
- t=2,4
- t=2,8
- t=3,0
- e7
- Arrival user 4
- t=3,8
- t=4,9
- e9
- Departure user 4
- t=4,0
- t=5,6
- e10
- Arrival user 6
- t=8,6
- t=5,8
- t=7,2
- e3
- Arrival user 3
- e8
- Arrival user 5
- e11
- Arrival user 7
- e12
- Arrival user 8
- e13
- Departure user 5
- A1
- A2
- A3
- A4
- A5
- A6
- A7
- A8
- S1
- S2
- S3
- S4
- S4
- user 1
- user 2
- user 3
- user 4
- user 5
- user 6
- user 7
- user 8

## Slide 16 — Example: Simulation of a Single-server Queueing System
- t0
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Ai
- 0,4
- 1,2
- 0,5
- 1,7
- 0,2
- 1,6
- 0,2
- 1,4
- 1,9
- …
*[images: s016_k1.png (1604x623)]*

## Slide 17 — Example: Simulation of a Single-server Queueing System
- EXAMPLE
- t0
- e1
- Arrival user 1
- t=0,4
- A1
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Ai
- 0,4
- 1,2
- 0,5
- 1,7
- 0,2
- 1,6
- 0,2
- 1,4
- 1,9
- …
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Si
- 2,0
- 0,7
- 0,2
- 1,1
- 3,7
- 0,6
- …
- …
- …
- …
*[images: s017_k1.png (1604x623)]*

## Slide 18 — Example: Simulation of a Single-server Queueing System
- EXAMPLE
- t0
- e1
- Arrival user 1
- t=0,4
- A1
- e2
- Arrival user 2
- t=1,6
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Ai
- 0,4
- 1,2
- 0,5
- 1,7
- 0,2
- 1,6
- 0,2
- 1,4
- 1,9
- …
*[images: s018_k1.png (1611x620)]*

## Slide 19 — Example: Simulation of a Single-server Queueing System
- EXAMPLE
- t0
- e1
- Arrival user 1
- t=0,4
- A1
- e2
- Arrival user 2
- t=1,6
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Ai
- 0,4
- 1,2
- 0,5
- 1,7
- 0,2
- 1,6
- 0,2
- 1,4
- 1,9
- …
- t=2,1
- e3
- Arrival user 3
*[images: s019_k1.png (1602x624)]*

## Slide 20 — Example: Simulation of a Single-server Queueing System
- EXAMPLE
- t0
- e1
- Arrival user 1
- t=0,4
- A1
- e2
- Arrival user 2
- t=1,6
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- …
- Si
- 2,0
- 0,7
- 0,2
- 1,1
- 3,7
- 0,6
- …
- …
- …
- …
- t=2,1
- e3
- Arrival user 3
- e4
- Dep user 1
- t=2,4
*[images: s020_k1.png (1609x621)]*

## Slide 21 — Discrete Event Simulation Softwares
- https://en.wikipedia.org/wiki/List_of_discrete_event_simulation_software
*[images: s021_k1.png (1478x935)]*

## Slide 22 — SimPy
- The easiest to use! (Python)
- https://simpy.readthedocs.io/en/latest/
- General Discrete Event Simulator
- You have to define the evolution of everything!
- The behavior of active components (like vehicles, customers or messages) is modeled with processes.
- All processes live in an environment.
- They interact with the environment and with each other via events
*[images: s022_k1.png (400x146)]*

## Slide 23 — SimPy
- Processes are described by simple Python generators.
- Generator functions are a special kind of function that return a lazy iterator. These are objects that you can loop over like a list. However, unlike lists, lazy iterators do not store their contents in memory.
- During their lifetime, Processes create events and yield them in order to wait for them to be triggered.
- When a process yields an event, the process gets suspended. SimPy resumes the process, when the event occurs (we say that the event is triggered).
- An important event type is the timeout.
- Events of this type are triggered after a certain amount of (simulated) time has passed (e.g. to model service time).

## Slide 24 — Simply Simple Example
*[images: s024_k1.png (912x251), s024_k2.png (899x268)]*

## Slide 25 — Simply Process Interaction
*[images: s025_k1.png (901x512)]*

## Slide 26 — SimPy Resources
- SimPy offers three types of resources that help you modeling problems, where multiple processes want to use a resource of limited capacity
*[images: s026_k1.png (899x321), s026_k2.png (1079x140)]*

## Slide 27 — SimPy Queues Example
- Join the Shortest Queue (JSQ)
- https://bit.ly/2R1yWou
*[images: s027_k1.png (508x194)]*

## Slide 28 — OMNeT++
- OMNeT++ is an object-oriented modular discrete event network simulation framework. It has a generic architecture, so it can be (and has been) used in various problem domains:
- modeling of wired and wireless communication networks
- protocol modeling
- modeling of queueing networks
- modeling of multiprocessors and other distributed hardware systems
- evaluating performance aspects of complex software systems
- in general, modeling and simulation of any system where the discrete event approach is suitable and can be conveniently mapped into entities communicating by exchanging messages.
- Issue: how to model a specific network? It is always possible to measure the real-world?

## Slide 29 — OMNeT++
- OMNeT++ provides infrastructure and tools for writing simulations.
- An OMNeT++ model consists of modules that communicate with message passing.
- Simple modules can be grouped into compound modules and so forth; the number of hierarchy levels is unlimited
- The whole model, called network in OMNeT++, is itself a compound module.

## Slide 30 — OMNeT++
- Modules communicate with messages that may contain arbitrary data, in addition to usual attributes such as a timestamp.
- Simple modules typically send messages via gates, but it is also possible to send them directly to their destination modules.
- Gates are the input and output interfaces of modules: messages are sent through output gates and arrive through input gates.
- An input gate and output gate can be linked by a connection.

## Slide 31 — OMNeT++ : Building a Simulation
- An OMNeT++ model consists of the following parts:
- NED language topology description(s) (.ned files) that describe the module structure with parameters, gates, etc. (it provides a general description of the model). It always includes a network description, characterizing the whole model.
- Simple module sources. They are C++ files, with .h/.cc suffix. (they provide the logic of the modules defined through NED files)
- Configuration .ini file (provides the simulation parameter, used to describe several simulation scenarios)
- (optional) Message definitions (.msg files) that let one define message types and add data fields to them.OMNeT++ will translate message definitions into full-fledged C++ classes.

## Slide 32 — OMNeT++: Parameters
- Modules can have parameters. Parameters are used mainly to pass configuration data to simple modules, and to help define model topology.
- Parameters such as propagation delay, data rate and bit error rate, can be assigned to connections.
- Parameters can be of type double, int, bool, string and xml
- Parameters can be assigned in either the NED files or the configuration file omnetpp.ini., usually employed to describe several simulation scenarios

## Slide 33 — Simple Modules
- In OMNeT++, events occur inside simple modules. Simple modules encapsulate C++ code that generates events and reacts to events, implementing the behaviour of the module.
- ﻿Every simple module is derived from a basic class (cSimpleModule).
- The handleMessage() function will be called for every message that arrives at the module.
- The function should process the message and return immediately after that. The simulation time is potentially different in each call. No simulation time elapses within a call to handleMessage().
- Modules with handleMessage() are NOT started automatically. This means that you have to schedule self-messages (i.e. an event) from the initialize() function if you want a handleMessage() simple module to start working “by itself”, without first receiving a message from other modules.
- Simple modules may also define the finish() fuction which is called at the end of the simulations. It is usually employed to store collected statistics.

## Slide 34 — Starting an OMNeT++ Simulations
- ﻿Work on Linux or WSL: you will cry less!
- https://omnetpp.org/
- – before launching the simulation, we have to configure it by creating an initialization file (with suffix .ini) through New/Initialization File (ini).
- ﻿This file has to indicate at least one ned file containing the description of a network;
- ﻿– the launching of a simulation under IDE is done by clicking on a file with suffix ini (generally omnetpp.ini).
- Some OMNeT examples https://drive.google.com/drive/u/2/folders/1DMu8A8nao5PKP-fjQGgExANjlI3qTQA0

## Slide 35 — Plugins
- There are a lots of plugins defined for Omnet++
- INET model suite for wired, wireless and mobile networks https://inet.omnetpp.org/
  - INET provides modules that act as bridges between the simulated and real domains: you can simulate both the network and the application/system or only one of them
  - You can write your service and connect it to a simulated network in Omnet++ https://inet.omnetpp.org/docs/users-guide/ch-emulation.html
- Oversim: overlay and peer-to-peer network simulation framework http://www.oversim.org/
- Many others:
*[images: s035_k1.png (1292x170)]*

## Slide 36 — Many other simulators
- There exist so many simulators, each specialized in characterizing a specific domain and providing certain predefined models.
- QUANTAS: Quantitative User-friendly Adaptable Networked Things Abstract Simulator
- https://dl.acm.org/doi/10.1145/3524053.3542744
- Quantitative performance analysis of distributed algorithms.
- SimGrid https://simgrid.org/
- A framework for developing simulators of distributed applications targeting distributed platforms, which can in turn be used to prototype, evaluate and compare relevant platform configurations, system designs, and algorithmic approaches

## Slide 37 — Dependability Study Example
- Perform a dependability evaluation of a distributed protocol
- 1 - Perform theoretical evaluation
- Is the number and size of exchanged messages upper and/or lower bounded?
- Is the kind and number of tolerable fault characterizable?
- If the system is synchronous, it is possible to establish upper and lower bound on the time required to execute protocol’s operations?
- Is the load of the processes/link homogenous?
- …

## Slide 38 — Dependability Study Example 1
- Perform a dependability evaluation of a distributed protocol
- 2 - Perform experiments
- Simulation (qualitative)
  - Use a simulator (e.g., SimPy, Quantas, Simgrid, )
  - Code (Python, Java, etc.) a simulation the protocol execution (instantiate in a single script all the variables off all processes and simulate the execution of the distributed protocol) under certain scenario (i.e., with particular inputs or mimicking faults)
- Implementation (quantitative)
  - Code a concrete implementation of the protocol and deploys it (multiple OS-process deployment on a machine, Docker, Cloud provider)

## Slide 39 — Dependability Study Example 1
- Perform a dependability evaluation of a distributed protocol
- 2 - Perform experiments
- Define the workload
- Perform experiments (experimental plan) on specific settings you are interested to analyze
- Test the occurrence of some faults if of interest
- The way experiments are performed should be coherent with the aim of the evaluation. E.g. If the aim is to evaluate a concrete deployment, at least a minimal setting should be deployed (Docker for example) to forecast possible behaviours increasing the number of processes

## Slide 40 — Dependability Study Example 1
- Perform a dependability evaluation of a distributed protocol
- 3 - Validation and Forecasting
- If possible, try to define a performance and a dependability model and compare the results between the two models
- Is it possible to attempt to infer how the system may evolve in setting you cannot test/simulate?

## Slide 41 — References
- A. M. Law - Simulation modeling and analysis https://industri.fatek.unpatti.ac.id/wp-content/uploads/2019/03/108-Simulation-Modeling-and-Analysis-Averill-M.-Law-Edisi-5-2014.pdf
- https://en.wikipedia.org/wiki/Computer_simulation
- https://en.wikipedia.org/wiki/Discrete-event_simulation
- Ken Chen. Performance Evaluation by Simulation and Analysis with Applications to Computer Networks https://onlinelibrary.wiley.com/doi/book/10.1002/9781119006190
