## Page 1 — Blockchain Tech Ingredients
          Blockchain Tech Ingredients
                                         Andrea Vitaletti
                                   vitaletti@diag.uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-001-000.png (500x151), img-001-001.png (500x151)]*

## Page 2 — Transaction
    Transaction
           An atomic event supported by the protocol
                                   WHEN
         FROM                                     TO
                                   WHAT
                                                       https://www.blockchain.com/explorer/transactions/btc/5bcc7441ca7f52b39e1a0b2b6b70e6f0847844d671a4faddf94a93b330a02053
    andrea.vitaletti@uniroma1.it
*[embedded images: img-002-002.png (500x151), img-002-003.png (500x151), img-002-004.png (1311x629)]*

## Page 3 — What is blockchain?
     What is blockchain?
                                                                                  atomic events supported
             DIFFICULT: from trust to consensus (i.e. decentralized governance)   by the protocol
          A distributed ledger that can record transactions in an
          immutable, verifiable and permanent way
                         EASY                                  MORE COMPLEX
          What transactions are recorded and in which order (CONSENSUS)?
          ❏ permissioned
          ❏ permissionless
          Who can read the transaction written in chain or make new proposals?
          ❏ private
          ❏ public
    andrea.vitaletti@uniroma1.it
*[embedded images: img-003-005.png (500x151), img-003-006.png (500x151)]*

## Page 4 — How does a transaction get into the blockchain
    How does a transaction get into the blockchain
                                      CONSENSUS
    andrea.vitaletti@uniroma1.it
*[embedded images: img-004-007.png (500x151), img-004-008.png (500x151), img-004-009.png (850x424)]*

## Page 5 — INFORMATION
                                               INFORMATION
             DELAY                             ASYMMETRY
             or MISS
             or …
                                   CONSENSUS
    andrea.vitaletti@uniroma1.it
*[embedded images: img-005-010.png (500x151), img-005-011.png (500x151), img-005-012.png (300x168), img-005-013.png (317x159), img-005-014.png (317x159)]*

## Page 6 — Technologies of a Blockchain
    Technologies of a Blockchain
                           Hash Functions
                                                   P2P communication
                                                   protocols
                           Asymmetric Encryption
                                                   Consensus
                            Merkle Trees
                            Key-value Databases
    andrea.vitaletti@uniroma1.it
*[embedded images: img-006-015.png (500x151), img-006-016.png (500x151), img-006-017.png (980x980), img-006-018.png (200x200), img-006-019.png (200x200), img-006-020.png (200x200), img-006-021.png (200x200), img-006-022.png (512x512), img-006-023.png (512x512), img-006-024.png (980x980), img-006-025.png (512x512), img-006-026.png (512x512)]*

## Page 7 — Assume consensus is given
    Assume consensus is given
                           Hash Functions
                                                   P2P communication
                                                   protocols
                           Asymmetric Encryption
                                                   Consensus: Zeus solves all the
                            Merkle Trees
                                                   complexity due to the distributed
                                                   nature of the blockchain and let
                                                   everybody knows immediately what
                                                   pending transactions are included
                                                   into the next block, namely we have
                            Key-value Databases    a free solution to consensus
    andrea.vitaletti@uniroma1.it
*[embedded images: img-007-027.png (500x151), img-007-028.png (500x151), img-007-029.png (980x980), img-007-030.png (200x200), img-007-031.png (200x200), img-007-032.png (200x200), img-007-033.png (200x200), img-007-034.png (512x512), img-007-035.png (512x512), img-007-036.png (980x980), img-007-037.png (512x512), img-007-038.png (512x512), img-007-039.png (250x380)]*

## Page 8 — Hash function
     Hash function
                                   k
            ●     H(x) = 0100…00011
            ●     Y = output space → |Y| = 2^k
            ●     P1. Fast to compute.
            ●     P2. Low probability of collision.
                    ○     H(x) = H(x’) w.l.p.
                    ○     To minimize collisions, a hash function must
                          distribute its output uniformly over the output space
                          Y → Random Oracle
                    ○     Birthday paradox: the probability that there will be at
                          least one collision among the m hashes of size k is
                          approximately 1 − exp(−m^2 * 2^−k).
                                           source https://www.researchgate.net/proﬁle/Michal-Turcanik/publication/310624366/ﬁgure/ﬁg1/AS:515735291797504@1499972283541/Hash-algorithm-III-HASH-FUNCTION.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-008-040.png (500x151), img-008-041.png (500x151), img-008-042.png (573x747), img-008-043.png (980x980)]*

