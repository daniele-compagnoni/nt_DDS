## Slide 1 — Blockchain Tech Ingredients
- Andrea Vitaletti

## Slide 2 — Transaction
- FROM
- TO
- WHEN
- WHAT
- An atomic event supported by the protocol
- https://www.blockchain.com/explorer/transactions/btc/5bcc7441ca7f52b39e1a0b2b6b70e6f0847844d671a4faddf94a93b330a02053
*[images: s002_k1.png (1311x629)]*

## Slide 3 — What is blockchain?
- A distributed ledger that can record transactions in an immutable,  verifiable and permanent way
- What transactions are recorded and in which order (CONSENSUS)?
- permissioned
- permissionless
- Who can read the transaction written in chain or make new proposals?
- private
- public
- DIFFICULT: from trust to consensus (i.e. decentralized governance)
- EASY
- atomic events supported by the protocol

## Slide 4 — How does a transaction get into the blockchain
- CONSENSUS
*[images: s004_k1.png (850x424)]*

## Slide 5 — Technologies of a Blockchain
- Asymmetric Encryption
- Hash Functions
- Merkle Trees
- Key-value Databases
- P2P communication protocols
- Consensus
*[images: s005_k1.png (980x980), s005_k2.png (200x200), s005_k3.png (200x200), s005_k4.png (512x512), s005_k5.png (980x980), s005_k6.png (512x512)]*

## Slide 6 — Keep It Simple: first focus on the easy part
- ASSUMPTION:
- There is a deus-ex-machina that solves all the complexity due to the distributed nature of the blockchain and let everybody knows immediately what pending facts are included into the next block, namely we have a free solution to consensus
*[images: s006_k1.png (675x280)]*

## Slide 7 — Hash function
- H(x) = 0100…00011
- Y = output space → |Y| = 2^k
- P1. Fast to compute.
- P2. Low probability of collision.
  - H(x) = H(x’) w.l.p.
  - To minimize collisions, a hash function must distribute its output uniformly over the output space Y → Random Oracle
  - Birthday paradox: the probability that there will be at least one collision among the m hashes of size k  is approximately  1 − exp(−m^2 * 2^−k).
- k
- source https://www.researchgate.net/profile/Michal-Turcanik/publication/310624366/figure/fig1/AS:515735291797504@1499972283541/Hash-algorithm-III-HASH-FUNCTION.png
*[images: s007_k1.png (573x747), s007_k2.png (980x980)]*

## Slide 8 — Cryptographic Hash function
- P3. Difficult to invert.
- Given a binary string x, it is easy to compute y = H(x), but given an arbitrary y′, it is difficult to find any x′ for which H(x′) = y′
  - the only way to find x′ it is to exhaustively search over all possible values
  - Collision resistance: it is difficult to come up with two values x ≠ x′ s.t. H(x) = H(x′).
  - The output space of cryptographic hash functions must be large, or else one could easily find a hash collision by iterating over the output space → Typically, they are 128-bit strings, 256-bit strings, or longer.
- Crypto hash functions approx a random oracle, which generates an arbitrary random k-bit string for any input with a uniform distribution.
- source https://miro.medium.com/max/1400/1*gHVavC-9-0BIKOacMcz5Cg.png
- https://cryptotools.net/
*[images: s008_k1.png (1356x913), s008_k2.png (225x225)]*

## Slide 9 — Uses of cryptographic hashes
- Chain of blocks
- Commitment (e.g. bidding)
- Hash pointers (e.g. IPFS)
- Hash puzzles (e.g. preventing spam, PoW)
  - The simplest form: first n bits of the hash are all zero
  - Compute an hash every 10ns (1ns = 1e-9s)
- Tamper-proof data structure (e.g. Merkle Trees)
- Signature: Immutable, Authentic (Identity) and Verifiable Transactions

## Slide 10 — Chain of blocks: Immutable (i.e. events are ordered)
- Data
- Hash(Data)
- Previous Hash
- Data
- Hash(Data)
- Previous Hash
- Data
- Hash(Data)
- Previous Hash
*[images: s010_k1.png (225x225), s010_k2.png (1122x408)]*

## Slide 11
- NO TRUST:  The only way I have to verify the integrity of the blockchain is to download the whole blockchain and check.
- I cannot demand this to anybody → otherwise TRUST
- However, once the check is done and I’m confident it is all ok, I can use ad-hoc data structures and tool to facilitate the computation
- https://bitcoin.org/en/full-node
- Remote
- Procedure
- Call
- https://bitcoin.org/en/full-node#special-cases
*[images: s011_k1.png (811x895), s011_k2.png (200x200)]*

