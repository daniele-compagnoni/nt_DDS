## Slide 1 — Dependable Distributed SystemsMaster of Science in Engineering in Computer Science  AA 2023/2024
- LECTURE 22B – MODELING THE WORKLOAD OF A SYSTEM
- Part of the material inside is taken from slides of profs Menascé, Almeida, and Ciciani

## Slide 2 — Performance and Workload
- The performance of a system depends heavily on the characteristics of its load
- More in detail, the performance provided by a system are mostly influenced by:
- The arrival pattern
- The service demands
- Characterize the workload

## Slide 3 — Workload
- The workload of a system is the set of all inputs that the system receives from its environment during a given period of time
- Since a real-user environment is generally not repeatable, it is necessary to study the real-user environments, observe the key characteristics, and develop a workload model that can be used repeatedly

## Slide 4 — Building a Workload Model
- A model is an abstraction of a generalized overview of a real system
- The level of detail of the model and the specific aspects of the real system that are considered in the model depends on the purpose of the model
- should not be more complex than is necessary to achieve its goal
*[images: s004_k1.png (765x385)]*

## Slide 5 — Workload Model Construction: Common Steps
- Specification of a point of view from which the workload will be analyzed (inside or outside the system?)
- Choice of the set of parameters that capture the most relevant characteristics of the workload for the purpose of the study
- Monitoring the system to obtain the raw performance data
- Analysis and reduction of the performance data
- Construction of a workload model
- Validation that the characterization captures all the important performance information

## Slide 6 — Workload Model
- Workload models are exploited as input of analytic and simulation system models and for the definition of benchmarking experiments
- When building workload models, particular attention has to be paid to their accuracy and representativeness (model validation and calibration), that is, their ability to capture and reproduce the most relevant characteristics of the workloads and how users behave