## Page 9 — Cryptographic Hash function
     Cryptographic Hash function
           ●     P3. Difficult to invert.
           ●     Given a binary string x, it is easy to
                 compute y = H(x), but given an arbitrary y′,
                 it is difficult to find any x′ for which H(x′) = y′
                   ○     the only way to find x′ it is to exhaustively search
                         over all possible values
                   ○     Collision resistance: it is difficult to come up with
                         two values x ≠ x′ s.t. H(x) = H(x′).
                   ○     The output space of cryptographic hash functions
                         must be large, or else one could easily find a hash
                         collision by iterating over the output space →
                         Typically, they are 128-bit strings, 256-bit strings,
                         or longer.
           ●     Crypto hash functions approx a random
                 oracle, which generates an arbitrary
                 random k-bit string for any input with a                        source https://miro.medium.com/max/1400/1*gHVavC-9-0BIKOacMcz5Cg.png
                 uniform distribution.
            https://cryptotools.net/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-009-044.png (500x151), img-009-045.png (500x151), img-009-046.png (1356x913)]*

## Page 10 — Uses of cryptographic hashes
     Uses of cryptographic hashes
            ●     Chain of blocks
            ●     Commitment (e.g. bidding)
            ●     Hash pointers (e.g. IPFS)
            ●     Hash puzzles (e.g. preventing spam, PoW)
                    ○     The simplest form: first n bits of the hash are all zero
                    ○     Compute an hash every 10ns (1ns = 1e-9s)
            ●     Tamper-proof data structure (e.g. Merkle Trees)
            ●     Signature: Immutable, Authentic (Identity) and Verifiable Transactions
    andrea.vitaletti@uniroma1.it
*[embedded images: img-010-047.png (500x151), img-010-048.png (500x151)]*

## Page 11 — The structure of a Block
    The structure of a Block
      https://www.blockchain.com/explorer/blocks/btc/885646
      hash =
      00000000000000000001ced1d3f544d37600af6ab3b9d429ab525
      d3c5b15e234
      https://chainquery.com/bitcoin-cli/getblockheader
      hex =
      008007205df458a8cc7eab0983517b4be30dﬀedb08e6d8231f60
      0000000000000000000ad768f35fe479b49215bc8a7a57ef5833a
      0b8298c4d213dcacd2633416d0912e4212c167b18b0217861ce43   https://learnmeabitcoin.com/tools/#block-header-tool
      e
    andrea.vitaletti@uniroma1.it
*[embedded images: img-011-049.png (500x151), img-011-050.png (500x151), img-011-051.png (1105x688)]*

## Page 12 — Block header is sufficient to autonomously
    Block header is sufficient to autonomously
    check the blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-012-052.png (500x151), img-012-053.png (500x151), img-012-054.png (1224x868), img-012-055.png (1224x868)]*

## Page 13 — Chain of blocks: Immutable                                                      Pending Tr
    Chain of blocks: Immutable                                                      Pending Transactions
                                                                                                                        txB
    (i.e. events are ordered)                                                                       txE
                                                                                                              txG
                                                                      Confirmed Transactions
                                                                                         Block 21            Block 22
                                                                         Block 20          txD                 txL
                                                                                            txI                txH
                                                                                           txF
                         Previous Hash                     Previous Hash                    Previous Hash
                          Hash(header)                     Hash(header)                      Hash(header)
                                    Merkle Root ~ hash(data)     Merkle Root ~ hash(data)                 Merkle Root ~ hash(data)
                               data:                           data:                                data:
                                   txA                          txD
                                                                                                     txL
                                   txM                          txI
                                                                                                     txH
                                   txC                          txF
    andrea.vitaletti@uniroma1.it
*[embedded images: img-013-056.png (500x151), img-013-057.png (500x151), img-013-058.png (225x225)]*

## Page 14 — Time?
    Time?
                                   Block ordering is
                                   guaranteed by the
                                   hash-linked structure
                                   Block timestamps: when
                                   the miner claims to have
                                   created the block.
                                    ● Adjust difficulty
                                    ● Support time lock
                                    ● Timestamping
                                       Transactions
                                    ● Increase searching
                                       space
    andrea.vitaletti@uniroma1.it
*[embedded images: img-014-059.png (500x151), img-014-060.png (500x151), img-014-061.png (1105x688)]*

## Page 15 — NO TRUST: The only way I have to verify the
     NO TRUST: The only way I have to verify the
     integrity of the blockchain is to download the
     whole blockchain and check.
     I cannot demand this to anybody → otherwise
     TRUST
     However, once the check is done and I’m confident it
     is all ok, I can use ad-hoc data structures and tool to
     facilitate the computation
                    Remote Procedure Call                      https://bitcoin.org/en/full-node#special-cases
                https://bitcoin.org/en/full-node
    andrea.vitaletti@uniroma1.it