## Slide 12 — RPC Calls
- https://developer.bitcoin.org/reference/rpc/
- https://chainquery.com/bitcoin-cli
*[images: s012_k1.png (1280x720)]*

## Slide 13 — How to identify Transactions
- https://www.blockchain.com/explorer/transactions/btc/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16
- https://chainquery.com/bitcoin-cli/getrawtransaction
- Double SHA-256 (Why Double SHA?)
- Reverse Bytes
- WARNING: Segwit Transaction
- import hashlib
- # Convert the transaction hex to bytes
- transaction_bytes = bytes.fromhex(transaction_hex)
- # Compute the double SHA-256 hash of the transaction
- tx_hash = hashlib.sha256(hashlib.sha256(transaction_bytes).digest()).digest()
- # Reverse the hash to get the transaction ID
- txid = tx_hash[::-1].hex()
- https://learnmeabitcoin.com/technical/transaction/input/txid/
*[images: s013_k1.png (320x320)]*

## Slide 14 — Transaction Malleability
- Transaction malleability is an attack that lets a person change a Bitcoin transaction’s unique ID before confirmation on the Bitcoin network. This change makes it possible for the person to pretend that a transaction didn’t happen.
- TXID depends on content
- Malleability: change the transaction slightly so it still is a valid transaction that correctly moves money as the original author intended and doesn’t break the signatures either.
- Malleability → TXID changes
- https://bitcoinwiki.org/wiki/transaction-malleability

## Slide 15 — HOW
- TXID is calculated hashing the entire content of the transaction
- Signatures are created for each input and enable verifiability, but they ignore parts of the transaction. These parts are used for malleability
- During signing of an input the signatures of all inputs are removed because of the cryptographic truism that signatures can’t be part of the thing that is signed. In adding a signature in Bitcoin 2 things are added. First the amount of bytes that the signature takes, then the actual signature. Both of these pieces of information are removed for signing but used for creating the transaction ID. The trick here is that we can add some dummy data, or we can encode the length in different ways that mean the same thing. 120 bytes is the same thing as 0120 bytes. But the latter is encoded differently. And thus creates a different transaction ID.
- While transactions are signed, the signature does not currently cover all the data in a transaction that is hashed to create the transaction hash. Thus, while uncommon, it is possible for a node on the network to change a transaction you send in such a way that the hash is invalidated. Note that this just changes the hash; the output of the transaction remains the same and the bitcoins will go to their intended recipient. However this does mean that, for instance, it is not safe to accept a chain of unconfirmed transactions under any circumstance because the later transactions will depend on the hashes of the previous transactions, and those hashes can be changed until they are confirmed in a block.
- https://bitcoinwiki.org/wiki/transaction-malleability
*[images: s015_k1.png (843x274)]*

## Slide 16 — Bitcoin's transaction throughput
- Throughput:
- the block time determines how often a new block is added to the chain,
- the block size determines the amount of data that can be added with every block.
- BTC block size: 1MB
- Segregated Witness (SegWit): Bitcoin Improvement Proposal number BIP141
- Key Concept: SegWit moves the signature outside of the transaction data.
- Segwit block structure moves the digital signature outside of the base transaction block. So if someone changes the signature on the transaction, it will not affect the transaction id. This, in effect, solves the transaction malleability issue.
- It's minimizing the base transaction data in the block. Since the witness data takes up to 65% of the transaction size, moving it outside the base transaction block allows more transactions to fit inside a 1MB block.
- https://medium.com/coinmonks/segwit-depth-overview-719ca5af56c9
*[images: s016_k1.png (720x347)]*

## Slide 17
- Bitcoin (BTC) is the original cryptocurrency created by Satoshi Nakamoto in 2009.Bitcoin Cash (BCH) was created in August 2017 via a hard fork of Bitcoin.The disagreement was primarily about scaling:
- BTC:  small blocks (~4MB) + SegWit (soft fork) + second-layer solutions
- BCH: bigger blocks (32MB) to fit more transactions on-chain
- UTXOs were duplicated on BTC and BCH at the fork
- Spending on one chain does not affect the coins on the other.
- https://www.blockchain.com/explorer/search?search=f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16
*[images: s017_k1.png (1167x2048), s017_k2.png (812x231)]*

