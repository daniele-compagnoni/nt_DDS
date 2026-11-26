## Page 1 — Blockchain Introduction
                           Blockchain Introduction
                                             Andrea Vitaletti
                                   https://andreavitaletti.github.io/BC/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-001-000.png (500x151), img-001-001.png (500x151)]*

## Page 2 — GOAL
     GOAL
                       Achieve consensus on what is a blockchain, the main tech ingredients to implement it
                       and describe its evolution ;-)
                                                                                                              https://d1yhils6iwh5l5.cloudfront.net/charts/resized/76392/large/04.12.2019_consensus_cartoon.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-002-002.png (500x151), img-002-003.png (500x151), img-002-004.png (1200x675)]*

## Page 3 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Tech
    SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-003-005.png (500x151), img-003-006.png (500x151), img-003-007.png (2048x1024), img-003-008.png (980x980)]*

## Page 4 — A transaction: the exchange (or agreement for an
                                                                                                              A transaction: the exchange (or agreement for an
                                                                                                              exchange) of an asset
    https://www.blockchain.com/explorer/transactions/btc/68e9a945414bc9b7a768be36ea1df992e08ffee5527a30c2b70d4474bfa8f9ec
                                                                                                                                                         WHEN
                                                                                                                                          FROM                              TO
                                                                                                                                         (state A)                       (state B)
                                                                                                                                                     WHAT (i.e. asset)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-004-009.png (500x151), img-004-010.png (500x151), img-004-011.png (382x547)]*

## Page 5 — Financial Assets: the evolution
     Financial Assets: the evolution
     of Money
         5000 B.C.                                        7th Century                                               1928                                         2009
         Barter                                           B.C.                                                      Plastic                                      Crypto
         System                                           Metal Coins                                               Cards                                        Currency
                                4000 B.C.                                             812 Paper                                          1994
                                Gold                                                  Money                                              Electronic
                                                                                                                                         Money
    source https://thumbs.dreamstime.com/b/evolution-money-concept-set-abstract-diagram-describing-years-particular-measure-was-used-vector-illustration-222996275.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-005-012.png (500x151), img-005-013.png (500x151), img-005-014.png (500x202), img-005-015.png (170x296), img-005-016.png (1600x1183), img-005-017.png (225x225)]*

## Page 6 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-006-018.png (500x151), img-006-019.png (500x151), img-006-020.png (320x180)]*

## Page 7 — Trust individuals … or servers ;-)
    Trust individuals … or servers ;-)
                                            BLACK
                                             BOX
                                         “humans in the
                                             loop”
    andrea.vitaletti@uniroma1.it
*[embedded images: img-007-021.png (500x151), img-007-022.png (500x151), img-007-023.png (1536x1024)]*

## Page 8 — Consensus from the collectivity
    Consensus from the collectivity
                                        WHITE
                                         BOX
                                      “algorithms”
                                         BOXX
    andrea.vitaletti@uniroma1.it
*[embedded images: img-008-024.png (500x151), img-008-025.png (500x151), img-008-026.png (871x581)]*

## Page 9 — In the networking world
    In the networking world
                                                                             Paul Baran
                                    CENTRALIZED
                                   DECENTRALIZED
                                    DISTRIBUTED
                                                   source: https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf
                                                   thanks to https://www.youtube.com/watch?v=CEatlMM0QrQ
    andrea.vitaletti@uniroma1.it
*[embedded images: img-009-027.png (500x151), img-009-028.png (500x151), img-009-029.png (775x159), img-009-030.png (749x256), img-009-031.png (801x247), img-009-032.png (189x190)]*

## Page 10 — Consensus
    Consensus
      In distributed systems and blockchain, a consensus algorithm allows a group of distributed
      nodes to agree on a common value or state, even when some nodes may fail or behave
      maliciously.
      1. Agreement
      All honest (non-faulty) nodes should eventually agree on the same value.
      2. Validity
      The value decided by the nodes must satisfy the rules of the protocol.
      3. Termination
      Every honest node should eventually reach a decision.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-010-033.png (500x151), img-010-034.png (500x151)]*

