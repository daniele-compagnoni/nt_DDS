## Slide 1 — Consensus
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2 — What is blockchain?
- A distributed ledger that can record transactions in an immutable,  verifiable and permanent way
- What transactions are recorded and in which order (CONSENSUS)?
- permissioned
- permissionless
- Who can read the transaction written in chain or make new proposals?
- private
- public
- DIFFICULT: from trust to consensus
- EASY*
- atomic events supported by the protocol
- * Research area with effective and efficient solutions for the DLT field

## Slide 3 — DELAY
- INFORMATION
- ASYMMETRY
- CONSENSUS
*[images: s003_k1.png (300x168), s003_k2.png (317x159), s003_k3.png (317x159)]*

## Slide 4 — Technologies of a Blockchain
- Asymmetric Encryption
- Hash Functions
- Merkle Trees
- Key-value Databases
- P2P communication protocols
- Consensus
*[images: s004_k1.png (980x980), s004_k2.png (200x200), s004_k3.png (200x200), s004_k4.png (512x512), s004_k5.png (980x980), s004_k6.png (512x512)]*

## Slide 5 — Before: Keep It Simple
- ASSUMPTION:
- There is a deus-ex-machina that solves all the complexity due to decentralization and let everybody knows immediately what pending facts are included into the next block, namely we have a free solution to consensus
*[images: s005_k1.png (675x280)]*

## Slide 6 — References
- [1]http://www.distributedsystemscourse.com/
- [2]https://medium.com/s/story/lets-take-a-crack-at-understanding-distributed-consensus-dad23d0dc95
- [3]https://www.youtube.com/watch?v=naNyQIIUTaE
- [4] https://cnitarot.github.io/courses/ds_Fall_2020/consensus.pdf
- [5] http://elaineshi.com/docs/blockchain-book.pdf
- [6] https://decentralizedthoughts.github.io/start-here/
- [7] http://www.cs.yale.edu/homes/aspnes/classes/465/notes.pdf

## Slide 7 — Distributed
- Source: https://www.weetech.de/en/news-info/tester-abc/distributed-system-1/
- inspired by [1]
- Both distributed, but quite different … Why?
*[images: s007_k1.png (556x400), s007_k2.png (1000x667)]*

## Slide 8 — Some relevant questions
- Are nodes known in advance?
- Are nodes always active?
- Can I guarantee messages arrive?
- After how much time?
- Can I guarantee message integrity?
- Can I guarantee the origin of a message?
- Can I order messages?
- Can I expect malicious behaviors?
- …
*[images: s008_k1.png (556x400), s008_k2.png (1000x667)]*

## Slide 9 — A simple model: graph
- nodes process messages exchanged over links
*[images: s009_k1.png (556x400), s009_k2.png (1000x667)]*

## Slide 10 — Concurrency and lack of a global clock
- time and order of events are fundamental obstacles in a system of distributed computers that are spatially separated.
- Lamport, L (1978). Time, Clocks and Ordering of Events in a Distributed System
- inspired by [1]
*[images: s010_k1.png (875x750)]*

## Slide 11 — Failures
- links are reliable, otherwise there is no way to achieve consensus (e.g. TCP fairly reliable!)
- Nodes are not:
  - Crash-fail: The node stops working without warning (e.g., the computer crashes).
  - Byzantine: The node behaves arbitrarily.
    - irrelevant in controlled environments (e.g., Google or Amazon data centers) where there is presumably no malicious behavior.
    - Occur in what’s known as an “adversarial context.” Basically, when a decentralized set of independent actors serve as nodes in the network, these actors may choose to act in a “Byzantine” manner: maliciously choose to alter, block, or not send messages at all
- inspired by [1]

## Slide 12 — It’s time to remove the simplistic assumption! Let’s talk about consensus
- It’s time to remove the simplistic assumption!
- Let’s talk about consensus
*[images: s012_k1.png (700x370), s012_k2.png (1760x840), s012_k3.png (801x247)]*

## Slide 13 — Message passing
- 1) Synchronous
- Messages will be delivered within some fixed, known amount of time
- the protocol knows a fixed upper bound on how long a message will take to reach its destination
- Protocols can be organized in rounds
- In real-world, distributed system can crash or go offline and messages can be dropped, duplicated, delayed, or received out of order.
- 2) Asynchronous
- There is no upper bound on the amount of time nodes may take to receive, process and respond to an incoming message
- inspired by [1]

## Slide 14 — In its essence
- You don’t know if some components of a decentralized system are behaving correctly or not, but you want to achieve consensus (i.e. share a common view of what you have to do) among correctly behaving components such that:
- Agreement: All non-faulty nodes decide on the same output value.
- Termination: All non-faulty nodes eventually decide on some output value.
- Validity: The value that has been decided must have been proposed by some node
- inspired by [1]
*[images: s014_k1.png (972x972)]*

## Slide 15 — A step back: no failures, synchronous communications
- Assumptions:
- No failures
- Synchronous communications
- Protocol: send your local view to all nodes
- Consensus: apply any deterministic function of the observed values to decide a value(e.g. the minimum value)
- In a single round, all nodes receive the values proposed by the other nodes → they all have the same picture

## Slide 16 — Crash failures, synchronous communications
- Assumptions:
- Any process can crash and once crashed does not recover
- At most f processes can crash
- Synchronous communications
- Protocol: send your local view to all nodes
- Consensus: After f+1 rounds, all non-faulty nodes have the same picture and can achieve consensus

## Slide 17 — Intuition
- If a process p crashes in a round, then any subset of the messages sent by p in this round can be lost
- Key: all processes must be sure that all processes that did not crashed have the same information (i.e. same picture)
- Worst case: A process fail in each round, after sending its value to another process
  - f+1 rounds are sufficient if at most f failures occur.
- rounds
- p1
- p2
- p3
- p4
- 1
- 1
- 1
- 0
- p1
- p2
- p3
- p4
- 1,0,1,1
- 1, ,1,1
- 1, ,1,1
- 0
- p1
- p2
- p3
- p4
- 1,0,1,1
- 1,0,1,1
- 1,0,1,1
- 0
- p2 crashes after it sent
- its value to p1, but before
- sending it to p2 and p3

## Slide 18 — A general consensus algorithm
- Step 1: Elect
- Nodes elect a leader among themselves to propose the next valid output value.
- Step 2: Vote
- The non-faulty nodes listen to the leader proposal and validate it, and propose it as the next valid value.
- Step 3: Decide
- The non-faulty nodes must come to a consensus on a single correct output value.
- If the proposal is validated by a threshold number of non-faulty nodes, it is the value on which the consensus is achieved.
- Otherwise, the steps start over.
- inspired by [1]