*[embedded images: img-015-062.png (500x151), img-015-063.png (500x151), img-015-064.png (811x895), img-015-065.png (200x200), img-015-066.png (200x200)]*

## Page 16 — RPC Calls
     RPC Calls
            ●     https://developer.bitcoin.org/reference/rpc/
            ●     https://chainquery.com/bitcoin-cli
    andrea.vitaletti@uniroma1.it
*[embedded images: img-016-067.png (500x151), img-016-068.png (500x151), img-016-069.png (1280x720)]*

## Page 17 — How to identify Transactions
     How to identify Transactions
           1.      https://www.blockchain.com/explorer/transactions/btc/f4184fc596403b9d638
                   783cf57adfe4c75c605f6356fbc91338530e9831e9e16
           2.      https://chainquery.com/bitcoin-cli/getrawtransaction
           3.      Double SHA-256 (Why Double SHA?)
           4.      Reverse Bytes
           WARNING: Segwit Transaction
            import hashlib
            # Convert the transaction hex to bytes
            transaction_bytes = bytes.fromhex(transaction_hex)
            # Compute the double SHA-256 hash of the transaction
            tx_hash =
            hashlib.sha256(hashlib.sha256(transaction_bytes).digest()).digest()
            # Reverse the hash to get the transaction ID
            txid = tx_hash[::-1].hex()
                                                                   https://learnmeabitcoin.com/technical/transaction/input/txid/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-017-070.png (500x151), img-017-071.png (500x151), img-017-072.png (320x320), img-017-073.png (320x320)]*

## Page 18 — Transaction Malleability
     Transaction Malleability
          Transaction malleability is an attack that lets a person change a Bitcoin
          transaction’s unique ID before confirmation on the Bitcoin network. This change
          makes it possible for the person to pretend that a transaction didn’t happen.
            ●     TXID depends on content
            ●     Malleability: change the transaction slightly so it still is a valid transaction
                  that correctly moves money as the original author intended and doesn’t
                  break the signatures either.
            ●     Malleability → TXID changes
    https://bitcoinwiki.org/wiki/transaction-malleability
    andrea.vitaletti@uniroma1.it
*[embedded images: img-018-074.png (500x151), img-018-075.png (500x151)]*

## Page 19 — HOW
     HOW
          TXID is calculated hashing the entire content of the transaction
          Signatures are created for each input and enable veriﬁability, but they ignore parts of the transaction. These parts are used for malleability
          During signing of an input the signatures of all inputs are removed because of the cryptographic truism that signatures can’t be part of the
          thing that is signed. In adding a signature in Bitcoin 2 things are added. First the amount of bytes that the signature takes, then the actual
          signature. Both of these pieces of information are removed for signing but used for creating the transaction ID. The trick here is that we can
          add some dummy data, or we can encode the length in different ways that mean the same thing. 120 bytes is the same thing as 0120
          bytes. But the latter is encoded differently. And thus creates a different transaction ID.
          While transactions are signed, the signature does not currently cover all the data in a transaction that is hashed to create the transaction
          hash. Thus, while uncommon, it is possible for a node on the network to change a transaction you send in such a way that the hash is
          invalidated. Note that this just changes the hash; the output of the transaction remains the same and the bitcoins will go to their intended
          recipient. However this does mean that, for instance, it is not safe to accept a chain of unconﬁrmed transactions under any circumstance
          because the later transactions will depend on the hashes of the previous transactions, and those hashes can be changed until they are
          conﬁrmed in a block.
    https://bitcoinwiki.org/wiki/transaction-malleability
    andrea.vitaletti@uniroma1.it
*[embedded images: img-019-076.png (500x151), img-019-077.png (500x151), img-019-078.png (843x274)]*

## Page 20 — Bitcoin's transaction throughput
     Bitcoin's transaction throughput
     Throughput:
       ●      the block time determines how often a new block is added to the chain,
       ●      the block size determines the amount of data that can be added with every block.
     BTC block size: 1MB
     Segregated Witness (SegWit): Bitcoin Improvement Proposal number BIP141
     Key Concept: SegWit moves the signature outside of the transaction data.
       ●      Segwit block structure moves the digital signature outside of the base transaction block. So
              if someone changes the signature on the transaction, it will not affect the transaction id.
              This, in effect, solves the transaction malleability issue.
       ●      It's minimizing the base transaction data in the block.
              Since the witness data takes up to 65% of the transaction size,
              moving it outside the base transaction block allows more
              transactions to fit inside a 1MB block.
     https://medium.com/coinmonks/segwit-depth-overview-719ca5af56c9
    andrea.vitaletti@uniroma1.it
*[embedded images: img-020-079.png (500x151), img-020-080.png (500x151), img-020-081.png (720x347)]*

