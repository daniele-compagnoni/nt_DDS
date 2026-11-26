## Page 1 — Safety and Liveness of Bitcoin
                       Safety and Liveness of Bitcoin
                        … and their relationship with
                               dependability
                                         Andrea Vitaletti
                                   vitaletti@diag.uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-001-000.png (500x151), img-001-001.png (500x151)]*

## Page 2 — Dependability Attributes (or requirements)
                  Dependability Attributes (or requirements)
                                                  Readiness of correct service: the system is operational
                                   Availability              and accessible when required.
                                                  Continuity of correct service: performs correctly over
                                   Reliability                    time without failure.
                                                  Absence of catastrophic consequences on the user(s)
                                     Safety           and the environment (e.g. data corruption)
                                    Integrity         Absence of unauthorized system alterations
                           Maintainability               Ability to undergo updates and repairs
    andrea.vitaletti@uniroma1.it
*[embedded images: img-002-002.png (500x151), img-002-003.png (500x151), img-002-004.png (1000x139), img-002-005.png (1000x139), img-002-006.png (955x195), img-002-007.png (955x195), img-002-008.png (1000x139), img-002-009.png (1000x139), img-002-010.png (955x195), img-002-011.png (955x195), img-002-012.png (1000x139), img-002-013.png (1000x139), img-002-014.png (955x195), img-002-015.png (955x195), img-002-016.png (1000x139), img-002-017.png (1000x139), img-002-018.png (955x195), img-002-019.png (955x195), img-002-020.png (1000x139), img-002-021.png (1000x139), img-002-022.png (955x195), img-002-023.png (955x195)]*

## Page 3 — Dependability
     Dependability
                                             From Data to Random
     Evaluation                                    Variable
                                                (Distribution)
                                   logs
                                          PERFORMANCE
                   DEPENDABILITY               &
                                           WORKLOAD
    andrea.vitaletti@uniroma1.it
*[embedded images: img-003-024.png (500x151), img-003-025.png (500x151), img-003-026.png (241x342), img-003-027.png (571x382), img-003-028.png (187x91), img-003-029.png (400x146), img-003-030.png (400x146)]*

## Page 4 — Liveness and Safety in Blockchain
     Liveness and Safety in Blockchain
           ●     Liveness: Something good eventually happens. In blockchains, this means
                 that valid transactions submitted by honest users are eventually
                 included and committed.
           ●     Safety: Nothing bad ever happens. In blockchains, this means that honest
                 nodes never commit conflicting blocks at the same height, (i.e. they can
                 never disagree)
         NOTE: Safety guarantees that conflicting decisions cannot both become final;
         finality tells us when a particular decision can be considered irreversible.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-004-031.png (500x151), img-004-032.png (500x151)]*

## Page 5 — Finality: the guarantee that a transaction cannot be
     Finality: the guarantee that a transaction cannot be
     reversed.
          Probabilistic Finality (The "Liveness" Approach)                       Absolute (Deterministic) Finality (The "Safety"
                                                                                 Approach)
          This is used by Bitcoin, Dogecoin, and older versions of
          Ethereum.                                                              This is used by BFT-like, Cosmos, Solana (mostly), and
                                                                                 centralized payment systems.
             ●    How it works: The blockchain never explicitly says "This
                  block is 100% final." Instead, as more blocks are added          ●    How it works: A block is not added to the chain until a
                  on top of your transaction, it becomes exponentially                  supermajority (e.g 66%) of validators have signed it.
                  harder and more expensive to reverse it.                              Once that block is added, it is instantly final. It cannot be
             ●    The User Experience: You send a transaction, and you                  reversed unless 1/3 of the network conspires to commit
                  have to wait.                                                         fraud (which usually destroys their staked money).
                     ○    0 Confirmations: The transaction is in the waiting       ●    The User Experience: The moment the transaction says
                          room (mempool). It's not safe yet.                            "Success," it is done. You don't need to wait for "more
                     ○    1 Confirmation: It's in a block. Mostly safe, but a           confirmations."
                          small chance of a "reorg" (the chain changing its        ●    Trade-off: You get Safety (instant certainty), but you risk
                          mind).                                                        Liveness. If more than 33% of validators go offline or lose
                     ○    6 Confirmations: It is buried under 6 blocks of               network connectivity, the threshold can't be met and the
                          work. It is now statistically "final" (99.99% safe).          chain stops producing blocks until they recover.
             ●    Trade-off: You get Liveness (the chain never stops), but
                  you sacrifice speed of certainty. You have to wait for time
                  to pass to feel safe.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-005-033.png (500x151), img-005-034.png (500x151)]*