## Slide 19 — Consensus in Asynchronous systems: Fischer, Lynch, and Paterson (aka FLP) impossibility
- Even a single faulty process makes it impossible to reach consensus among deterministic asynchronous processes.
- inspired by [1]
- Non termination
- https://www.the-paper-trail.org/post/2008-08-13-a-brief-tour-of-flp-impossibility/
*[images: s019_k1.png (519x827)]*

## Slide 20 — FLP Main Result
- sender
- sender
- receiver
- UNBOUNDED
- MESSAGE
- DELAY
- NODE
- FAILURE
- CASE 1
- CASE 2
- The receiver cannot
- discriminate between
- CASE 1 and CASE 2
*[images: s020_k1.png (643x129), s020_k2.png (643x101)]*

## Slide 21 — Circumvent FLP
- Timeouts ← failure detector!
- Non-determinism ←
- Partial Synchronous
  - There is a bound, but it is unknown
  - Bound is known and holds after T
- Strong Primitives
  - shared-memory
- https://arxiv.org/pdf/cs/0209014.pdf
- ← “.. Initial configuration …”
- Ben-Or’s protocol: Designed for a message-passing system, it tolerates t < n/2 crash failures, and requires
- exponential expected time to converge in the worst case
- https://dl.acm.org/doi/10.1145/800221.806707
*[images: s021_k1.png (653x637), s021_k2.png (643x101)]*

## Slide 22 — Circumvent FLP: Timeouts
- If no progress is being made on deciding the next value, wait a timeout, then start the steps all over again.
- Paxos and Raft protocol approach
- Simple majority
- Processes can not act maliciously and lie (i.e Byzantine)  → ok in permissioned blockchain
- inspired by [1]

## Slide 23 — So far …
- Considered only crash failures
  - Processes can not act maliciously and lie (i.e Byzantine)
- In synchronous systems we have a f+1 rounds consensus algorithm that can tolerate f failures, f < n
- In asynchronous systems
  - we can not solve consensus
  - … unless we change some assumptions

## Slide 24 — Byzantine Consensus: modelling arbitrary failures and attacks
- https://uploads-ssl.webflow.com/5e66e90e634a5b6ad3051b0a/5f99f4d251843a4acb0b6729_byzantine-generals-problem.jpg
*[images: s024_k1.png (802x361)]*

## Slide 25
- hp:point-to-point
- synchronous
- inspired by [2]
*[images: s025_k1.png (726x376), s025_k2.png (626x20), s025_k3.png (725x131), s025_k4.png (735x698), s025_k5.png (571x600), s025_k9.png (86x86)]*

## Slide 26
- How many traitors are tolerable?
- LEMMA: there is no solution with fewer than 3m+1 generals to cope with m traitors.
- https://youtu.be/_e4wNoTV3Gw
- inspired by [2]

## Slide 27
- SIMULATION
- Proof Intuition
- m
- m
- m
- Assume a solution  exists → There is a correct Byzantine agreement protocol  that works for 3m generals (i.e. <3m+1) with m traitors
- Group Generals
- Simulate each group as a single general
- This will bring to a contradiction of the base case 3 generals 1 traitor
*[images: s027_k1.png (571x600), s027_k11.png (86x86)]*

## Slide 28
- “the problem is solvable if and only if more than two thirds of the generals are loyal”
- inspired by [2]
- A solution exists if there are at least 3m+1 generals to cope with m traitors

## Slide 29
- Solution (by induction)
- Oral Messages OM(m): solution to  BGP if ≤m traitors
- No traitors OM(0)
- attack
- attack
- OM(0)
- C sends the command
- L execute
- m traitors
- inspired by [2]
*[images: s029_k1.png (571x600), s029_k5.png (83x36), s029_k6.png (492x79)]*

## Slide 30
- Solution (by induction)
- attack
- attack
- OM(m), m>0
- C sends the command
- L
  - Record the command
  - Use OM(m-1) to inform the others
  - vote by majority
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- attack
- inspired by [2]
- all loyal obey the same order, which is the one given by the loyal commander
*[images: s030_k1.png (571x600)]*

## Slide 31
- Solution (by induction)
- retreat
- attack
- attack
- attack
- attack
- retreat
- attack
- attack
- retreat
- attack
- attack
- retreat
- attack
- attack
- attack
- OM(m), m>0
- C sends the command
- L
  - Record the command
  - Use OM(m-1) to inform the others
  - vote by majority
- inspired by [2]
- all loyal obey the same order
*[images: s031_k1.png (571x600), s031_k4.png (86x86)]*

## Slide 32
- attack
- attack
- attack
- attack
- attack
- ???
- attack
- attack
- ???
- ???
- ???
- ???
- attack
- attack
- ???
- OM(m), m>0
- C sends the command
- L
  - Record the command
  - Use OM(m-1) to inform the others
  - vote by majority
- Soluzione (by induction)
- inspired by [2]
- all loyal obey the same order, which is the one given by the loyal commander
*[images: s032_k1.png (571x600), s032_k4.png (86x86)]*

## Slide 33 — UNPRACTICAL
- Slow: # of messages → Keep n,m small
- m (traitors)
- # messages
- 0
- n (one for each lieutenants)
- 1
- n^2
- 2
- n^3
- 3
- n^4
- ...
- ...
- O(n^m)<-- (n-1)(n-2)..(n-m)
- Player fix and known in advance → acceptable in permissioned blockchain
- Synchronous
- inspired by [2]
- https://homepage.cs.uiowa.edu/~ghosh/11-11-04.pdf
*[images: s033_k1.png (650x408)]*

## Slide 34 — Oral messages + signature
- Point-to-point message, such that :
- A1. Every message that is sent is delivered correctly.
- A2. The receiver of a message knows who sent it.
- A3. The absence of a message can be detected
- A4. (a) A loyal general's signature cannot be forged, and any alteration of the contents of his signed messages can be detected. (b) Anyone can verify the authenticity of a general's signature.
- Note that we make no assumptions about a traitorous general's signature. In particular, we allow his signature to be forged by another traitor, there by permitting collusion among the traitors

## Slide 35 — Oral messages + signature
- A three-general solution does exist.
- Signature list:
- m:1 → m signed by 1
- m:1:2 → m:1 signed by 2
- 1
- 2
- 3
- m:1
- m:1:2
- m:1:2:3
- 1
- 2
- 3
- attack:1
- retreat:1
- attack:1:3
- retreat:1:2
- 1
- 2
- 3
- attack:1
- attack:1
- attack:1:2
- retreat:1:3
- DISCARD!
- The loyal lieutenants achieve consensus applying some choice function on the set of values