## Page 21 — https://www.blockchain.com/explorer/search?search=f4184fc5964
                                         https://www.blockchain.com/explorer/search?search=f4184fc5964
                                         03b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16
                                   Bitcoin (BTC) is the original cryptocurrency created by Satoshi
                                   Nakamoto in 2009.
                                   Bitcoin Cash (BCH) was created in August 2017 via a hard fork of
                                   Bitcoin.
                                   The disagreement was primarily about scaling:
                                    ●   BTC: small blocks (~4MB) + SegWit (soft fork) + second-layer
                                        solutions
                                    ●   BCH: bigger blocks (32MB) to fit more transactions on-chain
                                    ●   UTXOs were duplicated on BTC and BCH at the fork
                                    ●   Spending on one chain does not affect the coins on the other.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-021-082.png (500x151), img-021-083.png (500x151), img-021-084.png (1167x2048), img-021-085.png (1167x2048), img-021-086.png (812x231)]*

## Page 22 — Digital Signature: sign a transaction
     Digital Signature: sign a transaction
                                                      Signer
                                                                                    Verifier
               Blockchain Addresses are essentially Public Keys
               source https://media.geeksforgeeks.org/wp-content/uploads/3-56.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-022-087.png (500x151), img-022-088.png (500x151), img-022-089.png (735x338), img-022-090.png (512x512), img-022-091.png (512x512)]*

## Page 23 — Do we need a Certification Authority?
                               Do we need a Certification Authority?
    andrea.vitaletti@uniroma1.it
*[embedded images: img-023-092.png (500x151), img-023-093.png (500x151)]*

## Page 24 — Pseudo-anonymity: multiple identities
    Pseudo-anonymity: multiple identities
    …. very easy
                                       https://lh3.googleusercontent.com/proxy/jcyASUWK1gRgCbRELerADk57cHSv5W249GsbZE3wD55LGNik6Llc6PFo1So-tzG
                                       mVaFRue1prcrLqcU4sqQBBsupEZXVC_AQk8007fPVnZI1bgNgyk_gDxYL5JQUTPSTf_4tL-kW6g
    andrea.vitaletti@uniroma1.it
*[embedded images: img-024-094.png (500x151), img-024-095.png (500x151), img-024-096.png (554x128), img-024-097.png (554x128), img-024-098.png (554x128), img-024-099.png (554x128), img-024-100.png (554x128), img-024-101.png (554x128), img-024-102.png (814x317), img-024-103.png (400x348), img-024-104.png (400x348)]*

## Page 25 — ●      Addresses are Public Keys
          ●      Addresses are Public Keys
          ●      Addresses in bitcoin transactions are public
          ●      The blockchain can be analyzed to link transactions to real people: i.e.
                 identities
          ●      A bitcoin address per se doesn't say anything about you, but your
                 transaction history does
          ●      Create new personal addresses is free
    andrea.vitaletti@uniroma1.it
*[embedded images: img-025-105.png (500x151), img-025-106.png (500x151)]*

## Page 26 — BUY                      XYS4&%           65ER”!
          BUY                      XYS4&%           65ER”!
                                            x BTC
    andrea.vitaletti@uniroma1.it
*[embedded images: img-026-107.png (500x151), img-026-108.png (500x151), img-026-109.png (1500x1037), img-026-110.png (422x659), img-026-111.png (422x659)]*

## Page 27 — Bitcoin Transaction Graph Analysis                                      https://arxiv.org/
     Bitcoin Transaction Graph Analysis                                      https://arxiv.org/abs/1502.01657
                                   Further reading: Deanonymization and linkability of cryptocurrency transactions based on network analysis
    andrea.vitaletti@uniroma1.it
*[embedded images: img-027-112.png (500x151), img-027-113.png (500x151), img-027-114.png (809x309), img-027-115.png (619x285), img-027-116.png (815x326)]*

## Page 28 — Signature is fundamental
     Signature is fundamental
                                   Identity
                                   Immutable
                                   Verifiable
    andrea.vitaletti@uniroma1.it
*[embedded images: img-028-117.png (500x151), img-028-118.png (500x151), img-028-119.png (512x512), img-028-120.png (512x512)]*

## Page 29 — How do you get tokens?
     How do you get tokens?
           1.     Transactions from others
           2.     Mining → Block Reward
           3.     Fee
           4.     Buy
    andrea.vitaletti@uniroma1.it
*[embedded images: img-029-121.png (500x151), img-029-122.png (500x151), img-029-123.png (366x728)]*

## Page 30 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-030-124.png (500x151), img-030-125.png (500x151), img-030-126.png (850x636), img-030-127.png (366x728)]*