## Slide 18 — The structure of a Block
- https://www.blockchain.com/explorer/blocks/btc/885646
- hash = 00000000000000000001ced1d3f544d37600af6ab3b9d429ab525d3c5b15e234
- https://chainquery.com/bitcoin-cli/getblockheader
- hex = 008007205df458a8cc7eab0983517b4be30dffedb08e6d8231f600000000000000000000ad768f35fe479b49215bc8a7a57ef5833a0b8298c4d213dcacd2633416d0912e4212c167b18b0217861ce43e
- https://learnmeabitcoin.com/tools/#block-header-tool
*[images: s018_k1.png (1105x688)]*

## Slide 19 — Digital Signature: sign a transaction
- source https://media.geeksforgeeks.org/wp-content/uploads/3-56.png
- Signer
- Verifier
- Blockchain Addresses are essentially Public Keys
*[images: s019_k1.png (735x338), s019_k2.png (512x512)]*

## Slide 20 — Do we need a Certification Authority?

## Slide 21 — Pseudo-anonymity: multiple identities …. very easy
- https://lh3.googleusercontent.com/proxy/jcyASUWK1gRgCbRELerADk57cHSv5W249GsbZE3wD55LGNik6Llc6PFo1So-tzGmVaFRue1prcrLqcU4sqQBBsupEZXVC_AQk8007fPVnZI1bgNgyk_gDxYL5JQUTPSTf_4tL-kW6g
*[images: s021_k1.png (554x128), s021_k2.png (554x128), s021_k3.png (554x128), s021_k4.png (814x317), s021_k5.png (400x348)]*

## Slide 22
- Addresses are Public Keys
- Addresses in bitcoin transactions are public
- The blockchain can be analyzed to link transactions to real people: i.e. identities
- A bitcoin address per se doesn't say anything about you, but your transaction history does
- Create new personal addresses is free

## Slide 23
- XYS4&%
- x BTC
- 65ER”!
- BUY
- OWNERSHIP
*[images: s023_k1.png (1500x1037), s023_k2.png (422x659)]*

## Slide 24 — Bitcoin Transaction Graph Analysis
- https://arxiv.org/abs/1502.01657
- Further reading: Deanonymization and linkability of cryptocurrency transactions based on network analysis
*[images: s024_k1.png (809x309), s024_k2.png (619x285), s024_k3.png (815x326)]*

## Slide 25 — More than identity
- Identity
- Immutable
- Verifiable
*[images: s025_k1.png (512x512)]*

## Slide 26 — How do you get tokens?
- Transactions from others
- Mining → Block Reward
- Fee
- Buy

## Slide 27 — Unspent Transaction Output (UTXO)
- PAYER
- PAYEE
- electronic coin
- Inputs: References to previous UTXOs being spent in the current transaction. Each input points to an earlier transaction and includes a digital signature to prove ownership.
- Outputs: These define the new UTXOs created by the transaction. Each output specifies an amount of Bitcoin and a destination address, which will hold the new UTXO.
- source: https://river.com/learn/bitcoins-utxo-model/
*[images: s027_k1.png (2048x1623)]*

## Slide 28 — Example: Alice pays to Bob 0.6BTC and gets back  the rest
- Alice
- UTXO#1: 1BTC
- BoB
- UTXO#1: 0.6BTC
- Transaction
- UTXO#1: 1BTC
- UTXO#2: 0.4BTC
- IN
- value: 1BTC
- unlock: PKAlice
- OUT
- value: 1BTC
- lock: PKBob
- OUT
- value: 0.4BTC
- lock: PKAlice
- lock:  PKUser "Only spendable by whoever can provide a valid signature from PKUser’s public key hash"
- unlock:  PKX "I provide a valid signature from PKUser’s public key hash"
- Signature = Sign(msg, SKUser)
- Verify(msg, Signature , PKUser) == True
- “The signature was made by someone who knows the private key SKUser corresponding to the public key PKUser”
- SKUser is never revealed, only the signature.

## Slide 29
- PAYER
- PAYEE
- electronic coin
- source: https://bitcoin.org/bitcoin.pdf
- To spend or unlock a Bitcoin UTXO:
- Create a transaction: Include the UTXO as an input.
- Specify the recipient's address and the amount to send.
- Sign the transaction with the private key corresponding to the input UTXO (unlock)
- Broadcast the transaction to the Bitcoin network.
*[images: s029_k1.png (850x486)]*

## Slide 30 — Transactions are chained
- fees?
- 10K
- https://developer.bitcoin.org/devguide/block_chain.html?highlight=utxo
- https://learnmeabitcoin.com/technical/transaction/utxo/
- If you think of bitcoins as being part of one big graph of transactions, the UTXOs are at the ends of it.
*[images: s030_k1.png (1281x1004)]*