## Slide 36 — PBFT Practical (i.e. asynchronous) BFT … still scalability issues!
- https://coredevs.medium.com/an-introduction-to-pbft-consensus-algorithm-11cbd90aaec#:~:text=Overview,(such%20as%20falsifying%20information).
- inspired by [1]
- all messages are cryptographically signed by the sender and these signatures cannot be subverted by the adversary
- the sender keeps transmitting the message until it is received by the destination
- O(N^2)
*[images: s036_k1.png (1240x570)]*

## Slide 37 — A long story
- https://www.usenix.org/conference/nsdi24/presentation/amiri
- https://salemal.medium.com/a-paper-review-the-bedrock-of-bft-a-unified-platform-for-bft-protocol-design-and-implementation-4a9fc7854866
*[images: s037_k1.png (850x511)]*

## Slide 38
- Intuition …. if we can limit consensus to a set of nodes with a bound of the number of malicious nodes

## Slide 39 — So far …
- Protocol complexity is mostly due to:
- knowledge of every node in the network … they cannot join and leave at any time
- ont-to-one communication* … every node communicating with every other node (i.e., quadratic communication overhead).
- It doesn’t scale well and doesn’t work in open, permissionless systems where anyone can join and leave the network at any time.
- Furthermore
- Finality is the guarantee that a transaction cannot be reversed
- deterministic finality
- one-machine one vote → does not deal with virtualization → unlimited machines for an attacker
- inspired by [1,2]
- * not in PBFT evolution

## Slide 40 — What is consensus in blockchain?
- An agreement among the peers on the order of events  (i.e. consensus)
- The goal of consensus is to have the same exact copy of the blockchain in each node
- How to add a block:
- A node leader (i.e. commander) proposes a block as a candidate to be the next block  in the blockchain
- The other peers ( i.e. lieutenant) reach consensus on the proposed block
- https://medium.com/cryptronics/proof-of-work-is-not-a-consensus-protocol-understanding-the-basics-of-blockchain-consensus-30aac7e845c8
*[images: s040_k1.png (1122x408)]*

## Slide 41 — Why not a random election
- Impersonate more nodes is easy and cheap → sybil attack
- Increase probability of winning → unfair
*[images: s041_k1.png (937x472), s041_k2.png (1200x769)]*

## Slide 42 — Simplest consensus algorithm
- node1
- node2
- node3
- inspired by [1]

## Slide 43 — Simplest
- node1
- node2
- node3
- NOVELTY: Gossiping
- inspired by [1]

## Slide 44 — Simplest
- node1
- node2
- node3
- inspired by [1]

## Slide 45 — Simplest
- node1
- node2
- node3
- inspired by [1]

## Slide 46 — Works if a single node make the proposal
- node1
- node2
- node3
- inspired by [1]

## Slide 47 — If “simultaneous” proposals → fork!
- node1
- node2
- node3
- inspired by [1]

## Slide 48 — If “simultaneous” proposals → fork!
- node1
- node2
- node3
- inspired by [1]

## Slide 49 — fork resolution
- node1
- node2
- node3
- Fork resolution
- pick the longest branch

## Slide 50 — fork resolution
- node1
- node2
- node3
- inspired by [1]

## Slide 51 — fork resolution
- node1
- node2
- node3
- Only the longest branch keep growing, the shortest is abandoned
- inspired by [1]

## Slide 52
- Instead of every node agreeing on a value, all the nodes agree on the probability of the value being correct.
- We’re growing the longest chain, and each new block lowers the probability of a malicious nodes trying to build another valid chain.
- The consensus can in principle “change” over time
- inspired by [1]
- WIRED!

## Slide 53 — However
- To reach consensus on the longest branch we need to be informed before the situation will possibly change
- If the network is slow a node can become aware of the longest branch when it is no longer the longest (at least locally from its point of view) and consequently I will not agree and reach the consensus
- A node can add blocks much faster than learning from other blocks → new forks
- inspired by [1]

## Slide 54 — Solution
- Slow down adding blocks
- Sleep a random amount of time before adding a block → random timer i.e. give time to the network to propagate the information
- inspired by [1]
*[images: s054_k1.gif (800x450)]*

## Slide 55 — fork resolution: longest chain
- node1
- node2
- node3
- inspired by [1]
*[images: s055_k1.gif (800x450), s055_k2.gif (1280x720), s055_k3.gif (475x273)]*

## Slide 56 — fork resolution: longest chain
- node1
- node2
- node3
- inspired by [1]
- 0
- 4
- 24
*[images: s056_k1.png (298x297)]*

## Slide 57 — fork resolution: longest chain
- node1
- node2
- node3
- inspired by [1]

## Slide 58 — How much time ? Choosing a timeout
- timer until
- first timer
- expires
- time until
- consensus on
- block
- Probabilistic: eventually we will reach consensus
- choose timeout empirically
- in Bitcoin every 2 weeks
- inspired by [1]

## Slide 59 — How much time ? Choosing a timeout
- complexity of the puzzle
- time until
- consensus on
- block
- Probabilistic: eventually we will reach consensus
- choose timeout empirically
- in Bitcoin every 2 weeks
- inspired by [1]

## Slide 60 — How much time ? Choosing a timeout
- timer until
- first timer
- expires
- time until
- consensus on
- block
- Probabilistic: eventually we will reach consensus
- choose timeout empirically
- in Bitcoin every 2 weeks
- inspired by [1]

## Slide 61 — How to adjust difficulty
- Bitcoin adjusts mining difficulty so that one new block is found every 10 minutes on average - It ensures that new blocks are created at a consistent rate - regardless of how many miners (or how much computational power) are active.
- SAMPLING:
- The difficulty is adjusted every 2016 blocks  (~2 weeks) :
- If the blocks were mined faster → increase difficulty
- If they were mined slower → decrease difficulty
- factors:
- The total hash rate of the network is a key factor.
- More miners typically lead to higher difficulty.
- Advancements in mining technology can change difficulty levels.
- Market conditions can attract more miners.
- These factors contribute to the dynamic nature of mining difficulty.
- https://en.bitcoin.it/wiki/Difficulty
- https://mempool.space/graphs/mining/hashrate-difficulty
- https://www.blockchain.com/explorer/blocks/btc/925987
*[images: s061_k1.png (1883x650)]*

## Slide 62 — Network Partitions
- node1
- node2
- node3
- inspired by [1]