## Page 11 — A bit of confusion when considering governance
    A bit of confusion when considering governance
                           Centralized                                Decentralized
                           Trust                                      Consensus
                                         Distributed disappeared!!!
    andrea.vitaletti@uniroma1.it
*[embedded images: img-011-035.png (500x151), img-011-036.png (500x151), img-011-037.png (1536x1024), img-011-038.png (871x581)]*

## Page 12 — Transaction
    Transaction
                                                      WHEN
          FROM                                                                                          TO
                                                       WHAT                                                             An atomic event supported by the
                                                                                                                        protocol
                                                                                                                         ● Andrea → Maria 1 BTC
                                                       Block                                                             ● State 1 → State 2 in the “world
                                                                                                                             computer”
          Andrea                                                                                      Maria
                                                       1 BTC
    SOURCE https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/CanadianCheque.svg/1920px-CanadianCheque.svg.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-012-039.png (500x151), img-012-040.png (500x151)]*

## Page 13 — Atomic
     Atomic
                                                         49   48       47
      50 coins                                                                             50 coins
                                   10 coins        ok              1        2        ...
      20 coins                                                         21       22         20 coins
                                              10 coins
    andrea.vitaletti@uniroma1.it
*[embedded images: img-013-041.png (500x151), img-013-042.png (500x151), img-013-043.png (220x230), img-013-044.png (220x230), img-013-045.png (1042x1042), img-013-046.png (1042x1042), img-013-047.png (1042x1042), img-013-048.png (1042x1042), img-013-049.png (220x230), img-013-050.png (220x230)]*

## Page 14 — Ledger of transactions
    Ledger of transactions
                    FROM           TO   WHEN    WHAT
                    A              B    a/b/c   10
                    B              C    e/f/g   5
                    B              D    e/f/g   7
                    …              …    …       …
    andrea.vitaletti@uniroma1.it
*[embedded images: img-014-051.png (500x151), img-014-052.png (500x151), img-014-053.png (512x512), img-014-054.png (512x512)]*

## Page 15 — SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-1_-Compone
    SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-1_-Components-of-a-Payments-Network-Traditional-vs-Blockchain.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-015-055.png (500x151), img-015-056.png (500x151), img-015-057.png (1048x495)]*

## Page 16 — Ledger of transactions: WHERE
    Ledger of transactions: WHERE
                                                   intermediaries
                                                                      EASY
        FROM             TO        WHEN    WHAT
                                                        trust
        A                B         a/b/c   10
        B                C         e/f/g   5
        B                D         e/f/g   7
        …                …         …       …
                                                                      DIFFICULT
                                                  disintermediation
    andrea.vitaletti@uniroma1.it                     consensus
*[embedded images: img-016-058.png (500x151), img-016-059.png (500x151), img-016-060.png (179x119), img-016-061.png (266x190), img-016-062.png (775x159), img-016-063.png (801x247), img-016-064.png (1536x1024), img-016-065.png (871x581)]*

## Page 17 — WHERE
       WHERE
       CENTRALIZED
       EASY
    andrea.vitaletti@uniroma1.it
*[embedded images: img-017-066.png (500x151), img-017-067.png (500x151), img-017-068.png (775x159), img-017-069.png (512x512), img-017-070.png (512x512)]*

## Page 18 — WHERE
       WHERE
       DISTRIBUTED
    andrea.vitaletti@uniroma1.it
*[embedded images: img-018-071.png (500x151), img-018-072.png (500x151), img-018-073.png (801x247), img-018-074.png (512x512), img-018-075.png (512x512), img-018-076.png (512x512), img-018-077.png (512x512), img-018-078.png (512x512), img-018-079.png (512x512), img-018-080.png (512x512), img-018-081.png (512x512), img-018-082.png (512x512), img-018-083.png (512x512), img-018-084.png (512x512), img-018-085.png (512x512), img-018-086.png (512x512), img-018-087.png (512x512), img-018-088.png (512x512), img-018-089.png (512x512), img-018-090.png (512x512), img-018-091.png (512x512)]*

