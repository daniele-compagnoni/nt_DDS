## Slide 1 — SMART CONTRACTS: Beyond Transactions … with transactions!
- SMART CONTRACTS: Beyond Transactions
- … with transactions!
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2
- SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
*[images: s002_k1.png (2048x1024)]*

## Slide 3 — Resources
- https://ethereum.org/en/developers/docs/evm/
- https://github.com/takenobu-hs/ethereum-evm-illustrated
- https://ethereum.github.io/yellowpaper/paper.pdf
*[images: s003_k1.png (710x704)]*

## Slide 4
- Ethereum EVM illustrated
- Takenobu T.
- Rev. 0.01.1
- exploring some mental models and implementations
- WIP
- Annotated Version by Andrea Vitaletti
- Original version available at https://github.com/takenobu-hs/ethereum-evm-illustrated

## Slide 5
*[images: s005_k1.png (766x771)]*

## Slide 6
- 1. Introduction

## Slide 7
- References : [E1] Ch.2, [E3]
- A transaction-based state machine
- Transaction
- World state
- Ethereum can be viewed as a transaction-based state machine, where a transaction represents a valid arc between two states.
- σ t+1
- World state
- σ t

## Slide 8
- References : [E1] Ch.2, Ch.4, [E2], [E3]
- Block and transactions
- World state
- World state
- Transaction  T1
- Transaction  T2
- Transaction  T3
- Block
- Transactions are collated into blocks.
- A block is a package of data.
- σ t
- σ t+1

## Slide 9
- References : [E1] Ch.2, Ch.4, [E2], [E3]
- Chain of states
- Transaction  T1
- Transaction  T2
- Transaction  T3
- Block b
- World state
- World state
- World state
- Transaction  T4
- Transaction  T5
- Transaction  T6
- Block b+1
- σ t
- σ t+1
- σ t+2
- From the viewpoint of the states,
- Ethereum can be seen as a state chain.

## Slide 10
- References : [E1] Ch.4, [E2]
- World state
- Address 1
- Account state 1
- Address 2
- Account state 2
- World state
- :
- :
- Address 3
- Account state 3
- The world state is a mapping between address and account state.
- σ t
*[images: s010_k1.png (1101x271)]*

## Slide 11
- References : [E1] Ch.4, [E2]
- Account
- An account is a mapping between address and account state.
- Address 1
- Account state 1
- Address 2
- Account state 2
- World state
- :
- :
- Address 3
- Account state 3
- Account

## Slide 12
- References : [E1] Ch.4
- Two practical types of account
- World state
- External actor
- Externally owned account (EOA)
- Contract account
- EVM code
- storage
- EOA is controlled by a private key.
- Contract account contains EVM code.
- Autonomous object

## Slide 13
- Explore Ethereum with Etherscan: etherscan.io
*[images: s013_k1.png (535x123), s013_k2.png (1395x757)]*

## Slide 14
- References : [E1] Ch.4
- Two practical types of account
- World state
- External actor
- Externally owned account (EOA)
- Contract account
- Address
- code
- storage
- code hash
- storage hash
- balance
- nonce
- Account state
- Address
- code hash
- storage hash
- balance
- nonce
- Account state
- EOA is controlled by a private key.
- EOA cannot contain EVM code.
- Contract contains EVM code.
- Contract is controlled by EVM code.

## Slide 15
- Nonce
- Two types of a nonce in Ethereum:
- 1. the proof of work nonce that miners try to find to solve a hash puzzle (old PoW)
- 2. the account nonce as a transaction counter in each account
- When you send a transaction and once it’s mined, your account increments a value called nonce by one. The nonce keeps track of how many transactions the sender has sent overtime (not received).
- Why
- Without the nonce, the order in which you send transactions might be ignored. In a distributed system, there is no guarantee that they collect your first transaction first and the second one second. Yet, if you have the account nonce, miners need to process them in order.
- Second, it protects us from replay attacks. Without the nonce, a sender could double-spend by sending the same transaction twice. He doesn’t even have to sign it as he can find the signed transaction in the network already.
- When a transaction includes the nonce, every single transaction is unique. That is, even with the same amount and the same recipient address. And the Ethereum network won’t accept a new outgoing transaction with the same nonce. This protects us against replay attacks. If Bob copies a transaction and propagates that again, it will simply be rejected.
- https://medium.com/coinmonks/the-account-nonce-in-ethereum-explained-c087bd4a3c29