## Slide 63 — Network Paritions
- node1
- node2
- node3
- Larger partitions grow faster (W.H.P)
- inspired by [1]

## Slide 64 — Network Paritions
- node1
- node2
- node3
- inspired by [1]

## Slide 65 — What if a computer cheats
- Cheats on what? … the content of the transaction
- no way, validator avoid broadcasting!
- inspired by [1]

## Slide 66 — What if a computer cheats
- Cheats on what? … the expiration of the timer!
- We need a cheat resistant timer.
- Solve a math problem that is
- Impossible to solve quickly
- Easy and fast to be verified
- Proof of Work
- inspired by [1]

## Slide 67
- computational power is a scarce resource
- Anti-economic (hard) acquire more computational power → difficult sybil attack
- computational power to solve a math puzzle
*[images: s067_k1.png (512x512), s067_k2.png (700x370)]*

## Slide 68 — Leader election
- Who solves the puzzle becomes leader: it proposes the block and it communicates it to peers
- https://medium.com/loom-network/understanding-blockchain-fundamentals-part-2-proof-of-work-proof-of-stake-b6ae907c7edb
*[images: s068_k1.png (1122x408), s068_k2.png (489x512), s068_k3.png (512x512)]*

## Slide 69 — A nice resource
- https://andersbrownworth.com/blockchain/
*[images: s069_k1.png (1591x818), s069_k2.png (1200x630)]*

## Slide 70 — The puzzle
- No strategies to invert an hash function (i.e. Hard problem) → brute force
- Verify (by peers) is easy if you know proof and challenge
- HASH
- HASH
*[images: s070_k1.png (512x512), s070_k2.png (1209x770), s070_k3.png (1196x766)]*

## Slide 71 — Do we trust in something?
- In cryptography we trust …. there are rational arguments to be convinced
- There is no backdoor for hashing …  nobody can invert hash faster than others
- https://crypto.stackexchange.com/questions/45377/why-cant-we-reverse-hashes

## Slide 72 — Can we reverse hashes?
- https://crypto.stackexchange.com/questions/45377/why-cant-we-reverse-hashes
*[images: s072_k1.png (979x213), s072_k2.png (921x734)]*

## Slide 73 — Ipse dixit
- https://images.prismic.io/algorandcom/5e93c30105076be6c3439f67cc74064ac13765a1_founder-silvio.jpg?auto=compress%2Cformat
*[images: s073_k1.png (791x203), s073_k2.png (500x369)]*

## Slide 74 — Discussion
- Brute force
  - + computational power → + probability to solve math puzzle
  - more than 50% (concentration) → win “W.h.p.”
- Computational power is a scarce resource
  - concentration is difficult (easier in the RND toy example)
  - “fairness” in probability of solving the puzzle

## Slide 75 — Reach an agreement (i.e. consensus) on the candidate block (i.e. the proposal made by the leader who won the puzzle)
- Now that a candidate block has been proposed by who won the math puzzle shall we record it in chain?
- Simple rules:
- The proposed block is valid (check by peers)
- The longest chain win → the chain supported by the majority of the computational power of the whole network of peers

## Slide 76 — BITCOIN transaction validation rules
- The transaction’s syntax and data structure must be correct.
- Neither lists of inputs or outputs are empty.
- The transaction size in bytes is less than MAX_BLOCK_SIZE.
- Each output value, as well as the total, must be within the allowed range of values (less than 21m coins, more than 0).
- None of the inputs have hash=0, N=–1 (coinbase transactions should not be re‐layed).
- nLockTime is less than or equal to INT_MAX.
- The transaction size in bytes is greater than or equal to 100.
- The number of signature operations contained in the transaction is less than the signature operation limit.
- The unlocking script (scriptSig) can only push numbers on the stack, and the locking script (scriptPubkey) must match isStandard forms (this rejects “non‐standard” transactions).
- A matching transaction in the pool, or in a block in the main branch, must exist.
- For each input, if the referenced output exists in any other transaction in the pool, the transaction must be rejected.
- For each input, look in the main branch and the transaction pool to find the referenced output transaction. If the output transaction is missing for any input, this will be an orphan transaction. Add to the orphan transactions pool, if a matching transaction is not already in the pool.
- For each input, if the referenced output transaction is a coinbase output, it must have at least COINBASE_MATURITY (100) confirmations.
- For each input, the referenced output must exist and cannot already be spent.
- Using the referenced output transactions to get input values, check that each input value, as well as the sum, are in the allowed range of values (less than 21m coins, more than 0).
- Reject if the sum of input values is less than sum of output values.
- Reject if transaction fee would be too low to get into an empty block.
- The unlocking scripts for each input must validate against the corresponding output locking scripts.

## Slide 77 — 2. The longest chain win
- longest chain → The chain supported by the majority of the computational power of the whole network of peers
- Temporary Fork are possible and “quite” commons
- https://www.mangoresearch.co/blockchain-forks-explained/
*[images: s077_k1.png (1398x312)]*

## Slide 78 — 51% attack
- https://blog.goodaudience.com/what-is-a-51-attack-or-double-spend-attack-aa108db63474
- 100 BTC
- try to reverse this Bitcoin transfer.
- time
*[images: s078_k1.png (301x167)]*

## Slide 79
*[images: s079_k1.png (1400x290), s079_k2.png (1400x304)]*

## Slide 80
*[images: s080_k1.png (1400x263), s080_k2.png (1400x333)]*

## Slide 81
*[images: s081_k1.png (1400x322)]*

## Slide 82
*[images: s082_k1.png (620x713)]*

## Slide 83 — Why should miners participate?
- Bitcoin Rewards:
- all transaction fees in the block that the miner validated
- Specific mining block reward of newly minted coins in the process
- Bitcoins are created each time a new block is mined. The rate of block creation is adjusted every 2016 blocks to aim for a constant two week adjustment period (equivalent to 6 per hour.) The number of bitcoins generated per block is set to decrease geometrically, with a 50% reduction every 210,000 blocks, or approximately four years. The result is that the number of bitcoins in existence will not exceed slightly less than 21 million
- https://www.investopedia.com/thmb/TTvPuc5LoAsj-BHAdAV5KyRcvwA=/660x0/filters:no_upscale():max_bytes(150000):strip_icc():format(webp)/BlockReward-5c1bf7cf46e0fb0001dad7cc.png
- 17K$
- 129M$
- 3B$
- 26B$
*[images: s083_k1.png (660x495)]*

## Slide 84
- A lot of work by the community, most of which apparently lost!
- Only “one” solves the puzzle!
*[images: s084_k1.png (797x576), s084_k2.png (307x130)]*