## Slide 7 — Workload Characterization
- Workload characterization relies on experimental approaches based on the analysis of measurements collected on the technological infrastructures while they are operating (i.e., under their real workloads, e.g. https://dl.acm.org/doi/10.1145/3711896.3737413, https://github.com/HPMLL/BurstGPT)
- The workload characteristics are represented by a set of information (e.g. arrival, request parameters, etc.) collected for each request
- The choice of the characteristics and parameters that will describe the workload depends on the purpose of the study
*[images: s007_k1.png (361x140)]*

## Slide 8 — Service Demands
- Each request (arrival) is handled by one or more system resources (stations)
- It has certain demands: access to a database, call a function, CPU time, memory usage etc.
- Depending on the kind of system and on the purpose of the study different service demands can be considered
- It must be understood which system components are interested by a request and how
- e.g. a web service call may require an access to a database, a remote connection to another server etc.
*[images: s008_k1.png (1600x929)]*

## Slide 9 — Workload Components
- The requests arriving to a system could be heterogeneous
- Identify the workload components, namely the different (and relevant) units of work that arrive at the system from external sources (e.g. read requests, transactions, etc.)
- Workload component requests share the same system demands
- Each workload components must be characterized
- Each workload component is characterized by a set of parameters
- The kind of parameters strongly depends on the kind of service

## Slide 10 — Specific Workload Parameter Examples [2]
- Web Workloads:
- page properties,
- traffic properties,
- access patterns,
- user behaviour.
- Shopping Service Workloads:
- business level,
- session level,
- function level,
- protocol level.
- Online Social Network Workloads:
- user behaviour,
- network structure and evolution,
- content propagation.
- Video Service Workloads:
- media properties,
- traffic properties,
- user behaviour,
- social sharing properties.
- Mobile Device Workloads
- traffic volume,
- access time,
- unique subscribers,
- Locations.
- There exists dedicated literatures about the characterization of these and other specific parameters characterizing the workloads

## Slide 11 — Workload Characterization Recap Picture
- System
- Workload Components
- Workload
- Arrivals Pattern
- Arrival Parameters
- Performance Measurements
*[images: s011_k1.png (1024x1024)]*

## Slide 12 — Collect Measures
- Workload characterization relies on experimental approaches based on the analysis of measurements collected on the technological infrastructures while they are operating (i.e., under their real workloads).
- Active and passive monitoring techniques are often applied for obtaining workload measurements
- Active techniques usually generate artificial (controlled) workloads on
- a real infrastructure with the only objective of monitoring
- Passive techniques collect measurements on an infrastructure while it is operating, that is, under its actual workload
- NOTE: take into account that monitors may introduce overhead!

## Slide 13 — Collect Measures: too many data?
- In general, the amount of data being collected can become quite large and sometimes even intractable
- → Identify the time window
- Appropriate sampling techniques may need to be applied. Since there might be the danger of ignoring events referring to rare significant workload components, it is very important to ensure the representativeness of the data sample being considered

## Slide 14 — Analysis
- Statistical Analysis Techniques: application of statistical and visualization techniques
- Descriptive statistics and measures of dispersions (e.g. mean, range, variance, coefficient of variation, skewness, median, percentiles) are useful to summarize the properties of each attribute

## Slide 15 — Analysis
- Real workload can be viewed as a collection of heterogeneous components
- →Partition the workload, i.e. divide it into a series of classes such that their population are formed by quite homogeneous components
- For analysis purposes, it is useful to classify these components into a small number of classes or clusters such that the components within a cluster are very similar to each other

## Slide 16 — Analysis
- Diagrams, such as histogram, scatter plot or box plots, may provide initial hints to interpret collected data
- Scatter plots highlight the
- correlation between attributed,
- whereas box plots summarize
- their distribution
*[images: s016_k1.png (1115x527), s016_k2.png (711x444)]*

## Slide 17 — Analysis
- The term outlier denotes the workload components characterized by an atypical behaviour of one or more attributes.
- It is critical to take the right approach toward outliers because of their potential effects on the workload models.
- Outliers could indicate phenomena or properties previously unknown, thus worth exploring.
- On the contrary, they could correspond to anomalous operating conditions of the infrastructures or even errors in the measurements, thus worth discarding.

## Slide 18 — Analysis: Identify Components, Clustering
- Clustering is an unsupervised process that subdivides a set of observations (i.e., workload components) into homogeneous groups (i.e., clusters).
- The components of each group are very similar, whereas the components across groups are quite distinct.
- The centroids (i.e., the geometric center of the clusters) are often used as representatives of the groups.
- Distance-based clustering techniques differ for the algorithms applied (e.g., hierarchical, iterative) and their similarity measures (e.g., Euclidean distance, Manhattan distance).

## Slide 19 — Some Clustering Algorithms
- Centroid-based Clustering
- (e.g. K-means)
- Hierarchical Clustering
*[images: s019_k1.png (837x759), s019_k2.png (460x241)]*

## Slide 20 — Clustering
- Example https://bit.ly/32XSJrf
- An overview about clustering is available at
- https://developers.google.com/machine-learning/clustering/overview

## Slide 21 — Characterizing the Arrival Pattern of a Single Component
- System/Component
- Arrivals
- Completions
- t
- t
- t
*[images: s021_k1.png (739x628), s021_k2.png (767x598), s021_k3.png (766x598), s021_k4.png (1018x88)]*

## Slide 22 — Characterizing the Arrival Pattern of a Single Component
- System/Component
- Arrivals
- Completions
- t
- rate (i.e. how fast they arrive)
- regularity (i.e. the time that passes between two occurrences)
- correlation (informally, inter-arrival are independent or there is a correlation?
- t
- t
- t
*[images: s022_k1.png (739x628), s022_k2.png (767x598), s022_k3.png (766x598), s022_k4.png (634x495)]*

## Slide 23 — Characterizing the Arrival Pattern of a Single Component
- System/Component
- Arrivals
- Completions
- t
- Inter-arrival time: time that passes between an arrival and the following one
*[images: s023_k1.png (739x628)]*

## Slide 24 — Characterizing the Arrival Pattern of a Single Component
- System/Component
- Arrivals
- Completions
- t
- Most of the times, the arrivals to a system are not deterministic, namely they do not occur exactly with the same pattern (same arrivals with the same inter-arrival times). They are random.
- e.g., let us assume we deployed an e-commerce; we cannot know at what times requests will arrive to the service (search an item, add to cart, etc.) but, looking at the log of previous request (or asking to some expert) we may predict the possible target of such request (what is the mean inter-arrival time of all the request, if there are bursts at specific hours, etc.)
- We model the arrivals of our system through a random variable
*[images: s024_k1.png (739x628)]*

## Slide 25 — Random Variable in a Nutshell
- Informally: a variable is called a random variable if it takes one of a specified set of values with a specified probability
- It can either be continuous or discrete
- The description of how likely a random variable takes one of its possible values can be given by a probability distribution
- The probability distribution is a mathematical function that gives the probabilities of different outcomes for an experiment

## Slide 26 — Random Variable in a Nutshell
- Continuous Random Variable, Probability Distribution
- _> Probability Density Function (PDF)
- PDF is used to specify the probability of the random variable falling within a particular range of values (a continuous random variable takes on an uncountably infinite number of possible values, the probability that the variable takes on any particular value is 0)
- https://online.stat.psu.edu/stat414/lesson/14/14.1
- https://towardsdatascience.com/understanding-random-variables-and-probability-distributions-1ed1daf2e66
*[images: s026_k1.png (536x325)]*

## Slide 27 — From Data to a Random Variable (simplified)
- Take the measures (e.g., inter-arrival times between arrivals) and order them in increasing order.
- Partition data in k adjacent intervals (bins) of the same size, then count the number of occurrences in every bin and plot _> make a histogram
- Get a graphical estimate of the PDF
- PDF exponential distribution
- https://colab.research.google.com/drive/1l6D9uGrpX8MeyEOBgV1t5Su2_Zgc5D83
*[images: s027_k1.png (581x438), s027_k2.png (574x429), s027_k3.png (577x425), s027_k4.png (495x442)]*

## Slide 28 — Exponential Distribution
- Plots taken from Wikipedia
*[images: s028_k1.png (1520x442), s028_k2.png (1714x428), s028_k3.png (325x260), s028_k4.png (325x260)]*
*Notes:* Non spiegare

## Slide 29 — Some Common Distributions (PDF)
- Uniform
- Used as a “first” model for a quantity that is felt to be randomly
- varying between a and b but about which little else is known
- Exponential
- Interarrival times of “customers” to a system that occur at a
- constant rate, time to failure of a piece of equipment
- Gamma
- Time to complete some task, e.g., customer service or machine repair
*[images: s029_k1.png (815x492), s029_k2.png (495x442), s029_k3.png (1094x894)]*

## Slide 30 — Some Common Distributions (PDF)
- Normal
- Errors of various types
- Weibul
- Time to complete some task, time to failure of a piece of equipment; used as a applications rough model in the absence of data
- Lognormal
- Time to perform some task
*[images: s030_k1.png (978x772), s030_k2.png (1202x903), s030_k3.png (1310x677)]*

## Slide 31 — Distribution Fitting
- Fitting distributions to data consists in choosing a probability distribution modeling the random variable, as well as finding parameter estimates for that distribution
- https://medium.com/the-researchers-guide/finding-the-best-distribution-that-fits-your-data-using-pythons-fitter-library-319a5a0972e9
- http://www.cs.unitn.it/~taufer/Readings/2014-JSS-fitdistrplus-An%20R%20Package%20for%20Fitting%20Distributions.pdf

## Slide 32 — Workload model validation and calibration
*[images: s032_k1.png (1069x697)]*

## Slide 33 — Workload forecasting
- Forecasting is the art and science of predicting future events
- Predicting how system workloads will vary in the future
- It is a set of scenarios and assumptions
- Evaluating the organization’s workload trends;
- analyzing historical usage data;
- analyzing business or strategic plans;
- mapping plans into business processes

## Slide 34 — Benchmark
- A benchmark is the act of running a computer program, a set of programs, or other operations, in order to assess the relative performance of an object, normally by running a number of standard tests and trials against it
- Benchmarks are designed to mimic a particular type of workload on a component or system

## Slide 35 — References
- - Chapter 3, 10 - D. A. Menascé, V. A. F. Almeida: Capacity Planning for Web Services: metrics, models and methods. Prentice Hall, PTR
- (Available in the library inside Dipartimento di Ingegneria informatica, automatica e gestionale Antonio Ruberti)
- - Chapter 6 - A. M. Law - Simulation modeling and analysis https://industri.fatek.unpatti.ac.id/wp-content/uploads/2019/03/108-Simulation-Modeling-and-Analysis-Averill-M.-Law-Edisi-5-2014.pdf
- - Calzarossa, Massari, Tessera. "Workload characterization: A survey revisited." ACM Computing Surveys (CSUR) 48.3 (2016): 1-43 https://doi.org/10.1145/2856127
- - R. Jain, "The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling,“
- https://www.cin.ufpe.br/~rmfl/ADS_MaterialDidatico/PDFs/performanceAnalysis/Art%20of%20Computer%20Systems%20Performance%20Analysis%20Techniques.pdf