## Page 19 — What is blockchain?
     What is blockchain?
             DIFFICULT: from trust to consensus (i.e. decentralized governance)
          A distributed ledger that can record transactions in an
          immutable, verifiable and permanent way
                         EASY                          MORE COMPLEX
          What transactions are recorded and in which order (CONSENSUS)?
          ❏ permissioned
          ❏ permissionless
          Who can read the transaction written in chain or make new proposals?
          ❏ private
          ❏ public
    andrea.vitaletti@uniroma1.it
*[embedded images: img-019-092.png (500x151), img-019-093.png (500x151)]*

## Page 20 — VS
                                   VS
    andrea.vitaletti@uniroma1.it
*[embedded images: img-020-094.png (500x151), img-020-095.png (500x151), img-020-096.png (260x280), img-020-097.png (225x225), img-020-098.png (281x180), img-020-099.png (179x119), img-020-100.png (179x119), img-020-101.png (1600x1600), img-020-102.png (1600x1600), img-020-103.png (1600x1600), img-020-104.png (1600x1600), img-020-105.png (1600x1600), img-020-106.png (1600x1600), img-020-107.png (1600x1600), img-020-108.png (1600x1600), img-020-109.png (260x280), img-020-110.png (775x159), img-020-111.png (801x247)]*

## Page 21 — (Individuals)
                                   (Individuals)
                                      TRUST
                                      VS
                                    CONSENSUS
                                   (Community)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-021-112.png (500x151), img-021-113.png (500x151), img-021-114.png (260x280), img-021-115.png (179x119), img-021-116.png (179x119), img-021-117.png (1600x1600), img-021-118.png (1600x1600), img-021-119.png (1600x1600), img-021-120.png (1600x1600), img-021-121.png (1600x1600), img-021-122.png (1600x1600), img-021-123.png (1600x1600), img-021-124.png (1600x1600), img-021-125.png (260x280), img-021-126.png (775x159), img-021-127.png (801x247)]*

## Page 22 — SIMPLE EXPERIMENT: what do you observe?
    SIMPLE EXPERIMENT: what do you observe?
                 ● Yahoo.co.jp
                 ● nslookup Yahoo.co.jp → 183.79.135.206
                 ● curl
                   http://api.geoiplookup.net/?query=183.79.135.206
                 ● ping 183.79.135.206 -c 20
                 ● Do the same with www.uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-022-128.png (500x151), img-022-129.png (500x151)]*

## Page 23 — INFORMATION
                                               INFORMATION
             DELAY                             ASYMMETRY
             or MISS
             or …
                                   CONSENSUS
    andrea.vitaletti@uniroma1.it
*[embedded images: img-023-130.png (500x151), img-023-131.png (500x151), img-023-132.png (300x168), img-023-133.png (317x159), img-023-134.png (317x159)]*

## Page 24 — Order of events
    Order of events
                                   two inconciliable transactions
                                   (txI,txE )
    andrea.vitaletti@uniroma1.it
*[embedded images: img-024-135.png (500x151), img-024-136.png (500x151), img-024-137.png (260x280), img-024-138.png (1600x1600), img-024-139.png (1600x1600), img-024-140.png (1600x1600), img-024-141.png (1600x1600), img-024-142.png (1600x1600), img-024-143.png (1600x1600)]*

## Page 25 — Order the events               If two inconciliable transactions (txI,txE) happens
    Order the events               If two inconciliable transactions (txI,txE) happens
                                   only the first “recorded” (txI)is considered legitimate
                                                                            Pending Transactions
                                                                                                              txB
                                                                                             txE
                                                                                                    txG
                                                               Block 20           Block 21         Block 22
                                                                 txA                txD              txL
                                                                 txM                 txI             txH
                                                                 txC                txF
                                                                          Confirmed Transactions
                                                                           Finality: a transaction, once added to the
                                                                           chain, is irreversible and can no longer
                                                                           (w.h.p) be altered or reversed
    andrea.vitaletti@uniroma1.it
*[embedded images: img-025-144.png (500x151), img-025-145.png (500x151), img-025-146.png (260x280), img-025-147.png (1600x1600), img-025-148.png (1600x1600), img-025-149.png (1600x1600), img-025-150.png (1600x1600), img-025-151.png (1600x1600), img-025-152.png (1600x1600)]*