## Slide 85
- Sustainability
- https://www.agendadigitale.eu/smart-city/bitcoin-allarme-inquinamento-un-mito-ecco-perche/
- https://www-agendadigitale-eu.translate.goog/infrastrutture/sostenibilita-ambientale-del-bitcoin-e-un-vero-problema-i-nodi-aperti/?_x_tr_sl=it&_x_tr_tl=en&_x_tr_hl=en&_x_tr_pto=sc
*[images: s085_k1.png (796x412), s085_k2.png (800x566)]*

## Slide 86
- https://ccaf.io/cbeci/index
*[images: s086_k1.png (1600x758)]*

## Slide 87
- Concentration of mining pools
- https://www.statista.com/statistics/1200477/bitcoin-mining-by-country/
*[images: s087_k1.png (702x420)]*

## Slide 88 — https://ccaf.io/cbnsi/cbeci/mining_map
*[images: s088_k1.png (1246x718)]*

## Slide 89
- https://mempool.space/graphs/mining/pools#1y
*[images: s089_k1.png (703x390)]*

## Slide 90
*[images: s090_k1.png (1080x771), s090_k2.png (1141x1200)]*

## Slide 91
- Scalability
*[images: s091_k1.png (1600x1043)]*

## Slide 92
- Source: Seibold and Samman 2016, fig. 2
*[images: s092_k1.png (1599x974)]*

## Slide 93 — What happens if no transactions are proposed for a long time? … namely, what if no blocks are added to the blockchain?
- What happens if no transactions are proposed for a long time?
- … namely, what if no blocks are added to the blockchain?
- Safety and Liveness of Bitcoin

## Slide 94
- https://bitcoin.org/bitcoin.pdf
*[images: s094_k1.png (616x783), s094_k2.png (256x256)]*

## Slide 95 — Blockchain Trilemma
*[images: s095_k1.png (1400x866), s095_k2.png (960x686)]*

## Slide 96
- https://images.prismic.io/algorandcom/69339ed2-4e64-453c-86df-e96cfa9e41e8_blockchain-trilemma.png?auto=compress,format
- If a hacker is able to secure control of more than half of the network (51%), they are able to alter a blockchain and manipulate transactions to steal from the network. In blockchain, the more nodes, the more security.
*[images: s096_k1.png (1605x891)]*

## Slide 97
- A cryptographic proof
- of the ownership of an asset (i.e. token)
- https://www.stakeholdermap.com/what-is-a-stake.jpg
*[images: s097_k1.png (560x315)]*

## Slide 98 — PoS Key concepts
- Accumulation of stake if difficult (similarly to accumulation of computational power)
- Owning a majority of the stake is very difficult
- If you invest in a system your rationale interest is that the system works properly

## Slide 99
*[images: s099_k1.png (2048x1639)]*

## Slide 100
- POW
- POS
- https://www.slickcharts.com/currency
*[images: s100_k1.png (634x609)]*

## Slide 101
*[images: s101_k1.png (2048x1159)]*

## Slide 102 — Beacon Chain: Slots and Epochs
- https://ethos.dev/beacon-chain
- https://medium.a41.io/an-introduction-to-the-pos-ethereum-architecture-3f676cfe69a1
- 12sec
- 6.4min
- At regime a block every 12s … slots can be empty
*[images: s102_k1.png (679x190)]*

## Slide 103 — Roles: POW Miners → PoS Validators
- An attestation is a validator vote, weighted by the validator balance.
- Each validator has a maximum balance of 32 ETH, but stakers can stake all their ETH.  For every 32 ETH staked, one validator is activated.
*[images: s103_k1.png (680x400)]*

## Slide 104 — Committees
- https://ethos.dev/beacon-chain
- For security, each slot has committees of at least 128 validators.  An attacker has less than a one in a trillion probability of controlling ⅔ of a committee stake.
- Pseudo Random process to select the committee members.
*[images: s104_k1.png (520x479), s104_k2.png (679x190)]*

## Slide 105 — Randomness
- RANDAO is a mechanism for generating "reasonably random" numbers in a decentralized way.
- The core idea behind RANDAO is to have a large group of people come together to generate a random number, instead of simply trusting one person to do it on everyone's behalf.
- https://eth2.incessant.ink/book/06__building-blocks/02__randomness.html
- RND3
- RND1
- RND2
- RND4
- mix(RND1, .., RNDn)
- A Review Of Random Number Generators (RNG) On Blockchain
*[images: s105_k1.png (622x742)]*

## Slide 106 — From Pow to PoS
- https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
- Notes: up to Dynamic Stake Using s-truncation. From there on is bonus material
*[images: s106_k1.png (256x256)]*

## Slide 107 — The “essence” of PoW
- H(prev hash, merkle root, nonce) < T
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[images: s107_k1.png (600x400)]*

## Slide 108 — From Pow to PoS: eliminate the nonce
- H(prev hash, merkle root, pk_n) < T · stake_n
- grinding attack: insert transactions in different position of the block such that the merkle root allow you to win the lottery … a validator tries multiple Merkle roots to improve its chance of winning
- who has more computational power wins!
- Each node n is initialized with a coin possessing stake stake_n, and a public/secret key pair (pk_n, sk_n) for signatures.
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 109 — From Pow to PoS: eliminate the merkle root
- H(prev hash, pk_n) < T · stake_n
- There is always a non-zero probability that no one can satisfy this equation for a given T and the protocol simply stalls forever. A way out is to allow everyone a second chance if
- no one wins the first round of the lottery. We can add one more variable in the hash function: the
- timestamp ts. We can discretize the time, for example, each node makes one attempt every second
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 110 — From Pow to PoS: add a timestamp ts to avoid stalls
- H(prev hash, ts, pk_n) < T · stake_n
- Since time keeps progressing (at least for honest nodes), this attempt prevents the stalling issue
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 111 — Wait a moment … no Merkle root?
- What are the implications?
- Since the block header no longer contains the Merkle root of all the transactions, the
- transactions can be added (or altered) into the block content after the node wins the lottery!
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 112 — How to ensure that the blockchain is tamper-resistant?
- First, the header wins the lottery. No merkle root to prevent grinding attacks
- Only after winning, the validator can add transactions to the block content and sign them.
- To prevent tampering, the content is linked back to the header and previous block content using hash pointers.
- With this structure, the adversary cannot modify the entire chain as long as some of the blocks are owned by honest nodes
- H(prev hash, ts, pk_n) < T · stake_n
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[images: s112_k1.png (499x314)]*

