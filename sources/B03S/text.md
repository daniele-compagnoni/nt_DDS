## Slide 1 — Safety and Liveness of Bitcoin … and their relationship with dependability
- Safety and Liveness of Bitcoin
- … and their relationship with dependability
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2 — Dependability in Distributed Systems
- Dependability is an umbrella term that encompasses several key properties:
- Availability: The system is operational and accessible when required.
- Reliability: The system performs correctly over time without failure.
- Safety: The system avoids catastrophic consequences (e.g. data corruption).
- Integrity: The system resists unauthorized alterations.
- Maintainability: The system can be repaired or updated efficiently.

## Slide 3 — Dependability Evaluation
- DEPENDABILITY
- PERFORMANCE
- &
- WORKLOAD
- From Data to Random Variable (Distribution)
- logs
*[images: s003_k1.png (241x342), s003_k2.png (571x382), s003_k3.png (187x91), s003_k4.png (400x146)]*

## Slide 4 — Liveness and Security in Blockchain
- These terms are derived from formal distributed systems theory:
- Liveness: Something good eventually happens. In blockchains, this usually means that honest transactions are eventually included in the ledger; i.e. committed by all honest nodes.
- Safety (in the consensus sense): Nothing bad happens. In blockchain, this means that no two honest nodes see different committed transaction histories (consistency/finality); i.e. honest nodes do not commit different blocks at the same height

## Slide 5
- Distributed Systems Dependability
- Blockchain Properties
- Informal Explanation
- Availability
- Liveness
- If the blockchain has liveness, it means new transactions can be processed and included, making the system usable and "alive".
- Integrity & Safety
- Security
- Security in blockchains ensures that no invalid transactions are confirmed, and no conflicting views of history are accepted. This maps directly to ensuring the system behaves safely and data is trustworthy.
- Reliability
- Security + Liveness
- A blockchain is reliable if it always ensures both liveness and security under the defined adversarial model.
- Maintainability
- !!!
- This is less commonly discussed in blockchain literature but is important in practice (e.g. for upgrades and protocol changes).

## Slide 6 — Finality: the guarantee that a transaction cannot be reversed.
- Probabilistic Finality (The "Liveness" Approach)
- This is used by Bitcoin, Dogecoin, and older versions of Ethereum.
- How it works: The blockchain never explicitly says "This block is 100% final." Instead, as more blocks are added on top of your transaction, it becomes exponentially harder and more expensive to reverse it.
- The User Experience: You send a transaction, and you have to wait.
  - 0 Confirmations: The transaction is in the waiting room (mempool). It's not safe yet.
  - 1 Confirmation: It's in a block. Mostly safe, but a small chance of a "reorg" (the chain changing its mind).
  - 6 Confirmations: It is buried under 6 blocks of work. It is now statistically "final" (99.99% safe).
- Trade-off: You get Liveness (the chain never stops), but you sacrifice speed of certainty. You have to wait for time to pass to feel safe.
- Absolute (Deterministic) Finality (The "Safety" Approach)
- This is used by BFT-like, Cosmos, Solana (mostly), and centralized payment systems.
- How it works: A block is not added to the chain until a supermajority (usually 66%) of validators have signed it. Once that block is added, it is instantly final. It cannot be reversed unless 1/3 of the network conspires to commit fraud (which usually destroys their staked money).
- The User Experience: The moment the transaction says "Success," it is done. You don't need to wait for "more confirmations."
- Trade-off: You get Safety (instant certainty), but you risk Liveness. If the validators can't agree, the chain halts.

## Slide 7
- https://decentralizedthoughts.github.io/2019-11-29-Analysis-Nakamoto/
- https://decentralizedthoughts.github.io/2023-10-30-Analysis-Nakamoto/
- “While the proof intuition, as outlined in that post, is still reasonably simple, the actual proof has become quite delicate and crafty over the years.”
*[images: s007_k1.png (772x559), s007_k2.png (802x641)]*

## Slide 8 — Proof IntuitionAssumptions - Nakamoto consensus
- Longest chain wins. A node adopts the longest proof-of-work (PoW) chain to its knowledge (breaking ties arbitrarily) and attempts to mine a new block that extends this longest chain;
- Disseminate blocks. Upon adopting a new longest chain, either through mining or by receiving from others, a node broadcasts the newly acquired block(s);
- k-confirmation commit. A node commits a block if it is buried at least k blocks deep in the longest chain adopted by that node.
- PoW modelled as a Poisson
*[images: s008_k1.png (586x113)]*

## Slide 9 — Mining as a Poisson Process
- Poisson: arrivals of a stream of memoryless events ( i.e. mining a Block).
- During a time window of duration t, the probability of having k events (k blocks are mined) is
- The average number of events (i.e. block mined) is
- The inter-arrival time X between two consecutive events is an exponential distribution with parameter
- in bitcoin → 1 block every 10 min (600 sec)
- in ethereum → 1 block every  13 sec
*[images: s009_k1.png (325x251), s009_k2.png (73x106), s009_k3.png (1165x170), s009_k4.png (468x328)]*

## Slide 10 — Tailgaters ⏹
- Taligater T and non-tailgater N both had time to receive the propagation of L
- (> ∆) and are consequently linked to L
- T is mined in a time < ∆ from N and consequently cannot hear the propagation of N
- T and N represent two distinct legit stories
- Lemma 5(i). Non-tailgaters (⏹,⏹) do not have the same height.
- Assume all honest nodes; they follow the protocol
- N
- T
- L
*[images: s010_k1.png (1350x360)]*

## Slide 11 — What fraction of honest blocks are tailgaters vs. non-tailgaters?
- Poisson: The gap time T between two blocks exponential
- Non-tailgater (⏹,⏹) with probability g
- Tailgater (⏹) with probability 1-g
- In expectations the # of non-tailgaters grows as
- Non-tailgaters all have different heights (Lemma 5(i)) → the longest chain grows at least at the rate of non-tailgaters → Liveness
*[images: s011_k1.png (1350x360), s011_k2.png (323x40), s011_k3.png (38x22)]*

## Slide 12 — Looners ⏹
- Lemma 5(ii). A loner (⏹) is the only honest block at its height.
- Two honest nodes at the same height
- The only honest block at its height
- In expectations the # of looners grows as
*[images: s012_k1.png (1350x360), s012_k2.png (53x37)]*

## Slide 13 — The adversary does not mines more blocks than honest nodes mine loners
- Safety:
- honest majority assumption taking into account network delay
*[images: s013_k1.png (81x134), s013_k2.png (221x157), s013_k3.png (508x157), s013_k4.png (512x512)]*

## Slide 14
*[images: s014_k1.png (782x310), s014_k2.png (592x472), s014_k3.png (654x142), s014_k4.png (875x157), s014_k5.png (1308x154)]*

## Slide 15
- https://arxiv.org/pdf/2203.06357
*[images: s015_k1.png (761x389)]*

## Slide 16 — Nakamoto Analysis
- Section 11. Calculations of the whitepaper https://bitcoin.org/bitcoin.pdf
- An Explanation of Nakamoto’s Analysis of Double-spend Attacks https://arxiv.org/abs/1701.03977
*[images: s016_k1.png (362x272)]*