## Page 26 — Transaction
    Transaction
                                                      WHEN
          FROM                                                                                          TO
                                                       WHAT
                                                       Block
                                                                                                                        time
          Andrea                                                                                      Maria
                                                       1 BTC
    SOURCE https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/CanadianCheque.svg/1920px-CanadianCheque.svg.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-026-153.png (500x151), img-026-154.png (500x151), img-026-155.png (950x400), img-026-156.png (950x400), img-026-157.png (950x400), img-026-158.png (950x400), img-026-159.png (950x400), img-026-160.png (950x400), img-026-161.png (950x400), img-026-162.png (950x400)]*

## Page 27 — Ipse dixit
    Ipse dixit
         https://images.prismic.io/algorandcom/5e93c30105
         076be6c3439f67cc74064ac13765a1_founder-silvio.jp
         g?auto=compress%2Cformat
    andrea.vitaletti@uniroma1.it
*[embedded images: img-027-163.png (500x151), img-027-164.png (500x151), img-027-165.png (791x203), img-027-166.png (500x369)]*

## Page 28 — How does a transaction get into the blockchain
    How does a transaction get into the blockchain
                                                                                            CONSENSUS
                                                                                                        Diﬀerent
                                                                                                        nodes
                                                                                                        might
                                                                                                        have
                                                                                                        diﬀerent
                                                                                                        views
      https://www.researchgate.net/figure/Transaction-flow-in-a-Blockchain_fig1_342012510
    andrea.vitaletti@uniroma1.it
*[embedded images: img-028-167.png (500x151), img-028-168.png (500x151), img-028-169.png (850x424)]*

## Page 29 — How to select what blocks are recorded in the
                   How to select what blocks are recorded in the
                       blockchain and what is their order?
                                   The problem of consensus
    andrea.vitaletti@uniroma1.it
*[embedded images: img-029-170.png (500x151), img-029-171.png (500x151)]*

## Page 30 — How to achieve consensus
    How to achieve consensus
                                   Algorithms vs (for) Humans
    andrea.vitaletti@uniroma1.it
*[embedded images: img-030-172.png (500x151), img-030-173.png (500x151), img-030-174.png (1024x1024)]*

## Page 31 — source: https://images.squarespace-cdn.com/content/v1/57cafc06893fc06c8c430b02/14778206127
    source: https://images.squarespace-cdn.com/content/v1/57cafc06893fc06c8c430b02/1477820612716-DK2V3UR1C2BPKJG49Z9L/image-asset.png?format=1000w
    andrea.vitaletti@uniroma1.it
*[embedded images: img-031-175.png (500x151), img-031-176.png (500x151), img-031-177.png (2048x843)]*

## Page 32 — Blockchain Trilemma
    Blockchain Trilemma
    andrea.vitaletti@uniroma1.it
*[embedded images: img-032-178.png (500x151), img-032-179.png (500x151), img-032-180.png (1400x866), img-032-181.png (960x686)]*

## Page 33 — SOURCE https://cdn.howmuch.net/articles/crypto-transactions-compared-ce3b.jpg
    SOURCE https://cdn.howmuch.net/articles/crypto-transactions-compared-ce3b.jpg
                                                                                    andrea.vitaletti@uniroma1.it
*[embedded images: img-033-182.png (500x151), img-033-183.png (500x151), img-033-184.png (1600x1043)]*

## Page 34 — Technologies of a Blockchain
    Technologies of a Blockchain
                           Hash Functions
                                                   P2P communication
                                                   protocols
                           Asymmetric Encryption
                                                   Consensus
                            Merkle Trees
                            Key-value Databases
    andrea.vitaletti@uniroma1.it
*[embedded images: img-034-185.png (500x151), img-034-186.png (500x151), img-034-187.png (980x980), img-034-188.png (200x200), img-034-189.png (200x200), img-034-190.png (200x200), img-034-191.png (200x200), img-034-192.png (512x512), img-034-193.png (512x512), img-034-194.png (980x980), img-034-195.png (512x512), img-034-196.png (512x512)]*