## Slide 113 — What if the adversary corrupt all honest nodes?
- A Key-Evolving Signature (KES) scheme is a cryptographic primitive in which private keys that are used for signing blocks are rotated in regular intervals. Old keys are deleted so they cannot be used for forging blocks produced in the past.
- ✅ A signer has a private key that evolves over time into new versions.
- ✅ Each key version can sign messages for a specific time period (or block height).
- ✅ Old keys are deleted/erased after use.
- This makes it cryptographically impossible for even the original validator to modify the block content later: they don’t have the key anymore to re-sign a modified block.
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 114 — Winners are known in advance!
- The winner of a lottery is actually known to the public ahead of time, so an adaptive adversary may still corrupt/bribe an honest node who is going to win the lottery at a known time in the future.
- H(prev hash, ts, pk_n) < T · stake_n
- All known information
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 115 — Verifiable Random Functions (VRFs)
- A Verifiable Random Function (VRF) is a cryptographic function that generates a pseudorandom output along with a proof that can be publicly verified. This verification confirms that the output was generated using the correct secret key
- https://algorand-school.github.io/algorand-school/slides/ViscontiConsensus.pdf
- https://www.youtube.com/watch?v=PJPJsMkTjec&t=17s
- https://livebook.manning.com/book/real-world-cryptography/chapter-8#91
*[images: s115_k1.png (794x345)]*

## Slide 116 — VRF
- A Verifiable Random Function (VRF) is a cryptographic primitive which enables the nodes to run the lottery with their secret keys as opposed to the public keys; the output of the VRF is verified using the corresponding public key
- VRF(prev hash, ts, sk_n) < T · stake_n
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 117 — Nothing at Stake (NaS)
- Honest nodes  mine on the tip of the longest chain
- Adversary can mine everywhere and tries to surpass the longest honest chain. This is possible because the adversary can use the same stake to mine blocks at many nodes in the blocktree without much computational cost (sign)
- While the number of adversarial blocks grows exponentially under the NaS attack, fortunately the depth of the adversarial tree grows only linearly.
- VRF(prev hash, ts, sk_n) < T · stake_n
- NaS attack succeed if  eβλ > (1 − β)λ → β ≥ 1/(1 + e) = 26.89%
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[images: s117_k1.png (499x314)]*

## Slide 118 — Could a different attack succeed with even smaller adversarial hash power?
- Private attack again is the worst case attack even in the PoS setting
- It is possible to prove that the protocol is secure (safe and live) against all attacks as long as β < 1/(1 + e).
- Therefore, we conclude that the security threshold for adversarial hash power for this protocol is exactly 1/(1 + e). This is roughly half the threshold of 50% of adversarial mining power for the security of the corresponding PoW longest chain protocol
- source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf

## Slide 119 — Remember
- BFT protocol provides deterministic safety guarantees (i.e consensus with finality)
- Fixed number of participants known in advance
- We can use BFT-like algorithms if we select a fixed “small” committee
*[images: s119_k1.png (850x511)]*

## Slide 120 — Key Idea: convert permissioned BFT to permissionless
- “A simple way to convert a permissioned BFT protocol to a permissionless one is to simply select a committee of fixed size (N) and run a BFT protocol to reach consensus on a new block.”
- As long as a supermajority of this random committee is online and honest, the BFT protocol is safe and live.
- … “However, it is difficult to elect a fixed committee size in a distributed verifiable manner. ”
- https://courses.grainger.illinois.edu/ece598pv/sp2021/lectureslides2021/ECE_598_PV_course_notes15_v2.pdf

## Slide 121 — Randomly select
- randomly select a committee of fixed size N ???
- randomness implies, random size!
- Assume for a moment a committee of fixed size N, we need a ⅔ supermajority of honest in the committee to guarantee he BFT protocol is safe and live
- Under the assumption that the fraction of honest in the whole population is 0.7
- How many of the N nodes in the committee are honest?
- The random variable of honest committee member
- X = Binomial(N,0.7)
- Prob. of a supermajority
- Fixed Size
*[images: s121_k1.png (480x300), s121_k2.png (267x80)]*

## Slide 122
- However, it is difficult to elect a fixed committee size in a distributed verifiable manner.
- But it is easy to do a random committee size → Verifiable Random Function (VRF)
- Liveness
- Expected Random Size
- Security
- honest in the whole population is 0.7
- Total players n=1000000
*[images: s122_k1.png (480x300)]*

## Slide 123 — Simple Committee Selection
- Each round r begins with the previous block Br-1
- You extract randomness from that block.
- Use that randomness (e.g., a hash lottery) to elect one committee.
- That committee runs a standard BFT protocol to agree on the next block Br​
- After consensus, that block is added to the chain.
- PROBLEMS: The committee is
- Known in advance (because the randomness is public)
- Fixed for the entire protocol of the round  (BFT multiple steps)
- Corruption (Adaptive Adversary)
*[images: s123_k1.png (437x286)]*

## Slide 124 — Algorand Committee Selection
- VRF
- not known in advance, due to private Sk
- A new committee for each phase of BFT
- to avoid the adversary knows the members
*[images: s124_k1.png (437x286)]*

## Slide 125 — Algorand Protocol: concept
- For each round round:
- Step 1
- Members of Committee 1 make a proposals for a new block
- Step 2
- Multiple proposals are possible. The proposal of the smallest hash of credentials is the leader
- Members of Committee 2 certify block  proposed by the leader by voting:ok, ¬ok
- Binary Consensus (either 0 or 1) on these votes:
- ok (0) → Bock proposal is finalized
- ¬ok (1) → Empty Block is finalized
- https://developer.algorand.org/docs/get-details/algorand_consensus/
- round
*[images: s125_k1.png (437x286)]*

## Slide 126 — Efficient Byzantine agreement on a bit (0,1)
- Every player broadcasts their current bit bi
- Each player updates bi based on what they received.
- ASSUMPTIONS: Among a total of 3t+1 nodes, t are Byzantine. Under this assumption:
- 2t+1 > ⅔ of players (BFT supermajority)
- The adversary controls t votes and condition 1  you saw 2t+1 zeros → 2t+1-t=t+1 are honest nodes voting 0.
- Honest nodes send only one vote → the nodes that voted 0 cannot vote 1.
- So the honest nodes voting 1 are 2t+1-(t+1) = t. The adversary can add other t votes (it can vote twice, it is Byzantine) for a total of 2t < 2t + 1 (so condition 2 does not hold)
- So either 1 or 2 happens, but 1 and 3 or 2 and 3 are possible
- Run this step sufficiently many times and let player i output its local value bi
- A shared random bit
*[images: s126_k1.png (420x113)]*