## Page 31 — Unspent Transaction
    Unspent Transaction
                                                           PAYER                               PAYEE
    Output (UTXO)
                                                                   electronic coin
                                                                     ●   Inputs: References to previous UTXOs
                                                                         being spent in the current transaction. Each
                                                                         input points to an earlier transaction and
                                                                         includes a digital signature to prove
                                                                         ownership.
                                                                     ●   Outputs: These deﬁne the new UTXOs
                                                                         created by the transaction. Each output
                                                                         speciﬁes an amount of Bitcoin and a
                                                                         destination address, which will hold the
                                                                         new UTXO.
    source: https://river.com/learn/bitcoins-utxo-model/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-031-128.png (500x151), img-031-129.png (500x151), img-031-130.png (2048x1623), img-031-131.png (2048x1623)]*

## Page 32 — Example: Alice pays to Bob 0.6BTC and
     Example: Alice pays to Bob 0.6BTC and
     gets back the rest                    Signature = Sign(msg, SKUser)
                                                                                  Verify(msg, Signature , PKUser) == True
       unlock: PKX "I provide a valid signature from
                                                                                    ● “The signature was made by someone who
       PKUser’s public key hash"                                                         knows the private key SKUser
                                                                                         corresponding to the public key PKUser”
                                                                                    ●    SKUser is never revealed, only the
                                                                    OUT                  signature.
                                   IN
                                   value: 1BTC                      value: 1BTC
               Alice                                 Transaction    lock: PKBob       BoB
                                   unlock: PKAlice
               UTXO#1: 1BTC                          UTXO#1: 1BTC                     UTXO#1: 0.6BTC
               UTXO#2: 0.4BTC
                                   OUT                                  lock: "Only spendable by whoever can provide
                                   value: 0.4BTC                        a valid signature from PKUser’s public key
                                   lock: PKAlice                        hash"
    andrea.vitaletti@uniroma1.it
*[embedded images: img-032-132.png (500x151), img-032-133.png (500x151)]*

## Page 33 — PAYER                                 PAYEE
                                              PAYER                                 PAYEE
                                                      electronic coin
                                                                        To spend or unlock a Bitcoin UTXO:
                                                                         1.   Create a transaction: Include the UTXO as an input.
                                                                         2.   Specify the recipient's address and the amount to send.
                                                                         3.   Sign the transaction with the private key corresponding
                                                                              to the input UTXO (unlock)
                                                                         4.   Broadcast the transaction to the Bitcoin network.
    source: https://bitcoin.org/bitcoin.pdf
    andrea.vitaletti@uniroma1.it
*[embedded images: img-033-134.png (500x151), img-033-135.png (500x151), img-033-136.png (850x486)]*

## Page 34 — Transactions are chained                                                  If you think of 
     Transactions are chained                                                  If you think of bitcoins as being
                                                                               part of one big graph of
                                                                               transactions, the UTXOs are at
                                                                               the ends of it.
                                                                                                   fees?
                                                                                                     10K
      https://developer.bitcoin.org/devguide/block_chain.html?highlight=utxo
                                                                                         https://learnmeabitcoin.com/technical/transaction/ut
                                                                                         xo/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-034-137.png (500x151), img-034-138.png (500x151), img-034-139.png (1281x1004), img-034-140.png (619x285)]*

## Page 35 — UTXO vs Account
      UTXO vs Account
    https://developpaper.com/deep-dissection-of-bitcoin-and-ethernet-and-comparison-of-utxo-and-acount-models/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-035-141.png (500x151), img-035-142.png (500x151), img-035-143.png (657x317), img-035-144.png (625x293), img-035-145.png (225x225), img-035-146.png (259x194)]*

## Page 36 — UTXO benefits
    UTXO benefits
        1. Better Parallelization and Concurrency        3. Some Privacy and Anonymity (Relatively)
          ●     UTXO model has independent outputs.      4. Inherent Double-Spend Protection
          ●     Transactions that spend different
                UTXOs can be validated and executed       ●   Each UTXO can only be spent once, by
                in parallel, because there's no global        definition. Once it’s referenced as an input in a
                state that might change underneath.           transaction, it's consumed forever.
                                                          ●   Prevents double-spending without needing
        2. Simpler Verification and Stateless                 complex locks or mutexes.
        Validation
          ●     Each transaction self-contains
                everything needed to validate it
          ●     Nodes don’t need to keep the whole
                "account state" or worry about race
                conditions, just whether a given UTXO         The UTXO model makes it more challenging to
                has been spent                                implement complex smart contracts compared to
                                                              account-based systems.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-036-147.png (500x151), img-036-148.png (500x151)]*