## Page 35 — Censorship
          Censorship
          Resistant
       https://news.bitcoin.com/deploying-censorship-resistance-to-
       uphold-decentralization/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-035-197.png (500x151), img-035-198.png (500x151), img-035-199.png (1600x1600)]*

## Page 36 — DB vs Blockchain
     DB vs Blockchain
                                   CRUD → CRAB
    andrea.vitaletti@uniroma1.it
*[embedded images: img-036-200.png (500x151), img-036-201.png (500x151), img-036-202.png (722x322)]*

## Page 37 — Privacy and Blockchain
     Privacy and Blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-037-203.png (500x151), img-037-204.png (500x151), img-037-205.png (825x596)]*

## Page 38 — A rich, but in many case unmet narrative
    A rich, but in many case unmet narrative
                                               https://www.intechopen.com/media/chapter/72069/media/F1.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-038-206.png (500x151), img-038-207.png (500x151), img-038-208.png (746x515)]*

## Page 39 — (Wüst & Gervais)
                                                (Wüst & Gervais)
       Do We
       need
       Blockchain?
         https://eprint.iacr.org/2017/375.pdf
    andrea.vitaletti@uniroma1.it
*[embedded images: img-039-209.png (500x151), img-039-210.png (500x151), img-039-211.png (1237x809)]*

## Page 40 — Current situation … at least in Italy
         Current situation … at least in Italy
                   Internet of Value: cryptocoins, stablecoins and Central Bank
                   Digital Currency (CBDC);
                   Blockchain for business: impact of Blockchain technologies and
                   tokenization on business ecosystems and processes
                   Decentralized web
                                                                                    https://charts.bitbo.io/price/
         https://www.osservatori.net/blockchain-web3/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-040-212.png (500x151), img-040-213.png (500x151), img-040-214.png (187x63), img-040-215.png (139x135), img-040-216.png (139x135), img-040-217.png (139x135), img-040-218.png (698x549)]*

## Page 41 — Stable Coins
         Stable Coins
    andrea.vitaletti@uniroma1.it
*[embedded images: img-041-219.png (500x151), img-041-220.png (500x151), img-041-221.png (1600x800)]*

## Page 42 — Central Bank Digital Currency (CBDC)
         Central Bank Digital Currency (CBDC)
         A Central Bank Digital Currency (CBDC) is a government-issued digital form of a country's fiat money,
         whereas a cryptocurrency is a decentralized digital asset secured by cryptography
            ●    Control: CBDCs are fully centralized and managed by a nation's central bank. Cryptocurrencies
                 operate on decentralized networks without a single authority or government control.
            ●    Legal Tender: CBDCs are official legal tender backed by the state. Most cryptocurrencies are not
                 recognized as legal tender by governments.
            ●    Stability: CBDC values remain stable because they match the local fiat currency. Cryptocurrencies
                 experience high price volatility driven by market demand.
            ●    Privacy: CBDCs offer selective privacy and require identity verification for compliance.
                 Cryptocurrencies offer varying levels of data privacy and pseudonymous transactions depending on
                 the network.
            ●    Technology: CBDCs often use centralized databases or permissioned ledgers controlled by
                 institutions. Cryptocurrencies rely on public, permissionless blockchains
    andrea.vitaletti@uniroma1.it
*[embedded images: img-042-222.png (500x151), img-042-223.png (500x151)]*

## Page 43 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Tech
    SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-043-224.png (500x151), img-043-225.png (500x151), img-043-226.png (2048x1024)]*

## Page 44 — https://inevitableeth.com/home/ethereum/evm/state-machine
    https://inevitableeth.com/home/ethereum/evm/state-machine
                                                                andrea.vitaletti@uniroma1.it
*[embedded images: img-044-227.png (500x151), img-044-228.png (500x151), img-044-229.png (1003x651)]*