## Slide 127 — Analysis
*[images: s127_k1.png (897x173), s127_k2.png (870x140)]*

## Slide 128 — Termination
- Property A
- Property B
- Property C
*[images: s128_k1.png (865x568), s128_k2.png (871x62)]*

## Slide 129 — Implementing the common coin c
*[images: s129_k1.png (671x279)]*

## Slide 130 — Algorand Network Architecture
- https://www.algorand.com/technology/algorand-network-architecture
*[images: s130_k1.png (794x355), s130_k2.png (960x540)]*

## Slide 131 — Algorand Network Architecture
- P: Participation nodes are in charge of voting on new blocks and validating transactions. These nodes support the PPoS consensus mechanism
- R: Relay nodes serve as communication hubs on the network and can coordinate simultaneous validations.
- Relay nodes perform checks for duplicates and signatures on validated blocks. The relay node will spread this information to its connected nodes if the new block passes the review. This removes multiple steps from older validation processes.
*[images: s131_k1.png (960x540)]*

## Slide 132
- https://algorand.foundation/faq
*[images: s132_k1.png (834x646)]*

## Slide 133 — Algorand Specifications
- https://specs.algorand.co/
*[images: s133_k1.png (753x211)]*

## Slide 134
- https://people.csail.mit.edu/nickolai/papers/gilad-algorand-eprint.pdf
*[images: s134_k1.png (751x720)]*

## Slide 135
- Blockchain
- DISTRIBUTED
- LEDGER
- TECHNOLOGIES

## Slide 136
- https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=9907014
- MAIN GOAL: Illustrate the use od DAG instead of Blockchain as the data structure beyond a DLT
- https://dl.acm.org/doi/10.1145/3485188

## Slide 137
- IOTA
- The tangle a DAG
- The benefit is twofold: It allows for greater scalability and it eliminates the need to pay transaction fees to miners.
*[images: s137_k1.gif (867x500), s137_k2.gif (867x500)]*

## Slide 138
- https://blog.iota.org/the-tangle-an-illustrated-introduction-4d5eae6fe8d4/
*[images: s138_k1.png (512x318)]*

## Slide 139
- TANGLE: a DAG
- transaction
- When a new transaction
- joins the tangle,
- it chooses two previous
- transactions to approve.
- Transaction 5 approves 2 and 3
*[images: s139_k1.png (1139x352)]*

## Slide 140
- Essentially, a transaction votes on the validity of the transactions it is attached to and adds to the validity of the preceding transactions
*[images: s140_k1.png (2048x975)]*

## Slide 141
- TANGLE: a DAG
- Tips: unapproved transactions (6)
- The strategy for choosing which two tips to approve is very important, and is the key to IOTA’s unique technology
- e.g random selection
- Each incoming transaction needs to choose two tips to approve (there is always at least one!).
*[images: s141_k1.png (1139x352)]*

## Slide 142
- Simple example: Random choice of tips
- Each incoming transaction looks at all the currently unapproved transactions (i.e. tips), and simply chooses two at random
- source: https://blog.iota.org/the-tangle-an-illustrated-introduction-c0a86f994445

## Slide 143 — Avoid lazy tips
- A lazy tip is one that approves old transactions rather than recent ones → This does not help the network, since no new transactions are confirmed.
- Random selection does not help
- Force participants to only approve recent transactions → clash with the idea of decentralization.
*[images: s143_k1.png (1190x539)]*

## Slide 144 — More advanced tip selection: Unweighted Random Walk
- Random walk. A walker on the genesis walks towards the tips to select them.
- Very recent transactions, which are “invisible” to the current random walk, are shown as transparent.
- Note. number of transaction = 100, λ=2 → time about 50
- Note. λ very small  → chain
- Note. λ very big  → tree depth 1
*[images: s144_k1.gif (1162x597), s144_k2.png (161x40), s144_k3.png (256x197)]*

## Slide 145 — Bias our random walk, so we are less likely to choose lazy tips
- We will use the term cumulative weight to denote how important a transaction is.
- We are more likely to walk towards a heavy transaction than a light one.
- Definition cumulative weight: we count how many approvers a transaction has, and add one. We count both direct and indirect approvers. In the example below, transaction 3 has a cumulative weight of five, because it has four transactions which approve it (5 directly; 7, 8, and 10 indirectly).
*[images: s145_k1.png (1115x446)]*

## Slide 146 — Discouraging lacy behaviors?
- 16 is a lazy tip (it approve old transaction 7)
- In order for 16 to get selected by someone and thus approved, the random walker must reach transaction 7, and then choose transaction 16 over transaction 9.
- But this is unlikely to happen, because transaction 16 has a cumulative weight of 1, and transaction 9 has a cumulative weight of 7.
- selects 16 or 9?
- cumulative
- weight 7
- cumulative
- weight 1
*[images: s146_k1.png (1157x514)]*

## Slide 147 — Why it works?
- Only option
- Unlikely option
*[images: s147_k1.png (1157x514)]*

## Slide 148 — Do we need randomness?
- Super-weighted random walk: we choose the heaviest transaction, with no probabilities involved.

## Slide 149 — Risk
- The gray squares are tips, with zero approvers. While it is normal to have some tips on the right end of the diagram, it is a problem to see so many of them spread out across the timeline. These tips are transactions that are left behind, and will never be approved. This is the down-side to biasing our walk too much: if we insist on choosing only the heaviest transaction at any given point, a large percentage of the tips will never get approved. We are left with only a central corridor of approved transactions, and forgotten tips on the sidelines.
*[images: s149_k1.png (1174x455)]*

## Slide 150 — A bias α
- We need a method to define how likely we are to walk towards any particular approver at a given junction. The exact formula we choose is not important, as long as we give some bias to heavier transactions, and have a parameter to control how strong this bias is. This introduces our new parameter α, which sets how important a transaction’s cumulative weight is.
- α=0  → unweighted walk.
- α very high → super-weighted walk.
- In between, we can find a good balance between punishing lazy behavior and not leaving too many tips behind.
- Determining an ideal value for α is an important research topic in IOTA.
*[images: s150_k1.gif (1162x594)]*

## Slide 151 — Double spending
- Alice creates two branches in the tangle that cannot be reconciled.
- This creates a problem for honest users of IOTA: which branch should they approve?
- The solution to this problem is once again the weighted walk
- Eventually one of the branches will grow heavier than the other, and the lighter one will be abandoned. This also implies that a transaction cannot be considered to be confirmed immediately after it is issued, even if it has some approvers, since it might be part of a branch that will be abandoned eventually.
- In order to be sure your transaction is confirmed, you have to wait for its confirmation confidence to be high enough.
- Remember the longest chain?
*[images: s151_k1.png (739x391)]*