## Page 37 — The role of the wallet
     The role of the wallet
          In the UTXO model, your balance isn’t conveniently stored in one place; it’s scattered. You need
          to scan the blockchain for all transactions linked to your address, pick out the unspent outputs,
          and calculate their total.
          Unlike the Account Model, where balances are part of the blockchain state and can be easily
          queried via RPC, UTXOs require extra work.
          Most UTXO-based wallets handle this complexity off-chain. They use indexing solutions that
          monitor the blockchain, track relevant transactions, and maintain a local database of your
          unspent outputs.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-037-149.png (500x151), img-037-150.png (500x151)]*

## Page 38 — Type of nodes: Validator
      Type of nodes: Validator
                ●       A Blockchain Validator performs validation by verifying that transactions are
                        legal (not malicious, double spends etc).
                ●       Every Bitcoin node is a validator: Its job is to verify, store, and relay
                        transactions and blocks against Bitcoin's consensus rules
    https://businessandleaders.it/2019/02/27/blockchain-validation-vs-consensus/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-038-151.png (500x151), img-038-152.png (500x151), img-038-153.png (850x424)]*

## Page 39 — BITCOIN transaction validation rules
     BITCOIN transaction validation rules
            ●    The transaction’s syntax and data structure must be
                                                                             ●   For each input, look in the main branch and the transaction
                 correct.                                                        pool to find the referenced output transaction. If the output
            ●    Neither lists of inputs or outputs are empty.                   transaction is missing for any input, this will be an orphan
            ●    The transaction size in bytes is less than                      transaction. Add to the orphan transactions pool, if a
                 MAX_BLOCK_SIZE.                                                 matching transaction is not already in the pool.
            ●    Each output value, as well as the total, must be within     ●   For each input, if the referenced output transaction is a
                 the allowed range of values (less than 21m coins, more          coinbase output, it must have at least
                                                                                 COINBASE_MATURITY (100) confirmations.
                 than 0).
                                                                             ●   For each input, the referenced output must exist and
            ●    None of the inputs have hash=0, N=–1 (coinbase                  cannot already be spent.
                 transactions should not be re‐layed).                       ●   Using the referenced output transactions to get input
            ●    nLockTime is less than or equal to INT_MAX.                     values, check that each input value, as well as the sum,
            ●    The transaction size in bytes is greater than or equal to       are in the allowed range of values (less than 21m coins,
                 100.                                                            more than 0).
            ●    The number of signature operations contained in the         ●   Reject if the sum of input values is less than sum of
                                                                                 output values.
                 transaction is less than the signature operation limit.
                                                                             ●   Reject if transaction fee would be too low to get into an
            ●    The unlocking script (scriptSig) can only push numbers          empty block.
                 on the stack, and the locking script (scriptPubkey) must    ●   The unlocking scripts for each input must validate against
                 match isStandard forms (this rejects “non‐standard”             the corresponding output locking scripts.
                 transactions).
            ●    A matching transaction in the pool, or in a block in the
                 main branch, must exist.
            ●    For each input, if the referenced output exists in any
                 other transaction in the pool, the transaction must
                 be rejected.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-039-154.png (500x151), img-039-155.png (500x151)]*

## Page 40 — Type of nodes: Miners participate to poW consensus
     Type of nodes: Miners participate to poW consensus
       ● Consensus involves determining and agreeing on the ordering of
         validated transactions.
         a. fair selection of blocks ← possible attack
       ● But miners “hear” about different transactions at different times. Each
         miner is building his own block of valid transactions. His block
         may be completely different from the rest of the miners in the network.
        ●    If a Block (of valid
             transactions) fails to
             achieve consensus by
             the network, work on a
             new block and try again.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-040-156.png (500x151), img-040-157.png (500x151), img-040-158.png (850x424)]*

## Page 41 — Type of nodes
    Type of nodes
             ●     FULL NODE: verifies and relays the transactions and the blocks to the network. To check the
                   validity of pending transactions, it has to independently validate the complete copy of the
                   blockchain (NO TRUST).
             ●     LIGHT NODE: connects to full nodes to interact with the blockchain. Namely, it uses full nodes
                   as intermediaries. It needs only the chain of the block headers to operate. It can ask
                   selected content of block bodies (i.e., the transactions) to full nodes when needed. Light nodes
                   do no need to trust a specific full node, since full nodes provide the required information
                   equipped with Merkle proofs. The amount of resources and storage needed is several orders
                   of magnitude lower than that of a full node, while achieving a very high level of security.
             ●     CLIENT NODE: relays on 3rd-party (trust)hosted nodes providing API to access blockchain
                   services (e.g., Infura). These clients connect to a remote node and completely trust its responses
                   in a non-cryptographically-proven manner.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-041-159.png (500x151), img-041-160.png (500x151)]*

