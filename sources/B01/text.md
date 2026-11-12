## Slide 1 — Blockchain Introduction
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2 — Organization
- A2 15:00-17:00 Thursday
- A7 10:00-13:00 Friday
- In continuous evolution
- Based on what I do consider well done job … no need to reinvent the wheel
- Comments, suggestions, thoughts, feedback, missing references …. are very welcome
- https://classroom.google.com/c/MjMwODQyMTcwODBa?cjc=wkqxriz
- https://docs.google.com/spreadsheets/d/133Qh3MWUzqmJIC8TR29X4IZk3NVw0Y4_TRHuOa-x55o/edit?gid=2060682927#gid=2060682927
- https://andreavitaletti.github.io/BC/
*[images: s002_k1.png (163x158)]*

## Slide 3 — GOAL
- Achieve consensus on what is a blockchain, the main tech ingredients to implement it and describe its  evolution ;-)
- https://d1yhils6iwh5l5.cloudfront.net/charts/resized/76392/large/04.12.2019_consensus_cartoon.png
*[images: s003_k1.png (1200x675)]*

## Slide 4
- SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
*[images: s004_k1.png (2048x1024), s004_k2.png (980x980)]*

## Slide 5 — A transaction: the exchange (or agreement for an exchange) of an asset
- https://www.blockchain.com/explorer/transactions/btc/68e9a945414bc9b7a768be36ea1df992e08ffee5527a30c2b70d4474bfa8f9ec
- WHEN
- ASSET
- FROM
- (state A)
- TO
- (state B)
*[images: s005_k1.png (382x547)]*

## Slide 6 — Financial Assets: the evolution of Money
- source https://thumbs.dreamstime.com/b/evolution-money-concept-set-abstract-diagram-describing-years-particular-measure-was-used-vector-illustration-222996275.jpg
- 5000 B.C.
- Barter
- System
- 4000 B.C.
- Gold
- 7th Century B.C.
- Metal Coins
- 812 Paper Money
- 1928 Plastic Cards
- 1994 Electronic
- Money
- 2009 Crypto Currency
*[images: s006_k1.png (500x202), s006_k2.png (170x296), s006_k3.png (1600x1183), s006_k4.png (225x225)]*

## Slide 7
*[images: s007_k1.jpg (320x180)]*

## Slide 8
*[images: s008_k1.jpg (2048x2048)]*

## Slide 9 — Trust “individuals” … or servers ;-)
- BLACK
- BOX
- “humans in the loop”
*[images: s009_k1.png (1536x1024)]*

## Slide 10 — Consensus from the “society” … or a distributed protocol!
- WHITEBOX
- “algorithms”
- BOXX
*[images: s010_k1.png (871x581)]*

## Slide 11 — In the networking world
- source: https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf
- thanks to https://www.youtube.com/watch?v=CEatlMM0QrQ
- Paul Baran
- CENTRALIZED
- DECENTRALIZED
- DISTRIBUTED
*[images: s011_k1.png (775x159), s011_k2.png (749x256), s011_k3.png (801x247), s011_k4.png (189x190), s011_k5.png (300x150)]*

## Slide 12 — In governance
- Centralized
- Trust
- Decentralized
- Consensus
*[images: s012_k1.png (1536x1024), s012_k2.png (871x581)]*

## Slide 13 — Creation
- A distributed cryptographic protocol
- Money is “minted” (created) according to protocol rules
- Authenticity:
- digital signature
- Authenticity:
- bills: Physical watermarking
- digital: bank security systems
- Currency
- CryptoCurrency
- Credits: Alessandra Scafuro
*[images: s013_k1.png (249x131), s013_k2.png (117x120)]*

## Slide 14 — Payments
- Currency
- CryptoCurrency
*[images: s014_k1.png (316x476), s014_k2.png (455x471)]*

## Slide 15 — Correctness
- The protocol is open
- We have formal proofs
- Everyone can check every transaction on the table
- We trust the correctness of banks’ systems and gateways
- Auditing
- Currency
- CryptoCurrency