## Slide 16
- https://etherscan.io/tx/0xa021cb3dd8f1ece7bd9f1540a92f073974e698f789289468cde372b9ecc3126b
*[images: s016_k1.png (1367x838), s016_k2.png (562x76), s016_k3.png (535x123)]*

## Slide 17
- References : [E1] Ch.4, Ch.7, [E2]
- Address of account
- Private key
- Public key
- Address
- Sender address
- Nonce
- 160 bits
- 160 bits
- A 160-bit code used for identifying accounts.
- Externally owned account (EOA)
- Contract account
- Address

## Slide 18
*[images: s018_k1.png (1367x838), s018_k2.png (535x123)]*

## Slide 19
- Transaction
- 1. Introduction

## Slide 20
- References : [E1] Ch.2, Ch.4, [E2]
- A transaction
- World state
- World state
- Transaction
- Transaction
- Transaction
- Block
- A transaction is a single cryptographically-signed instruction.
- σ t
- σ t+1

## Slide 21
- References : [E1] Appendix A
- A transaction to world state
- Ethereum world
- A transaction is submitted by external actor.
- World state
- Transaction
- External actor
- (a person or other entity)

## Slide 22
- References : [E1] Ch.4
- Two practical types of transaction
- World state
- EOA
- EOA or CA
- Contract
- account
- World state
- Message
- Transaction
- Contract creation
- Transaction
- Message call
- Create
- External actor
- External actor
- There are two practical types of transaction, contract creation and message call.

## Slide 23
- References : [E1] Ch.7
- Contract creation
- World state
- Address 1
- Account state 1
- Address 2
- Account state 2
- :
- :
- Address 1
- Account state 1
- Address 2
- Account state 2
- :
- :
- Address N
- Account state N
- code
- storage
- σ t
- World state
- σ t+1
- Transaction
- init code
- create

## Slide 24
- https://remix.ethereum.org/
*[images: s024_k1.png (982x931), s024_k2.png (230x219)]*

## Slide 25
*[images: s025_k1.png (1878x941), s025_k2.png (230x219)]*

## Slide 26
- References : [E1] Ch.7
- Message call
- World state
- Address 1
- Account state 1
- Address 2
- Account state 2
- :
- :
- Address 1
- Account state 1
- Address 2
- Account state 2
- :
- :
- Address N
- Account state N
- code
- storage
- σ t
- World state
- σ t+1
- Transaction
- input data
- Address N
- Account state N
- code
- storage
- update

## Slide 27
*[images: s027_k1.png (1878x941), s027_k2.png (230x219)]*

## Slide 28
- References : [E1] Ch.4
- Field of a transaction
- Transaction
- nonce
- gasPrice
- gasLimit
- to
- value
- v, r, s
- init or data
- transferred wei (ether)
- 160 bits address or 0 if contract creation
- contract creation or message call

## Slide 29
*[images: s029_k1.png (1367x838), s029_k2.png (265x472), s029_k3.png (535x123)]*

## Slide 30
- What is the current state?
- Merkle Patricia Tree
- Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf

## Slide 31
- State Tree
- State Tree: a key-value tree
- Key → address
- Value → Balance, Nonce, StorageRoot , CodeHash
- Address N
- Account state N
- code
- storage
- Value
- Key
- Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf

## Slide 32
- Modified Merkle Patricia trie
- Not simply a Merkle Tree, we need additional features:
- Easy to edit: values change frequently;
- The same set of key-value pairs always yields the same root hash — regardless of insertion order.
- Limited depth (not a binary tree as MT, but hexadecimal encoded keys → 16 branches)
- Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf

## Slide 33
- Merkle Patricia trie: Naive Tree
- Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
- Patricia Trie allows us to store a key-value dataset such that it is simple and efficient to retrieve them.
- The Key identifies the path to reach the leaf containing the corresponding value
- Key
- Value
- ANT
- 1
- APPLE
- 2
- CAT
- 3
- DOG
- 4
*[images: s033_k1.png (470x691), s033_k2.png (294x347)]*

## Slide 34
- Optimized Tree
- Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[images: s034_k1.png (483x411)]*

## Slide 35
- Insertion
- Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[images: s035_k1.png (483x411), s035_k2.png (577x487)]*

## Slide 36
- Update
- Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[images: s036_k1.png (483x411), s036_k2.png (483x411)]*

## Slide 37
- Modified Merkle Patricia trie
- Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf
*[images: s037_k1.png (1057x751)]*

## Slide 38
- Message
- 1. Introduction

## Slide 39
- World state
- References : [E1] Ch.8, Appendix A
- Message
- Account A
- Account B
- Message
- Message is Data (as a set of bytes) and Value (specified as Ether) .
- Message is passed between two Accounts.

## Slide 40
- References : [E1] Ch.8
- Message
- EOA
- Account
- Message
- Transaction
- Contract account
- Triggered by transaction
- Message
- Account
- EVM code
- World state
- World state
- Triggered by EVM code
- EVM can also send a message.
- Transaction triggers an associated message.

## Slide 41
- References : [E1] Ch.8
- Four cases of message
- EOA
- Message
- Transaction
- CA
- EOA
- EOA
- Message
- Transaction
- CA
- CA
- To EOA
- To CA
- From EOA
- From CA
- By Transaction
- By EVM code
- EOA
- Message
- Message
- CA
- code
- code

## Slide 42
- References : [E1] Ch.9, Appendix H
- Ethereum virtual machine (EVM)
- World state
- Address N
- Account state N
- code
- storage
- σ t
- World state
- σ t+1
- Transaction of message call
- input data
- Address N
- Account state N
- code
- storage
- update
- EVM
- (Ethereum Virtual Machine)
- EVM code is executed on Ethereum Virtual Machine (EVM).

## Slide 43
- EVM (Ethereum Virtual Machine)
- References : [E1] Ch.9, Appendix H, [E4], [W1]
- Ethereum virtual machine
- The Ethereum Virtual Machine is the runtime environment for smart contracts in Ethereum.
- Code
- Virtual machine
- EVM code

## Slide 44
- References : [E1] Ch.9, Appendix H, [E4]
- EVM architecture
- The EVM is a simple stack-based architecture.
- (Account) storage
- Memory
- Stack
- PC
- Program counter
- Gas
- Gas available
- Virtual ROM
- Machine state
- (volatile)
- World state
- (persistent)
- EVM code
- (immutable)
- Ethereum Virtual Machine (EVM)
- σ
- μ

## Slide 45
- References : [E1] Ch.9, Appendix H, [E3], [E7], [W2]
- Machine space of EVM
- -
- Registers
- (Account) storage
- Memory
- Stack
- stack memory
- 256 bits x 1024 elements
- volatile memory
- byte addressing
- linear memory
- persistent memory
- 256 bits to 256 bits
- key-value store
- There are several resources as space.

## Slide 46
- References : [E1] Ch.9, Appendix H, [E7], [W2]
- Stack
- Stack
- All operation are performed on the stack.
- Access with many instructions such as PUSH/POP/COPY/SWAP, ...
- :
- 1024 elements
- 256 bits
- :
- operation with 16 elements
- in stack top
- 256-bit read/write

## Slide 47
- References : [E1] Ch.9, Appendix H, [E7], [W2]
- Memory
- Memory
- Memory is linear and can be addressed at byte level.
- Access with MSTORE/MSTORE8/MLOAD instructions.
- All locations in memory are well-defined initially as zero.
- 8 bits
- 256-bit load
- 256-bit store
- or
- 8-bit store
- :

## Slide 48
- References : [E1] Ch.9, Appendix H, [E7], [W2]
- Account storage
- (Account) storage
- Value 1
- Value 2
- :
- Value n
- Key 1
- Key2
- :
- Key n
- 256 bits
- 256 bits
- Storage is a key-value store that maps 256-bit words to 256-bit words.
- Access with SSTORE/SLOAD instructions.
- All locations in storage are well-defined initially as zero.
- 256-bit load/store