## Page 42 — How to prove a transaction is in a block efficiently?
    How to prove a transaction is in a block efficiently?
                                   Previous Hash                  Previous Hash                        Previous Hash
                                    Hash(header)                      Hash(header)                     Hash(header)
                                          Merkle Root ~ hash(data)          Merkle Root ~ hash(data)         Merkle Root ~ hash(data)
                                        data:                            data:                             data:
                                         txA                              txD
                                         txM                              txI
                                                                                                            txL                    FULL NODE
                                                                                                            txH
                                         txC                              txF
                                                                                   Merkle proof txI is
                                               Is txI in the block?
                                                                                   in the block
                                   Previous Hash                 Previous Hash                     Previous Hash
                                                                                                                                    LIGHT NODE
                                   Hash(header)                   Hash(header)                     Hash(header)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-042-161.png (500x151), img-042-162.png (500x151)]*

## Page 43 — Merkle Tree
    Merkle Tree
    source https://www.researchgate.net/publication/334291891/ﬁgure/ﬁg4/AS:778457525022720@1562610145642/The-architecture-of-Merkle-tree-in-the-blockchain.ppm
    andrea.vitaletti@uniroma1.it
*[embedded images: img-043-163.png (500x151), img-043-164.png (500x151), img-043-165.png (850x463)]*

## Page 44 — source: https://nakamoto.com/merkle-trees/
                                   source: https://nakamoto.com/merkle-trees/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-044-166.png (500x151), img-044-167.png (500x151), img-044-168.png (1080x810)]*

## Page 45 — Merkle Tree: An efficient data structure
    Merkle Tree: An efficient data structure
                                                                   ●   Merkle Tree root in-chain
                                                                        ○ known to everybody
                                                                        ○ immutable
                                                                   ●   Merkle Proof:
                                                                        ○ Goal: 9Dog is in the block and unmodiﬁed
                                                                        ○ Proof:
                                                                               ■ Hash(9Dog) → 64
                                                                               ■ root hash → 6c0a
                                                                               ■ veriﬁcation path: 1FXq: 18, ec20 ,
                                                                                    8f74
                                                                   hash list proof:
                                                                    ● n ← all the lis
                                                                   merkle tree proof:
                                                                    ● log2(n)
    source https://www.programmersought.com/article/33733422604/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-045-169.png (500x151), img-045-170.png (500x151), img-045-171.png (720x455)]*

## Page 46 — https://learnmeabitcoin.com/technical/block/merkle-root/
     https://learnmeabitcoin.com/technical/block/merkle-root/
            ●     https://www.blockchain.com/explorer/blocks/btc/000000000003ba27aa200b1cecaad478d
                  2b00432346c3f1f3986da1afd33e506
            ●     merkle_root =
                  f3e94742aca4b5ef85488dc37c06c3282295ffec960994b2c0d5ac2a25a95766
            ●     tx_id = [
                  '8c14f0db3df150123e6f3dbbf30f8b955a8249b62ac1d1ff16284aefa3d06d87',
                  'fff2525b8931402dd09222c50775608f75787bd2b87e56995a7bdd30f79702c4',
                  '6359f0868171b1d194cbee1af2f16ea598ae8fad666d9b012c8ed2b79a236ec4',
                  'e9a66845e05d5abc0ad04ec80f774a7e585c6e8db975962d069a522137b80c1d']
    andrea.vitaletti@uniroma1.it
*[embedded images: img-046-172.png (500x151), img-046-173.png (500x151), img-046-174.png (488x157), img-046-175.png (320x320), img-046-176.png (320x320)]*

## Page 47 — Compute Merkle Root
     Compute Merkle Root
                                   andreavitaletti/gist:84037771374fc0a05eaab2a002d0f3ac
    andrea.vitaletti@uniroma1.it
*[embedded images: img-047-177.png (500x151), img-047-178.png (500x151), img-047-179.png (488x157), img-047-180.png (320x320), img-047-181.png (320x320), img-047-182.png (310x163)]*

## Page 48 — Proof a transaction is in the block
     Proof a transaction is in the block
      A=tx_list[0]
      # proof that A belongs to the transactions tx_list in the block
      CD = double_sha256(reverse_bytes(C)+reverse_bytes(D))
      B=tx_list[1]
      Merkle_root = 'f3e94742aca4b5ef85488dc37c06c3282295ffec960994b2c0d5ac2a25a95766'
      # Verify
      AB = double_sha256(reverse_bytes(A)+reverse_bytes(B))
      print(Merkle_root == reverse_bytes(double_sha256(AB+CD)))
    andrea.vitaletti@uniroma1.it
*[embedded images: img-048-183.png (500x151), img-048-184.png (500x151), img-048-185.png (488x157), img-048-186.png (320x320), img-048-187.png (320x320)]*