## Slide 16
- Account: public key PKa
- Payment: a signature on the amount PKa wants to sento to PKb
- UTXO and Account model
- Correctness: a payment is valid after it is added to the public ledger through a consensus protocol run by all nodes in the network

## Slide 17 — Privacy: Digital Currency
- Who sees the payments:
- The source bank
- The destination bank
- The gateways (e.g Visa)
*[images: s017_k1.png (316x476)]*

## Slide 18 — Privacy: Cryptocurrencies
- Who sees the payments:
- All
*[images: s018_k1.png (455x471), s018_k2.png (751x93)]*

## Slide 19
- SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-1_-Components-of-a-Payments-Network-Traditional-vs-Blockchain.jpg
*[images: s019_k1.png (1048x495)]*

## Slide 20 — Transaction
- SOURCE  https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/CanadianCheque.svg/1920px-CanadianCheque.svg.png
- FROM
- TO
- WHEN
- WHAT
- Andrea
- Maria
- Block
- 1 BTC
- An atomic event supported by the protocol
- Andrea → Maria 1 BTC
- State 1 → State 2 in the world computer

## Slide 21 — Atomic
- 10 coins
- ok
- 1
- 2
- 50 coins
- 20 coins
- 50 coins
- 20 coins
- ...
- 49
- 48
- 47
- 21
- 22
- 10 coins
*[images: s021_k1.png (220x230), s021_k2.png (220x230), s021_k3.png (1042x1042)]*

## Slide 22 — Ledger of transactions
- FROM
- TO
- WHEN
- WHAT
- A
- B
- a/b/c
- 10
- B
- C
- e/f/g
- 5
- B
- D
- e/f/g
- 7
- …
- …
- …
- …
*[images: s022_k1.png (512x512)]*

## Slide 23 — Ledger of transactions: WHERE
- FROM
- TO
- WHEN
- WHAT
- A
- B
- a/b/c
- 10
- B
- C
- e/f/g
- 5
- B
- D
- e/f/g
- 7
- …
- …
- …
- …
- intermediaries
- trust
- consensus
- disintermediation
- EASY
- DIFFICULT
*[images: s023_k1.png (179x119), s023_k2.png (266x190), s023_k3.png (775x159), s023_k4.png (801x247), s023_k5.png (1536x1024), s023_k6.png (871x581)]*

## Slide 24 — WHERE CENTRALIZED EASY
- WHERE
- CENTRALIZED
- EASY
*[images: s024_k1.png (775x159), s024_k2.png (512x512)]*

## Slide 25 — WHERE DISTRIBUTED
- WHERE
- DISTRIBUTED
*[images: s025_k1.png (801x247), s025_k2.png (512x512)]*

## Slide 26 — What is blockchain?
- A distributed ledger that can record transactions in an immutable,  verifiable and permanent way
- What transactions are recorded and in which order (CONSENSUS)?
- permissioned
- permissionless
- Who can read the transaction written in chain or make new proposals?
- private
- public
- DIFFICULT: from trust to consensus (i.e. decentralized governance)
- EASY

## Slide 27
- VS
*[images: s027_k1.png (260x280), s027_k2.png (225x225), s027_k3.png (281x180), s027_k4.png (179x119), s027_k6.png (1600x1600), s027_k7.png (1600x1600), s027_k11.png (775x159), s027_k12.png (801x247)]*

## Slide 28
- VS
- (Individuals)
- TRUST
- CONSENSUS
- (Society)
*[images: s028_k1.png (260x280), s028_k2.png (179x119), s028_k4.png (1600x1600), s028_k5.png (1600x1600), s028_k9.png (775x159), s028_k10.png (801x247)]*

## Slide 29 — SIMPLE EXPERIMENT: what do you observe?
- Yahoo.co.jp
- nslookup Yahoo.co.jp → 183.79.135.206
- curl http://api.geoiplookup.net/?query=183.79.135.206
- ping 183.79.135.206 -c 20
- Do the same with www.uniroma1.it
*Notes:* delay