## Slide 49
- References : [E1] Ch.9, Appendix H
- EVM code
- EVM Code is the bytecode that the EVM can natively execute.
- PUSH1  e0
- PUSH1  02
- EXP
- PUSH1  00
- CALLDATALOAD
- :
- Assembly view
- Bytecode view
- 0x60e060020a600035...

## Slide 50
- https://ethereum.org/en/developers/docs/evm/opcodes/
*[images: s050_k1.png (1376x919)]*

## Slide 51
*[images: s051_k1.png (962x667)]*

## Slide 52
*[images: s052_k1.png (1507x865)]*

## Slide 53
*[images: s053_k1.png (752x914)]*

## Slide 54
*[images: s054_k1.png (1535x928)]*

## Slide 55
- EVM
- References : [E1] Ch.9, Appendix H
- Execution model
- (Account) storage
- Memory
- Stack
- operations
- stack top
- EVM code
- instructions
- random
- access
- push/pop/...
- random
- access
- PC
- Gas avail
- https://ethereum.org/en/developers/docs/evm/

## Slide 56
- World state
- References : [E1] Ch.8, Appendix A
- Message call
- Contract account
- EOA
- Message
- EVM code
- Contract account
- EVM code
- Message
- EVM can send a message to other account.
- The depth of message call is limited to less than 1024 levels.

## Slide 57
- Gas and fee
- 2. Virtual machine

## Slide 58
- Gas refers to the unit that measures the amount of computational effort required to execute specific operations on the Ethereum network (e.g liters to go from Rome to Milan).
- Since each Ethereum transaction requires computational resources to execute, each transaction requires a fee. Gas refers to the fee required to conduct a transaction on Ethereum successfully.
- Gas fees are paid in Ethereum's native currency, ether (ETH) (e.g. euros per liters). Gas prices are denoted in gwei, which itself is a denomination of ETH - each gwei is equal to 0.000000001 ETH (10-9 ETH). For example, instead of saying that your gas costs 0.000000001 ether, you can say your gas costs 1 gwei.
- https://ethereum.org/en/developers/docs/gas/
- Rome
- Milan
*[images: s058_k1.png (200x200), s058_k2.png (1579x1577), s058_k3.png (659x321), s058_k4.png (670x325)]*

## Slide 59
- World state
- References : [E1] Ch.5, Ch.9, Appendix G
- Gas and fee
- EOA
- Contract account
- EVM code
- Message
- Gas
- Refund
- Transaction
- Message call
- Gas supply
- All programmable computation in Ethereum is subject to fees (denominated in gas).

## Slide 60
- References : [E1] Ch.5, Ch.9, Appendix G
- Gas
- Storage
- Memory
- Stack
- operations
- EVM code
- PC
- Gas avail
- Message call
- Gas
- more
- Gas
- more
- Gas
- EVM

## Slide 61
- https://ethereum.github.io/yellowpaper/paper.pdf
*[images: s061_k1.png (707x658)]*

## Slide 62
- Let's say Alice had to pay Bob 1 ETH. In the transaction, the gas limit is 21,000 units (to execute the transaction), and the gas price is 200 gwei (defined by the market).
- Total fee would have been: Gas units (limit) * Gas price per unit i.e 21,000 * 200 = 4,200,000 gwei or 0.0042 ETH
- When Alice sent the money, 1.0042 ETH would be deducted from Alice's account. Bob would be credited 1.0000 ETH. Miner would receive 0.0042 ETH.
- Prior to London Upgrade
- https://ethereum.org/en/developers/docs/gas/
- https://www.youtube.com/watch?v=AJvzNICwcwc
*[images: s062_k1.png (1280x720)]*

## Slide 63
- LLL source
- Viper source
- Solidity source
- EVM code
- References : [E7]
- EVM code generation
- Solidity compiler
- Viper compiler
- LLL compiler
- Ethereum virtual machine code