## Page 6 — Distributed                Blockchain                               Informal Explanation
        Distributed                Blockchain                               Informal Explanation
         Systems                   Properties
       Dependability
    Availability                   Liveness     If the blockchain has liveness, it means new transactions can be processed
                                                and included, making the system usable and "alive".
    Integrity & Safety             Security     Security in blockchains ensures that no invalid transactions are confirmed,
                                                and no conflicting views of history are accepted. This maps directly to
                                                ensuring the system behaves safely and data is trustworthy.
    Reliability                    Security +   A blockchain is reliable if it always ensures both liveness and security under
                                   Liveness     the defined adversarial model.
    Maintainability                !!!          This is less commonly discussed in blockchain literature but is important in
                                                practice (e.g. for upgrades and protocol changes).
    andrea.vitaletti@uniroma1.it
*[embedded images: img-006-035.png (500x151), img-006-036.png (500x151)]*

## Page 7 — “While the proof intuition, as outlined in that post,
      “While the proof intuition, as outlined in that post,
      is still reasonably simple, the actual proof has
      become quite delicate and crafty over the years.”
     https://decentralizedthoughts.github.io/2019-11-29-Analysis-Nakamoto/   https://decentralizedthoughts.github.io/2023-10-30-Analysis-Nakamoto/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-007-037.png (500x151), img-007-038.png (500x151), img-007-039.png (772x559), img-007-040.png (802x641)]*

## Page 8 — Proof Intuition
    Proof Intuition
    Assumptions - Nakamoto consensus
                1.     Longest chain wins. A node adopts the longest proof-of-work (PoW) chain to its
                       knowledge (breaking ties arbitrarily) and attempts to mine a new block that
                       extends this longest chain;
                2.     Disseminate blocks. Upon adopting a new longest chain, either through mining
                       or by receiving from others, a node broadcasts the newly acquired block(s);
                3.     k-confirmation commit. A node commits a block if it is buried at least k blocks
                       deep in the longest chain adopted by that node.
                                   PoW modelled as a Poisson
    andrea.vitaletti@uniroma1.it
*[embedded images: img-008-041.png (500x151), img-008-042.png (500x151), img-008-043.png (586x113)]*

## Page 9 — Mining as a Poisson Process
    Mining as a Poisson Process
     Blocks are produced according to a
     memoryless Poisson process with arrival rate α.
     Over any time interval t, the expected total
     number of honest blocks mined is αt.
     Poisson process → Exponential inter arrival time
     between two consecutive blocks
         ●     in bitcoin → 1 block every 10 min (600 sec)
         ●     in ethereum → 1 block every 13 sec
    andrea.vitaletti@uniroma1.it
*[embedded images: img-009-044.png (500x151), img-009-045.png (500x151), img-009-046.png (711x464), img-009-047.png (2048x272), img-009-048.png (2048x272)]*

## Page 10 — Tailgaters
    Tailgaters
           Assume all honest nodes, namely they follow the protocol
                                                                 T
                                          L                 N
     ●      Taligater: a node mined before the time ∆ necessary to receive updates
     ●      Taligater T and non-tailgater N both had time to receive the propagation of L
            (> ∆) and are consequently linked to L
     ●      T is mined in a time < ∆ from N and consequently cannot hear the propagation of N
     ●      T and N represent two distinct legit stories → fork
    Lemma 5(i). Non-tailgaters (⏹,⏹) do not have the same height.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-010-049.png (500x151), img-010-050.png (500x151), img-010-051.png (1350x360), img-010-052.png (136x128), img-010-053.png (136x128), img-010-054.png (136x128), img-010-055.png (136x128)]*