## Slide 31 — UTXO vs Account
- https://developpaper.com/deep-dissection-of-bitcoin-and-ethernet-and-comparison-of-utxo-and-acount-models/
*[images: s031_k1.png (657x317), s031_k2.png (625x293), s031_k3.png (225x225), s031_k4.png (259x194)]*

## Slide 32 — UTXO benefits
- 1. Better Parallelization and Concurrency
- UTXO model has independent outputs.
- Transactions that spend different UTXOs can be validated and executed in parallel, because there's no global state that might change underneath.
- 2. Simpler Verification and Stateless Validation
- Each transaction self-contains everything needed to validate it
- Nodes don’t need to keep the whole "account state" or worry about race conditions—just whether a given UTXO has been spent.
- 3. Enhanced Privacy and Anonymity (Relatively)
- Since coins can be split and merged arbitrarily, and addresses are often used once, UTXO transactions are harder to link than account-based balances.
- 4. Inherent Double-Spend Protection
- Each UTXO can only be spent once, by definition. Once it’s referenced as an input in a transaction, it's consumed forever.
- Prevents double-spending without needing complex locks or mutexes.
- The UTXO model makes it more challenging to implement complex smart contracts compared to account-based systems.

## Slide 33 — The role of the wallet
- In the UTXO model, your balance isn’t conveniently stored in one place — it’s scattered. You need to scan the blockchain for all transactions linked to your address, pick out the unspent outputs, and calculate their total.
- Unlike the Account Model, where balances are part of the blockchain state and can be easily queried via RPC, UTXOs require extra work.
- Most UTXO-based wallets handle this complexity off-chain. They use indexing solutions that monitor the blockchain, track relevant transactions, and maintain a local database of your unspent outputs.

## Slide 34 — BITCOIN transaction validation rules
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

## Slide 35 — Type of nodes
- A Blockchain Validator performs validation by verifying that transactions are legal (not malicious, double spends etc).
- Consensus involves determining and agreeing on the ordering of validated transactions.
- https://businessandleaders.it/2019/02/27/blockchain-validation-vs-consensus/
*[images: s035_k1.png (850x424)]*

## Slide 36 — Miners: the nodes that participate to consensus in PoW
- Each time a transaction is made(1), it’s broadcasted to the entire network (2). Upon hearing the broadcasts, miners take a bunch of transactions, validate that they are “legitimate” (3) and put them into a block (4).
- But miners “hear” about different transactions at different times (due to latency issues etc). Furthermore, they may simply choose different transactions to include in their block based on transaction fees. So essentially, each miner is building his own block. His block may be completely different from the rest of the miners in the network.
- A miner may have a block consisting of completely valid transactions, but his block may still fail to achieve consensus by the network. If someone else is picked, he will simply create a new block and try again.
*[images: s036_k1.png (850x424)]*

## Slide 37 — Type of nodes
- FULL NODE: verifies and relays the transactions and the blocks to the network. To check the validity of pending transactions, it has to independently validate the complete copy of the blockchain.
- LIGHT NODE: connects to full nodes to interact with the blockchain. Namely, it uses full nodes as intermediaries. It needs only the chain of the block headers to operate. It can ask selected content of block bodies (i.e., the transactions) to full nodes when needed. Light nodes do no need to trust a specific full node, since full nodes provide the required information equipped with Merkle proofs. The amount of resources and storage needed is several orders of magnitude lower than that of a full node, while achieving a very high level of security.
- CLIENT NODE: relays on 3rd-party (trust)hosted nodes providing API to access blockchain services (e.g., Infura). These clients connect to a remote node and completely trust its responses in a non-cryptographically-proven manner.

## Slide 38 — How to prove a transaction is in a block efficiently?
- Data
- Transaction
- Transaction
- Transaction
- Transaction
- Transaction
*[images: s038_k1.png (980x980)]*

## Slide 39 — Merkle Tree
- source https://www.researchgate.net/publication/334291891/figure/fig4/AS:778457525022720@1562610145642/The-architecture-of-Merkle-tree-in-the-blockchain.ppm
*[images: s039_k1.png (850x463)]*

## Slide 40
- source: https://nakamoto.com/merkle-trees/
*[images: s040_k1.gif (1080x810)]*

## Slide 41 — Merkle Tree: An efficient data structure
- source https://www.programmersought.com/article/33733422604/
- Merkle Tree root in-chain
  - known to everybody
  - immutable
- Merkle Proof:
  - Goal: 9Dog is in the block and unmodified
  - Proof:
    - Hash(9Dog) → 64
    - root hash → 6c0a
    - verification path: 1FXq: 18, ec20 , 8f74