## Slide 64
- EVM
- Ethereum Virtual Machine
- References : [E1] Ch.9
- Ethereum virtual machine layer
- Physical Processor
- (x86, ARM, ...)
- Ethereum node
- (Geth, Parity, ...)
- runtime system
- (process)
- virtual machine
- code
- hardware
- software
- EVM code

## Slide 65
- https://remix.ethereum.org
*[images: s065_k1.png (703x259), s065_k2.png (269x187)]*

## Slide 66
- EVM bytecode(Bytecode)
- EVM bytecode is a low-level programming language which is compiled from a high-level programming language such as solidity. EVM is a virtual machine which places between OS and application layer to mitigate OS dependency. Thankfully to EVM, Ethereum smart contract can be run on almost any of computers. If you are a Java developer, you can think of JVM(Java Virtual Machine) as the same mechanism. EVM is not human-readable but readable for the machine.
- Contract ABI
- In computer science, ABI(Application Binary Interface) is an interface between two program modules; often, between an operating system and user programs. In Ethereum, Contract ABI is an interface that defines a standard scheme of how to call functions in a smart contract and get data back. Contract ABI is designed for external use to enables application-to-contract and contract-to-contract interaction. For example, if you want to call a smart contract function from your dApp, you call via Contract ABI.
- https://medium.com/@eiki1212/explaining-ethereum-contract-abi-evm-bytecode-6afa6e917c3b
*[images: s066_k1.png (951x658)]*

## Slide 67 — ABI and Bytecode
- [
- {
- "inputs": [],
- "name": "retrieve",
- "outputs": [
- {
- "internalType": "uint256",
- "name": "",
- "type": "uint256"
- }
- ],
- "stateMutability": "view",
- "type": "function"
- },
- {
- "inputs": [
- {
- "internalType": "uint256",
- "name": "num",
- "type": "uint256"
- }
- ],
- "name": "store",
- "outputs": [],
- "stateMutability": "payable",
- "type": "function"
- }
- ]
- 6080604052348015600e575f5ffd5b506101298061001c5f395ff3fe6080604052600436106025575f3560e01c80632e64cec11460295780636057361d14604e575b5f5ffd5b3480156033575f5ffd5b50603a6066565b60405160459190608d565b60405180910390f35b606460048036038101906060919060cd565b606e565b005b5f5f54905090565b805f8190555050565b5f819050919050565b6087816077565b82525050565b5f602082019050609e5f8301846080565b92915050565b5f5ffd5b60af816077565b811460b8575f5ffd5b50565b5f8135905060c78160a8565b92915050565b5f6020828403121560df5760de60a4565b5b5f60ea8482850160bb565b9150509291505056fea2646970667358221220212123d22773e30f2d7fb0e76930405c98ebb16ee18c5ec3fd5d8102cea428ae64736f6c634300081e0033

## Slide 68
- source: https://hackernoon.com/hn-images/1*Sz1a7G2pQ62UnkHoieve4w.jpeg
- A testnet
*[images: s068_k1.png (2048x1172)]*

## Slide 69
- https://docs.soliditylang.org/en/latest/abi-spec.html
- https://youtu.be/upVloLUw5Z0?si=lEP7XJ0b_ApIRlPc
- https://youtu.be/3nkU9RK65Wk?si=BhAQ_IA85lHcUN3y
- https://abi.hashex.org/
*[images: s069_k1.png (673x381)]*

## Slide 70
- https://abi.hashex.org/
- function baz(uint32 x, bool y) public pure returns (bool r) { r = x > 32 || y; }
*[images: s070_k1.png (727x240)]*

## Slide 71
- https://abi.hashex.org/
*[images: s071_k1.png (775x805), s071_k2.png (744x690)]*

## Slide 72 — VULNERABILITIES
- https://github.com/crytic/not-so-smart-contracts
- https://moralis.io/what-is-reentrancy-reentrancy-smart-contract-example/
*[images: s072_k1.png (1272x635)]*

## Slide 73 — Some useful resources
- https://ethereum.github.io/execution-apis/api-documentation/
- https://ethereumnodes.com/
- https://etherscan.io/