## Slide 30 — DELAY or MISS or …
- DELAY
- or MISS
- or …
- INFORMATION
- ASYMMETRY
- CONSENSUS
*[images: s030_k1.png (300x168), s030_k2.png (317x159), s030_k3.png (317x159)]*

## Slide 31 — Order of events
- two inconciliable events (→ vs → )
*[images: s031_k1.png (260x280), s031_k2.png (1600x1600), s031_k3.png (1600x1600)]*

## Slide 32 — Order the events
- Source: https://marmelab.com/
- If two inconciliable events (→ vs → ) happens
- only the first “recorded” (→)is considered legitimate
- →
- →
- Finality: a transaction, once added to the chain, is irreversible and can no longer be altered or reversed
- : deterministic vs probabilistic
*[images: s032_k1.png (260x280), s032_k2.png (1600x1600), s032_k3.png (1600x1600), s032_k5.png (1122x408)]*

## Slide 33 — Transaction
- SOURCE  https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/CanadianCheque.svg/1920px-CanadianCheque.svg.png
- FROM
- TO
- WHEN
- WHAT
- Andrea
- Maria
- Block
- 1 BTC
- time
*[images: s033_k1.png (950x400)]*

## Slide 34 — Ipse dixit
- https://images.prismic.io/algorandcom/5e93c30105076be6c3439f67cc74064ac13765a1_founder-silvio.jpg?auto=compress%2Cformat
*[images: s034_k1.png (791x203), s034_k2.png (500x369)]*

## Slide 35
- How to select what blocks are recorded in the blockchain and what is their order?The problem of consensus

## Slide 36
- A Blockchain Validator performs validation by verifying that transactions are legal (e.g. you have enough coins). ← it simply checks the information is consistent with the protocol (layer 1), not whether it is genuine with respect to other contexts
- Consensus involves determining the ordering of events in the blockchain — and coming to agreement on that order.
- Essentially, Consensus involves agreeing on the ordering of validated transactions → fair selection of blocks ← possible attack
- https://businessandleaders.it/2019/02/27/blockchain-validation-vs-consensus/

## Slide 37 — How does a transaction get into the blockchain
- CONSENSUS
- Different nodes might have different views
*[images: s037_k1.png (850x424)]*

## Slide 38 — How to achieve consensus
- Algorithms  vs (for) Humans
*[images: s038_k1.png (1024x1024)]*

## Slide 39
- source: https://images.squarespace-cdn.com/content/v1/57cafc06893fc06c8c430b02/1477820612716-DK2V3UR1C2BPKJG49Z9L/image-asset.png?format=1000w
*[images: s039_k1.png (2048x843)]*

## Slide 40 — Blockchain Trilemma
*[images: s040_k1.png (1400x866), s040_k2.png (960x686)]*

## Slide 41
- SOURCE https://cdn.howmuch.net/articles/crypto-transactions-compared-ce3b.jpg
*[images: s041_k1.png (1600x1043)]*

## Slide 42 — Technologies of a Blockchain
- Asymmetric Encryption
- Hash Functions
- Merkle Trees
- Key-value Databases
- P2P communication protocols
- Consensus
*[images: s042_k1.png (980x980), s042_k2.png (200x200), s042_k3.png (200x200), s042_k4.png (512x512), s042_k5.png (980x980), s042_k6.png (512x512)]*

## Slide 43
- https://img.phemex.com/wp-content/uploads/2021/11/01103851/the-properties-of-distributed-ledger-technology-.jpg
*[images: s043_k1.png (800x500)]*

## Slide 44 — Censorship Resistant
- https://news.bitcoin.com/deploying-censorship-resistance-to-uphold-decentralization/
*[images: s044_k1.png (1600x1600)]*

## Slide 45 — DB vs Blockchain
- CRUD → CRAB
*[images: s045_k1.png (722x322)]*

## Slide 46 — Privacy and Blockchain
*[images: s046_k1.png (825x596)]*