- hash list proof:
- n ← all the lis
- merkle tree proof:
- log2(n)
*[images: s041_k1.png (720x455)]*

## Slide 42 — https://learnmeabitcoin.com/technical/block/merkle-root/
- https://www.blockchain.com/explorer/blocks/btc/000000000003ba27aa200b1cecaad478d2b00432346c3f1f3986da1afd33e506
- merkle_root = f3e94742aca4b5ef85488dc37c06c3282295ffec960994b2c0d5ac2a25a95766
- tx_id = [
- '8c14f0db3df150123e6f3dbbf30f8b955a8249b62ac1d1ff16284aefa3d06d87',
- 'fff2525b8931402dd09222c50775608f75787bd2b87e56995a7bdd30f79702c4',
- '6359f0868171b1d194cbee1af2f16ea598ae8fad666d9b012c8ed2b79a236ec4',
- 'e9a66845e05d5abc0ad04ec80f774a7e585c6e8db975962d069a522137b80c1d']
*[images: s042_k1.png (488x157), s042_k2.png (320x320)]*

## Slide 43 — Compute Merkle Root
- import hashlib
- def double_sha256(hex_str):
- """Performs SHA-256 twice on the given hex string."""
- return hashlib.sha256(hashlib.sha256(bytes.fromhex(hex_str)).digest()).hexdigest()
- def reverse_bytes(hex_str):
- """Reverses byte order (used for little-endian representation in Bitcoin)."""
- return bytes.fromhex(hex_str)[::-1].hex()
- tx_list = [
- '8c14f0db3df150123e6f3dbbf30f8b955a8249b62ac1d1ff16284aefa3d06d87',
- 'fff2525b8931402dd09222c50775608f75787bd2b87e56995a7bdd30f79702c4',
- '6359f0868171b1d194cbee1af2f16ea598ae8fad666d9b012c8ed2b79a236ec4',
- 'e9a66845e05d5abc0ad04ec80f774a7e585c6e8db975962d069a522137b80c1d']
- A=tx_list[0]
- B=tx_list[1]
- C=tx_list[2]
- D=tx_list[3]
- AB = double_sha256(reverse_bytes(A)+reverse_bytes(B))
- CD = double_sha256(reverse_bytes(C)+reverse_bytes(D))
- ABCD = double_sha256(AB+CD)
- print ("Expected Merkle Root:", 'f3e94742aca4b5ef85488dc37c06c3282295ffec960994b2c0d5ac2a25a95766')
- print ("Merkle Root:", reverse_bytes(ABCD))
*[images: s043_k1.png (488x157), s043_k2.png (320x320)]*

## Slide 44 — Proof a transaction is in the block
- A=tx_list[0]
- # proof that A belongs to the transactions tx_list in the block
- CD = double_sha256(reverse_bytes(C)+reverse_bytes(D))
- B=tx_list[1]
- Merkle_root = 'f3e94742aca4b5ef85488dc37c06c3282295ffec960994b2c0d5ac2a25a95766'
- # Verify
- AB = double_sha256(reverse_bytes(A)+reverse_bytes(B))
- print(Merkle_root == reverse_bytes(double_sha256(AB+CD)))
*[images: s044_k1.png (488x157), s044_k2.png (320x320)]*

## Slide 45 — Bandwidth
- https://danielmiessler.com/images/big-o-chart-tutorial-bazar-aymptotic-notations-1.png
- Whilst merkle roots take a little more effort to construct in the first place, they save on bandwidth when it comes to verification later on. For example, if we compare the amount of data you would need to download to verify that a transaction exists in the block 562943:
- Without a merkle root. We would need to download 75,232 bytes (2,351 x 32 byte TXIDs) of data
- With a merkle root. We only need to download 384 bytes (12 x 32 byte branches along the path of the merkle tree) to recreate the merkle root hash
- https://learnmeabitcoin.com/technical/block/merkle-root/
*[images: s045_k1.png (650x408), s045_k2.png (846x533)]*

## Slide 46 — In summary, Merkle trees allows
- Efficiently verify the presence of a transaction in a block
- Efficiently verify the integrity of a block (e.g. a transaction integrity)
- Limit the memory to use Bitcoin to support light clients (e.g. mobile devices)

## Slide 47 — Resources
- https://learnmeabitcoin.com/
- https://github.com/miguelmota/merkletreejs
- https://github.com/miguelmota/merkletreejs-solidity
- https://courses.grainger.illinois.edu/ece598pv/sp2021/lectureslides2021/ECE_598_PV_course_notes2.pdf
- https://andersbrownworth.com/blockchain/
*[images: s047_k1.png (1591x818)]*