## Page 45 — Smart Contracts
    Smart Contracts
        pragma solidity >=0.7.0 <0.9.0;                                   https://etherscan.io/contractsVeriﬁed
        /**
         * @title Storage
         * @dev Store & retrieve value in a variable
                                                                               ● Computer programs that
         */                                                                      may encode agreements,
        contract Storage {
                                                                                 policies, rules and penalties
              uint256 number;
                                                                                 that can not be arbitrarily
              /**
               * @dev Store value in variable                                    altered once agreed and
               * @param num value to store
               */
                                                                                 autonomously run on the
              function store(uint256 num) public {
                  number = num;
                                                                                 blockchain.
              }                                                                ● Transfer digital assets
              /**                                                                between parties
               * @dev Return value
               * @return value of 'number'
               */
              function retrieve() public view returns (uint256){                https://remix.ethereum.org/
                  return number;
              }                                           https://medium.com/remix-ide/simple-contract-with-remix-7285af713d99
        }
    andrea.vitaletti@uniroma1.it                                 https://docs.soliditylang.org/en/v0.5.3/solidity-by-example.html
*[embedded images: img-045-230.png (500x151), img-045-231.png (500x151), img-045-232.png (230x219)]*

## Page 46 — The "world computer" a P2P consensus-based state
    The "world computer" a P2P consensus-based state
    machine
                                   Source: gendal.me
    andrea.vitaletti@uniroma1.it
*[embedded images: img-046-233.png (500x151), img-046-234.png (500x151), img-046-235.png (1395x508), img-046-236.png (1395x508), img-046-237.png (399x146), img-046-238.png (254x50), img-046-239.png (862x303), img-046-240.png (862x303)]*

## Page 47 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Tech
    SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-047-241.png (500x151), img-047-242.png (500x151), img-047-243.png (2048x1024)]*

## Page 48 — From App to Dapp the "world computer": Web3
    From App to Dapp the "world computer": Web3
                                   https://www.preethikasireddy.com/post/the-architecture-of-a-web-3-0-application
    andrea.vitaletti@uniroma1.it
*[embedded images: img-048-244.png (500x151), img-048-245.png (500x151), img-048-246.png (750x868), img-048-247.png (1302x1476)]*

## Page 49 — The need for a specific component: oracles
        The need for a specific component: oracles
        Blockchain technologies are designed to be
        “deterministic” to achieve consensus
        If a smart contract requires accessing the
        measure of a smart meter, the value could differ
        from time to time...
        Oracles are components that allow a blockchain,
        or a smart contract, to get inputs from outside
        the blockchain. They inject data coming from
        outside the blockchain into regular blockchain
        transactions. In this way, they become part of the
        blockchain history and can be handled
        deterministically by all blockchain nodes.
    https://assets-global.website-ﬁles.com/5f6b7190899f41fb70882d08/6148588af8ce998ca21d8db8_Blockchain%20Oracle%20Problem.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-049-248.png (500x151), img-049-249.png (500x151), img-049-250.png (1660x1271)]*

## Page 50 — Can I prove what is in the chain is genuine (it is true)
    Can I prove what is in the chain is genuine (it is true)
            very simply …. no you cannot!
            but … remember when you cheat in the blockchain is there forever
            … your reputation is at risk
    andrea.vitaletti@uniroma1.it
*[embedded images: img-050-251.png (500x151), img-050-252.png (500x151)]*

## Page 51 — Personal Opinion
    Personal Opinion
            “I have no problem in dealing with assets that are created by trusted entities
            (i.e. centralised) provided that their management is fully decentralised”
    self sovereign identity is a good example
    andrea.vitaletti@uniroma1.it
*[embedded images: img-051-253.png (500x151), img-051-254.png (500x151), img-051-255.png (422x659), img-051-256.png (422x659)]*

## Page 52 — Personal Opinion
    Personal Opinion
            “Blockchain (public/permissionless)   is   undoubtedly   superior   when
            transparency is a requirement”
    andrea.vitaletti@uniroma1.it
*[embedded images: img-052-257.png (500x151), img-052-258.png (500x151), img-052-259.png (422x659), img-052-260.png (422x659)]*

## Page 53 — https://youtu.be/HzxKs-Jd0H4
                                   https://youtu.be/HzxKs-Jd0H4
    andrea.vitaletti@uniroma1.it
*[embedded images: img-053-261.png (500x151), img-053-262.png (500x151), img-053-263.png (480x360)]*