## Slide 47 — A rich, but in many case unmet narrative
- https://www.intechopen.com/media/chapter/72069/media/F1.png
*[images: s047_k1.png (746x515)]*

## Slide 48
- Do WeneedBlockchain?
- (Wüst & Gervais)
- https://eprint.iacr.org/2017/375.pdf
*[images: s048_k1.png (1237x809)]*

## Slide 49 — Current situation … at least in Italy
- Internet of Value: cryptocoins, stablecoins and  Central Bank Digital Currency (CBDC);
- Blockchain for business: impact of Blockchain technologies and tokenization on business ecosystems and processes
- Decentralized web
- https://www.osservatori.net/blockchain-web3/
- https://charts.bitbo.io/price/
*[images: s049_k1.png (187x63), s049_k2.png (139x135), s049_k3.png (139x135), s049_k4.png (139x135), s049_k5.png (958x707)]*

## Slide 50
- SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
*[images: s050_k1.png (2048x1024)]*

## Slide 51
- https://inevitableeth.com/home/ethereum/evm/state-machine
*[images: s051_k1.png (1003x651)]*

## Slide 52 — Smart Contracts
- Computer programs that may encode agreements, policies, rules and penalties that can not be arbitrarily altered once agreed and autonomously run on the blockchain.
- Transfer digital assets between parties
- pragma solidity >=0.7.0 <0.9.0;
- /**
- * @title Storage
- * @dev Store & retrieve value in a variable
- */
- contract Storage {
- uint256 number;
- /**
- * @dev Store value in variable
- * @param num value to store
- */
- function store(uint256 num) public {
- number = num;
- }
- /**
- * @dev Return value
- * @return value of 'number'
- */
- function retrieve() public view returns (uint256){
- return number;
- }
- }
- https://remix.ethereum.org/
- https://medium.com/remix-ide/simple-contract-with-remix-7285af713d99
- https://docs.soliditylang.org/en/v0.5.3/solidity-by-example.html
- https://etherscan.io/contractsVerified
*[images: s052_k1.png (230x219)]*

## Slide 53 — The "world computer" a P2P consensus-based state machine
- Source: gendal.me
*[images: s053_k1.png (1395x508), s053_k2.png (399x146), s053_k3.png (254x50), s053_k4.png (862x303)]*

## Slide 54
- SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
*[images: s054_k1.png (2048x1024)]*

## Slide 55 — From App to Dapp the "world computer":  Web3
- https://www.preethikasireddy.com/post/the-architecture-of-a-web-3-0-application
*[images: s055_k1.png (750x868), s055_k2.png (1302x1476)]*

## Slide 56 — The need for a specific component: oracles
- Blockchain technologies are designed to be “deterministic” to achieve consensus
- If a smart contract requires accessing the measure of a smart meter, the value could differ from time to time...
- Oracles are components that allow a blockchain, or a smart contract, to get inputs from outside the blockchain. They inject data coming from outside the blockchain into regular blockchain transactions. In this way, they become part of the blockchain history and can be handled deterministically by all blockchain nodes.
- https://assets-global.website-files.com/5f6b7190899f41fb70882d08/6148588af8ce998ca21d8db8_Blockchain%20Oracle%20Problem.jpg
*[images: s056_k1.png (1660x1271)]*

## Slide 57 — Can I prove what is in the chain is genuine (it is true)
- very simply …. no you cannot!
- but … remember when you cheat in the blockchain is there forever … your reputation is at risk

## Slide 58 — Personal Opinion
- “I have no problem in dealing with assets that are created by trusted entities (i.e. centralised) provided that their management is fully decentralised”
- self sovereign identity is a good example
*[images: s058_k1.png (422x659)]*

## Slide 59 — Personal Opinion
- “Blockchain (public/permissionless)  is undoubtedly superior when transparency is a requirement”
*[images: s059_k1.png (422x659)]*

## Slide 60
- https://www.youtubeeducation.com/watch?v=HzxKs-Jd0H4
*[images: s060_k1.jpg (480x360)]*