## Page 49 — Bandwidth
    Bandwidth
                                                                                                   https://learnmeabitcoin.com/technical/block/merkle-root/
                                                                                                 Whilst merkle roots take a little more effort to construct in the
                                                                                                 first place, they save on bandwidth when it comes to
                                                                                                 verification later on. For example, if we compare the amount
                                                                                                 of data you would need to download to verify that a
                                                                                                 transaction exists in the block 562943:
                                                                                                   ●    Without a merkle root. We would need to download
                                                                                                        75,232 bytes (2,351 x 32 byte TXIDs) of data
                                                                                                   ●    With a merkle root. We only need to download 384
                                                                                                        bytes (12 x 32 byte branches along the path of the
                                                                                                        merkle tree) to recreate the merkle root hash
        https://danielmiessler.com/images/big-o-chart-tutorial-bazar-aymptotic-notations-1.png
    andrea.vitaletti@uniroma1.it
*[embedded images: img-049-188.png (500x151), img-049-189.png (500x151), img-049-190.png (650x408), img-049-191.png (846x533)]*

## Page 50 — In summary, Merkle trees allows
    In summary, Merkle trees allows
             ●     Efficiently verify the presence of a transaction in a block
             ●     Efficiently verify the integrity of a block (e.g. a transaction integrity)
             ●     Limit the memory to use Bitcoin to support light clients (e.g. mobile devices)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-050-192.png (500x151), img-050-193.png (500x151)]*

## Page 51 — Resources
            Resources
            https://learnmeabitcoin.com/
            https://github.com/miguelmota/merkletreejs
            https://github.com/miguelmota/merkletreejs-solidity
            https://courses.grainger.illinois.edu/ece598pv/sp2021/lectureslides2021/ECE_598_PV_course_notes2.pdf
            https://andersbrownworth.com/blockchain/
        ●
    andrea.vitaletti@uniroma1.it
*[embedded images: img-051-194.png (500x151), img-051-195.png (500x151), img-051-196.png (1591x818)]*

## Page 52 — SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-1_-Compone
    SOURCE https://www.paymentscardsandmobile.com/wp-content/uploads/2016/03/Figure-1_-Components-of-a-Payments-Network-Traditional-vs-Blockchain.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-052-197.png (500x151), img-052-198.png (500x151), img-052-199.png (1048x495)]*

## Page 53 — Central Bank Digital Currency (CBDC)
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
*[embedded images: img-053-200.png (500x151), img-053-201.png (500x151)]*

## Page 54 — CryptoCurrency   Currency
                                                 CryptoCurrency   Currency
    Creation
         A distributed cryptographic protocol
         Money is “minted” (created) according to protocol             Authenticity:
         rules
                                                                             -   bills: Physical watermarking
         Authenticity:                                                       -   digital: bank security systems
            -    digital signature
    Credits: Alessandra Scafuro
    andrea.vitaletti@uniroma1.it
*[embedded images: img-054-202.png (500x151), img-054-203.png (500x151), img-054-204.png (249x131), img-054-205.png (117x120)]*

## Page 55 — CryptoCurrency   Currency
                                   CryptoCurrency   Currency
     Payments
    andrea.vitaletti@uniroma1.it
*[embedded images: img-055-206.png (500x151), img-055-207.png (500x151), img-055-208.png (316x476), img-055-209.png (455x471)]*

## Page 56 — CryptoCurrency   Currency
                                    CryptoCurrency   Currency
    Correctness
         The protocol is open                                   We trust the correctness of
                                                                banks’ systems and gateways
         We have formal proofs
                                                                Auditing
         Everyone can check every
         transaction on the table
    andrea.vitaletti@uniroma1.it
*[embedded images: img-056-210.png (500x151), img-056-211.png (500x151)]*

## Page 57 — Account: public key PKa
         Account: public key PKa
         Payment: a signature on the amount PKa wants to sento to PKb
            -    UTXO and Account model
         Correctness: a payment is valid after it is added to the public ledger through a
         consensus protocol run by all nodes in the network
    andrea.vitaletti@uniroma1.it
*[embedded images: img-057-212.png (500x151), img-057-213.png (500x151)]*

## Page 58 — Privacy: Digital Currency
         Privacy: Digital Currency
         Who sees the payments:
            -    The source bank
            -    The destination bank
            -    The gateways (e.g Visa)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-058-214.png (500x151), img-058-215.png (500x151), img-058-216.png (316x476)]*

## Page 59 — Privacy: Cryptocurrencies
         Privacy: Cryptocurrencies
         Who sees the payments:
            -    All
    andrea.vitaletti@uniroma1.it
*[embedded images: img-059-217.png (500x151), img-059-218.png (500x151), img-059-219.png (455x471), img-059-220.png (751x93)]*