## Slide 152 — Confirmation confidence
- Run the tip selection algorithm 100 times.
- Count how many of those 100 tips approve (directly or indirectly) our transaction, and call it A.
- The confirmation confidence of our transaction is “A percent”.
- Transaction 9 is approved by two out of the four tips.
- If we were using uniform random tip selection, it would have a confidence of exactly 50%.
- However, the tips that approve it are apparently more likely than the tips that do not, which raises the confidence a bit.
*[images: s152_k1.png (1283x625)]*

## Slide 153
- Once Alice’s transaction reaches some very high confidence threshold, say 95%, it is very unlikely that it will be pushed out of the consensus.
- We should be careful and say very unlikely, rather than impossible; if Alice wants to cheat, and has enough computational power, she can try to double-spend.
*[images: s153_k1.png (739x391)]*

## Slide 154 — Attack
- Alice will issue a transaction paying Charlie, instead of Bob.
- She will have to approve two old transactions with it, which do not reference her payment to Charlie.
- She will then start issuing as many transactions as she can, trying to raise the cumulative weight of her new branch.
- If she has enough computational power, she can cause the entire IOTA network to believe her and follow her new branch, thus re-writing history and successfully double-spending.
- If we look at the confidence level of her transaction with Bob, we will see it declining from 95% to eventually zero.
*[images: s154_k1.png (739x391), s154_k2.png (819x1024)]*

## Slide 155 — PoW as Antispam
- https://iota.stackexchange.com/questions/1705/how-is-the-pow-in-iota-better-than-in-bitcoin#:~:text=In%20IOTA%2C%20the%20POW%20is,decide%20what%20the%20truth%20is.
- The minWeightMagnitude (MWM) is the minimum number of zeroes that a proof-of-work output/transaction hash must end with to be considered valid by full nodes.
*[images: s155_k1.png (680x767)]*

## Slide 156 — The Coordinator
- https://www.reddit.com/r/Iota/comments/8iz7ts/iota_and_when_to_expect_the_coo_to_be_removed/
- https://wiki.iota.org/learn/about-iota/
- This attack is a risk if Alice can send more transactions than everyone else combined, or close to it.
- While not a major risk in a mature and active network, it is a real problem in the meanwhile. There are not enough transactions going through the system for it to be safe from a concentrated double-spend attack.
- Every two minutes, a milestone transaction is issued by the IOTA Foundation, and all transactions approved by it are considered to have a confirmation confidence of 100%, immediately.
- This acts as a protective mechanism while the IOTA network keeps growing toward the necessary activity from adoption needed to keep the network secure in a 100% decentralized manner, where the full Tangle distributed consensus algorithm kicks in. At that point, the IOTA Foundation will shut down the Coordinator and let the Tangle evolve entirely on its own.
- https://en.wikipedia.org/wiki/IOTA_(technology)
*[images: s156_k1.gif (743x500), s156_k2.png (902x478)]*

## Slide 157 — Replacing the Coordinator with a Validator Committee
- We are not currently planning to expand the committee through additional members, as the Validator Committee is only a temporary measure. It will be replaced by IOTA 2.0, where committee formation will be permissionless and based on token stake. Additionally, the BFT consensus algorithm in the Validator Committee will be replaced by IOTA 2.0's unique On-Tangle voting mechanism, which also eliminates the need for milestones
- https://blog.iota.org/replacing-coordinator-with-validator-committee/
*[images: s157_k1.png (698x278)]*

## Slide 158 — Blockchain technologies
- ‹#›
- Transactability / visibility
- Private
- Public
- Permissionless
- Selected nodes cantransact and view,all nodes canparticipate in consensus
- Every node cantransact and view,participate in consensus
- Permissioned
- Selected nodes cantransact and view, orparticipate in consensus
- Every node cantransact and view,selected nodesparticipate in consensus
- Consensus
*[images: s158_k1.png (583x378)]*

## Slide 159 — To what extent permissioned/private blockchain are different from distributed databases
- Permissioned blockchains and distributed databases are essentially two different ways of storing and managing data in a distributed system
- Model of Trust
  - Distributed databases can entail a C/S architecture
  - Level of decentralization → a single organization no conflict of interest (see privacy)
  - Do you need consensus ?
  - Under what assumptions ?
- Properties
  - Immutability  → CRUD vs CRAB
  - Permissioned Solutions can  relay on  Distributed Ledger Technologies, not necessarily a Blockchain
  - Privacy and Data Utility
  - Programming in an adversarial setting

## Slide 160 — Do you need consensus
- Source: https://www.weetech.de/en/news-info/tester-abc/distributed-system-1/
- inspired by [1]
- Only selected and well known nodes participate to consensus
- Consensus:
- in a “protected” environment → crash failures might be sufficient → raft, paxos
- in a “public” environment → byzantine failure required → attacker might impersonate or corrupt a legitimate node → PBFT, Hyperledger Fabric
*[images: s160_k1.png (556x400), s160_k2.png (1000x667)]*

## Slide 161 — Blockchain Trilemma
*[images: s161_k1.png (583x378)]*

## Slide 162 — The need of a strategic plan
- – ‹#› –
- Why blockchain: Provide highest security guarantees to end-users
- What guarantees: integrity, immutability, confidentiality, non-repudiation, authentication, authorization, availability
- All of them are already guaranteed more effectively and efficiently in centralised architectures
- Key elements of a Blockchain
- Strategic Challenges
- Decentralized governance
- Among which autonomous entities? What governance? Accountability?
- Shift from privacy to transparency
- Law and regulations (GDPR), protection of assets, ZK
- From trust (to individuals) to consensus (from the society)
- Identity and pseudonymity, Self-Sovereign-Identity
- Algorithmic governance
- Accountability, Smart Contracts, Tokenization of Physical assets
- Trilemma
- Security vs Decentralization vs Scalability

## Slide 163 — A rich decentralized ecosystem
- – ‹#› –
- Scalability
- Resource Constrained Devices
- Towards the Inter Blockchain …
- as already happened for  Internet
- https://dlt.mobi/
- ( e.g. public
- proof)
*[images: s163_k1.png (666x1024), s163_k2.png (300x168), s163_k3.png (2048x1467), s163_k4.png (1503x991), s163_k5.png (300x273), s163_k6.png (201x78)]*
