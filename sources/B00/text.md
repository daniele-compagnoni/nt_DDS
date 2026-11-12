## Slide 1 — Introduction to DDS: Blockchain and Dependability
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2 — Network Architectures
- source: https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf
- thanks to https://www.youtube.com/watch?v=CEatlMM0QrQ
- Paul Baran
- CENTRALIZED
- DECENTRALIZED
- DISTRIBUTED
*[images: s002_k1.png (775x159), s002_k2.png (749x256), s002_k3.png (801x247), s002_k4.png (189x190), s002_k5.png (300x150)]*

## Slide 3 — Dependability in “Distributed” Systems
- Dependability is an umbrella term that encompasses several key properties:
- Availability: The system is operational and accessible when required.
- Reliability: The system performs correctly over time without failure.
- Safety: The system avoids catastrophic consequences (e.g. data corruption).
- Integrity: The system resists unauthorized alterations.
- Maintainability: The system can be repaired or updated efficiently.

## Slide 4 — Dependability Evaluation
- DEPENDABILITY
- PERFORMANCE
- &
- WORKLOAD
- From Data to Random Variable (Distribution)
- logs
*[images: s004_k1.png (241x342), s004_k2.png (571x382), s004_k3.png (187x91), s004_k4.png (400x146)]*

## Slide 5 — Examples of dominant distributed systems
- Cloud Computing: Platforms like Amazon Web Services (AWS), Microsoft Azure, and Google Cloud Platform distribute resources across multiple data centers to provide scalable computing power and storage.
- Online Marketplaces: E-commerce sites like Amazon and eBay use distributed systems to manage massive product catalogs, process orders, and handle inventory across many locations.
- Distributed Databases: Systems like Apache Cassandra and MongoDB are designed to store and manage large datasets across multiple servers, offering high availability and fault tolerance.
- Web Applications: Modern web applications often use a distributed, layered architecture, with different components like the user interface, business logic, and database running on separate servers.

## Slide 6
*[images: s006_k1.png (630x304)]*

## Slide 7 — Fact
- The vast majority of online services relies on the Client/Server Paradigm … even if distributed!
*[images: s007_k1.png (1080x1080)]*
*Notes:* IMPLICATIONS: very efficient, but trust (no formal proofs of correct execution), single point of failure, censorship

## Slide 8 — The server is a black box
- Client
- Request
- Response
- A1
- A2
- A3
- An
- Server
- We trust all actions are performed as expected!

## Slide 9 — Consequence
- Do we have any formal proof that our money deposited in a bank are not used for different proposes to the ones stated in the contract?
- Do we have any formal proof that our data are deleted from a server when requested?
- Do we have any formal proof our data are not delivered to third parties?
- Do we have any formal proof …

## Slide 10
- https://www.statista.com/chart/18819/worldwide-market-share-of-leading-cloud-infrastructure-service-providers/
*[images: s010_k1.png (1200x1200)]*

## Slide 11 — Status quo in centralized services
- We trust the server
- We can trust a certification authority that certifies the process has been carried out as expected
- Usually there is not a formal proof (e.g. mathematical w.h.p.). We simply trust the certification authority respect a contract in view of its reputation
- Incentives to behave correctly are due to the possible loss of reputation

## Slide 12 — Can we overcome the need of trust in third parties intrinsic in centralized services?
*[images: s012_k1.gif (400x300)]*

## Slide 13 — Note
- C/S is perfectly fine in many cases, probably the vast majority of the cases, and it is by far more efficient than blockchain based solutions
- However
- We have to be aware of what are the consequences of extensively employing C/S
- In some cases Blockchain is a viable alternative and it is worth understanding when it is superior to C/S
  - No Trust
  - Transparency
  - Censorship Resistant