## Page 11 — What fraction of honest blocks are tailgaters vs.
    What fraction of honest blocks are tailgaters vs.
    non-tailgaters?
              ❏      A block is a non-tailgater if the time gap T since the previous block exceeds (>)
                     the propagation delay ∆
              ❏      Poisson process → Exponential inter arrival time between two consecutive blocks
                      ❏ Non-tailgater (⏹,⏹) with probability g
                      ❏ Tailgater (⏹) with probability 1-g
              ❏      By linearity of expectation, the expected rate at which non-tailgater blocks are
                     created is the total mining rate (α) multiplied by the probability that a given block
                     is a non-tailgater (g) → gα
              ❏      Non-tailgaters all have different heights (Lemma 5(i), they don’t compete with
                     each other) and extend the chain→ lower bound on the longest chain growth
                     → l.b. on Liveness
    andrea.vitaletti@uniroma1.it
*[embedded images: img-011-056.png (500x151), img-011-057.png (500x151), img-011-058.png (136x128), img-011-059.png (136x128), img-011-060.png (136x128), img-011-061.png (136x128), img-011-062.png (136x128), img-011-063.png (136x128), img-011-064.png (2048x226), img-011-065.png (2048x226)]*

## Page 12 — Looners
    Looners
             Lemma 5(ii). A loner (⏹) is the only honest block at its height.
                                                          Two honest nodes
                                                          at the same height
                                    The only honest
                                    block at its height
             In expectations the # of looners grows as
    andrea.vitaletti@uniroma1.it
*[embedded images: img-012-066.png (500x151), img-012-067.png (500x151), img-012-068.png (1350x360), img-012-069.png (136x128), img-012-070.png (136x128)]*

## Page 13 — Safety: The adversary does not mines more blocks
    Safety: The adversary does not mines more blocks
    than honest nodes mine loners
       Safety:                     honest majority assumption taking into account network delay
    andrea.vitaletti@uniroma1.it
*[embedded images: img-013-072.png (500x151), img-013-073.png (500x151), img-013-074.png (512x512), img-013-075.png (512x512), img-013-076.png (512x512), img-013-077.png (512x512), img-013-078.png (144x228), img-013-079.png (144x228), img-013-080.png (396x276), img-013-081.png (396x276), img-013-082.png (888x276), img-013-083.png (888x276)]*

## Page 14 — g is a probability → 0 < g < 1
                                   g is a probability → 0 < g < 1
                                   Liveness:
                                   Safety:
                                                                    Safety and Liveness
    andrea.vitaletti@uniroma1.it
*[embedded images: img-014-084.png (500x151), img-014-085.png (500x151), img-014-086.png (888x276), img-014-087.png (888x276), img-014-088.png (756x228), img-014-089.png (756x228), img-014-090.png (1356x252), img-014-091.png (1356x252), img-014-092.png (888x276), img-014-093.png (888x276), img-014-094.png (2048x226), img-014-095.png (2048x226)]*

## Page 15 — 0
                                       0
                                   1
    andrea.vitaletti@uniroma1.it
*[embedded images: img-015-096.png (500x151), img-015-097.png (500x151), img-015-098.png (782x310), img-015-099.png (592x472), img-015-100.png (1164x252), img-015-101.png (1164x252), img-015-102.png (588x204), img-015-103.png (588x204), img-015-104.png (1020x288), img-015-105.png (1020x288)]*

## Page 16 — https://arxiv.org/pdf/2203.06357
    https://arxiv.org/pdf/2203.06357
    andrea.vitaletti@uniroma1.it
*[embedded images: img-016-106.png (500x151), img-016-107.png (500x151), img-016-108.png (761x389)]*

## Page 17 — Nakamoto Analysis
    Nakamoto Analysis
     Section 11. Calculations of the whitepaper
     https://bitcoin.org/bitcoin.pdf
     An Explanation of Nakamoto’s Analysis of
     Double-spend Attacks
     https://arxiv.org/abs/1701.03977
    andrea.vitaletti@uniroma1.it
*[embedded images: img-017-109.png (500x151), img-017-110.png (500x151), img-017-111.png (362x272), img-017-112.png (591x65)]*
