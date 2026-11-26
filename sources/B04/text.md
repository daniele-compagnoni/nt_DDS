## Page 1 — SMART CONTRACTS:
    SMART CONTRACTS:
    Beyond Transactions
    … with transactions!
             Andrea Vitaletti
       vitaletti@diag.uniroma1.it
*[embedded images: img-001-000.png (2048x732)]*

## Page 2 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Tech
    SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Blockchain-Technology.jpg
*[embedded images: img-002-001.png (2048x732), img-002-002.png (2048x1024)]*

## Page 3 — Resources
    Resources
    https://ethereum.org/en/developers/docs/evm/
    https://github.com/takenobu-hs/ethereum-ev
    m-illustrated
    https://ethereum.github.io/yellowpaper/paper.
    pdf
*[embedded images: img-003-003.png (2048x732), img-003-004.png (710x704)]*

## Page 4 — Annotated Version by Andrea Vitaletti
    Annotated Version by Andrea Vitaletti
    Original version available at https://github.com/takenobu-hs/ethereum-evm-illustrated
                         Ethereum EVM illustrated
                           exploring some mental models and implementations
                                                Takenobu T.
                                                                                                 WIP
                                                                                            Rev. 0.01.1
*[embedded images: img-004-005.png (2048x732)]*

## Page 5
*[embedded images: img-005-006.png (2048x732), img-005-007.png (766x771)]*

## Page 6 — A transaction-based state machine
                     A transaction-based state machine
                                     Block
                                  Transaction T1
                                  Transaction T2
                                  Transaction T3
    World state                                                        World state
        σt                                                                   σ t+1
        Ethereum can be viewed as a transaction-based state machine, where a
        transaction represents a valid arc between two states.
                                                                References : [E1] Ch.2, Ch.4, [E2], [E3]
*[embedded images: img-006-008.png (2048x732), img-006-009.png (656x309), img-006-010.png (656x309), img-006-011.png (656x309), img-006-012.png (656x309), img-006-013.png (697x316), img-006-014.png (697x316), img-006-015.png (570x100), img-006-016.png (570x100), img-006-017.png (570x100), img-006-018.png (570x100), img-006-019.png (570x100), img-006-020.png (570x100)]*

## Page 7 — Chain of states
                                            Chain of states
                           Block b                            Block b+1
                         Transaction T1                       Transaction T4
                         Transaction T2                       Transaction T5
                         Transaction T3                       Transaction T6
    World state                               World state                                  World state
        σt                                      σ t+1                                           σ t+2
             From the viewpoint of the states,
             Ethereum can be seen as a state chain.
                                                                       References : [E1] Ch.2, Ch.4, [E2], [E3]
*[embedded images: img-007-021.png (2048x732), img-007-022.png (491x291), img-007-023.png (491x291), img-007-024.png (491x291), img-007-025.png (491x291), img-007-026.png (491x279), img-007-027.png (491x279)]*

## Page 8 — World state
                                 World state
                              World state σ
                                              t
                Address 1                  Account state 1
                Address 2                  Account state 2
                Address 3                  Account state 3
                    :                             :
    The world state is a mapping between address and account state.
                                                                      References : [E1] Ch.4, [E2]
*[embedded images: img-008-028.png (2048x732), img-008-029.png (506x149), img-008-030.png (506x149), img-008-031.png (703x149), img-008-032.png (703x149), img-008-033.png (506x149), img-008-034.png (506x149), img-008-035.png (703x149), img-008-036.png (703x149), img-008-037.png (506x149), img-008-038.png (506x149), img-008-039.png (703x149), img-008-040.png (703x149), img-008-041.png (1101x271)]*

## Page 9 — Account
                                  Account
                                World state
                                  Account
                 Address 1                    Account state 1
                 Address 2                    Account state 2
                 Address 3                    Account state 3
                     :                               :
    An account is a mapping between address and account state.
                                                                 References : [E1] Ch.4, [E2]
*[embedded images: img-009-042.png (2048x732), img-009-043.png (506x149), img-009-044.png (506x149), img-009-045.png (703x149), img-009-046.png (703x149)]*

## Page 10 — Two practical types of account
                                         Two practical types of account
    External actor
                                                           World state
                     Externally owned account (EOA)                           Contract account
                                                                             EVM code      storage
                                                                               Autonomous object
                     EOA is controlled by a private key.                 Contract account contains EVM code.
                                                                                                     References : [E1] Ch.4
*[embedded images: img-010-047.png (2048x732), img-010-048.png (758x362), img-010-049.png (758x362), img-010-050.png (758x362), img-010-051.png (758x362)]*

## Page 11 — Explore Ethereum with Etherscan: etherscan.io
    Explore Ethereum with Etherscan: etherscan.io
*[embedded images: img-011-052.png (2048x732), img-011-053.png (535x123), img-011-054.png (535x123), img-011-055.png (1395x757)]*

## Page 12 — Two practical types of account
                                            Two practical types of account
    External actor
                                                           World state
                       Externally owned account (EOA)                             Contract account
                                     Account state                                      Account state
                Address                 nonce                       Address                nonce
                                       balance                                            balance
                                     storage hash                                       storage hash
                                      code hash                                          code hash             storage
                                                                                                                code
                     EOA is controlled by a private key.                   Contract contains EVM code.
                      EOA cannot contain EVM code.                       Contract is controlled by EVM code.
                                                                                                        References : [E1] Ch.4
*[embedded images: img-012-056.png (2048x732), img-012-057.png (1000x540), img-012-058.png (1000x540), img-012-059.png (1000x540), img-012-060.png (1000x540), img-012-061.png (335x104), img-012-062.png (335x104), img-012-063.png (443x104), img-012-064.png (443x104), img-012-065.png (443x104), img-012-066.png (443x104), img-012-067.png (443x104), img-012-068.png (443x104), img-012-069.png (443x104), img-012-070.png (443x104), img-012-071.png (335x104), img-012-072.png (335x104), img-012-073.png (443x104), img-012-074.png (443x104), img-012-075.png (443x104), img-012-076.png (443x104)]*

## Page 13 — Nonce
                                                              Nonce
    Two types of a nonce in Ethereum:
    1. the proof of work nonce that miners try to find to solve a hash puzzle (old PoW)
    2. the account nonce as a transaction counter in each account
    When you send a transaction and once it’s mined, your account increments a value called nonce by one.
    The nonce keeps track of how many transactions the sender has sent overtime (not received).
    Why
    ● Without the nonce, the order in which you send transactions might be ignored. In a distributed system,
      there is no guarantee that they collect your first transaction first and the second one second. Yet,
      if you have the account nonce, miners need to process them in order.
    ● Second, it protects us from replay attacks. Without the nonce, a sender could double-spend by
      sending the same transaction twice. He doesn’t even have to sign it as he can find the signed
      transaction in the network already.
    ● When a transaction includes the nonce, every single transaction is unique. That is, even with the same
      amount and the same recipient address. And the Ethereum network won’t accept a new outgoing
      transaction with the same nonce. This protects us against replay attacks. If Bob copies a transaction and
      propagates that again, it will simply be rejected.
                                        https://medium.com/coinmonks/the-account-nonce-in-ethereum-explained-c087bd4a3c29
*[embedded images: img-013-077.png (2048x732)]*

## Page 14 — https://etherscan.io/tx/0xa021cb3dd8f1ece7bd9f1540a92f073974e698f789289468cde372b9ecc3126b
    https://etherscan.io/tx/0xa021cb3dd8f1ece7bd9f1540a92f073974e698f789289468cde372b9ecc3126b
*[embedded images: img-014-078.png (2048x732), img-014-079.png (1367x838), img-014-080.png (562x76), img-014-081.png (535x123), img-014-082.png (535x123)]*

## Page 15 — Address of account
                               Address of account
    Externally owned account (EOA)                       Contract account
             Private key
                                                Sender address                    Nonce
             Public key
              Address                                         Address
              160 bits                                           160 bits
                  A 160-bit code used for identifying accounts.
                                                                            References : [E1] Ch.4, Ch.7, [E2]
*[embedded images: img-015-083.png (2048x732), img-015-084.png (573x116), img-015-085.png (573x116), img-015-086.png (573x116), img-015-087.png (573x116)]*

## Page 16
*[embedded images: img-016-088.png (2048x732), img-016-089.png (1367x838), img-016-090.png (535x123), img-016-091.png (535x123)]*

## Page 17 — A transaction
                                        A transaction
                                          Block
                                        Transaction
                                        Transaction
                                        Transaction
    World state                                                                World state
        σt                                                                         σ t+1
             A transaction is a single cryptographically-signed instruction.
                                                                           References : [E1] Ch.2, Ch.4, [E2]
*[embedded images: img-017-092.png (2048x732), img-017-093.png (656x309), img-017-094.png (656x309), img-017-095.png (656x309), img-017-096.png (656x309), img-017-097.png (570x100), img-017-098.png (570x100), img-017-099.png (570x100), img-017-100.png (570x100), img-017-101.png (570x100), img-017-102.png (570x100)]*

## Page 18 — A transaction to world state
                              A transaction to world state
                                      External actor
                                                  (a person or other entity)
                                       Transaction
    Ethereum world
                                        World state
                     A transaction is submitted by external actor.
                                                                               References : [E1] Appendix A
*[embedded images: img-018-103.png (2048x732), img-018-104.png (437x100), img-018-105.png (437x100)]*

## Page 19 — Two practical types of transaction
                               Two practical types of transaction
              External actor                                      External actor
           Contract creation                                      Message call
              Transaction                                          Transaction
                 Create
                Contract                                             Message
                                                         EOA                          EOA or CA
                account
                World state                                       World state
    There are two practical types of transaction, contract creation and message call.
                                                                                   References : [E1] Ch.4
*[embedded images: img-019-106.png (2048x732), img-019-107.png (437x100), img-019-108.png (437x100), img-019-109.png (437x100), img-019-110.png (437x100)]*

## Page 20 — Contract creation
                                           Contract creation
                                             Transaction
                                                    init code
    Address 1            Account state 1                        Address 1          Account state 1
    Address 2            Account state 2                        Address 2          Account state 2
       :                           :                               :                        :
                                                                Address N          Account state N
                                                      create                          code         storage
                World state   σt                                            World state σ
                                                                                            t+1
                                                                                            References : [E1] Ch.7
*[embedded images: img-020-111.png (2048x732), img-020-112.png (401x105), img-020-113.png (401x105), img-020-114.png (532x116), img-020-115.png (532x116), img-020-116.png (130x103), img-020-117.png (130x103), img-020-118.png (143x103), img-020-119.png (143x103), img-020-120.png (614x120), img-020-121.png (614x120)]*

## Page 21 — https://remix.ethereum.org/
    https://remix.ethereum.org/
*[embedded images: img-021-122.png (2048x732), img-021-123.png (982x931), img-021-124.png (230x219)]*

## Page 22
*[embedded images: img-022-125.png (2048x732), img-022-126.png (1878x941), img-022-127.png (230x219)]*

## Page 23 — Message call
                                                 Message call
                                                 Transaction
                                                      input data
    Address 1            Account state 1                           Address 1          Account state 1
    Address 2            Account state 2                           Address 2          Account state 2
                                                                                                                        e
       :                           :                                  :                        :                updat
    Address N            Account state N                           Address N          Account state N
                              code     storage                                           code         storage
                World state   σt                                               World state σ
                                                                                               t+1
                                                                                               References : [E1] Ch.7
*[embedded images: img-023-128.png (2048x732), img-023-129.png (532x116), img-023-130.png (532x116), img-023-131.png (143x103), img-023-132.png (143x103), img-023-133.png (614x120), img-023-134.png (614x120)]*

## Page 24
*[embedded images: img-024-135.png (2048x732), img-024-136.png (1878x941), img-024-137.png (230x219)]*

## Page 25 — Field of a transaction
    Field of a transaction
     Transaction
      nonce
     gasPrice
     gasLimit
                      160 bits address or 0 if contract creation
         to
                               transferred wei (ether)
      value
       v, r, s
                         contract creation or message call
    init or data
                                                    References : [E1] Ch.4
*[embedded images: img-025-138.png (2048x732), img-025-139.png (1000x972), img-025-140.png (1000x972)]*

## Page 26
*[embedded images: img-026-141.png (2048x732), img-026-142.png (1367x838), img-026-143.png (265x472), img-026-144.png (535x123), img-026-145.png (535x123)]*

## Page 27 — What is the current state?
                                                                           What is the current state?
                                                                                    Merkle Patricia Tree
    Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf
*[embedded images: img-027-146.png (2048x732)]*

## Page 28 — State Tree
                                                                                                      State Tree
                       State Tree: a key-value tree
                      ●    Key → address
                      ●    Value → Balance, Nonce, StorageRoot , CodeHash
                                                                                    Key                          Value
                                                                              Address N                     Account state N
                                                                                                               code      storage
    Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf
*[embedded images: img-028-147.png (2048x732)]*

## Page 29 — Modified Merkle Patricia trie
                                                                              Modified Merkle Patricia trie
                            Not simply a Merkle Tree, we need additional features:
                            ● Easy to edit: values change frequently;
                            ● The same set of key-value pairs always yields the same root hash, regardless of
                              insertion order.
                            ● Limited depth (not a binary tree as MT, but hexadecimal encoded keys → 16
                              branches)
    Based on: https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia%20Trees.pdf
*[embedded images: img-029-148.png (2048x732)]*

## Page 30 — Merkle Patricia trie: Naive Tree
                                                                          Merkle Patricia trie: Naive Tree
                                                                                                      Patricia Trie allows us to store a
                                                                                                      key-value dataset such that it is
                                                                                                      simple and efficient to retrieve
                                                                                                      them.
                                                                                                      The Key identifies the path to
                                                                                                      reach the leaf containing the
                                                                                                      corresponding value
                                                                                                       Key           Value
                                                                                                       ANT           1
                                                                                                       APPLE         2
                                                                                                       CAT           3
                                                                                                       DOG           4
    Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[embedded images: img-030-149.png (2048x732), img-030-150.png (470x691), img-030-151.png (470x691), img-030-152.png (294x347)]*

## Page 31 — Optimized Tree
                                                                                               Optimized Tree
    Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[embedded images: img-031-153.png (2048x732), img-031-154.png (483x411), img-031-155.png (483x411)]*

## Page 32 — Insertion
                                                                                                      Insertion
    Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[embedded images: img-032-156.png (2048x732), img-032-157.png (483x411), img-032-158.png (483x411), img-032-159.png (577x487)]*

## Page 33 — Update
                                                                                                      Update
    Based on: https://medium.datadriveninvestor.com/modifying-the-merkle-patricia-trie-4b15813d8e6b
*[embedded images: img-033-160.png (2048x732), img-033-161.png (483x411), img-033-162.png (483x411), img-033-163.png (483x411), img-033-164.png (483x411)]*

## Page 34 — Modified Merkle Patricia trie
    Modified Merkle Patricia trie
                                    Based on:
                                    https://crypto.polito.it/content/download/560/3305/file/Merkle%20and%20Patricia
                                    %20Trees.pdf
*[embedded images: img-034-165.png (2048x732), img-034-166.png (1057x751)]*

## Page 35 — Merkle Tree   Merkle Patricia Tree
    Merkle Tree   Merkle Patricia Tree
*[embedded images: img-035-167.png (2048x732), img-035-168.png (368x103), img-035-169.png (368x103), img-035-170.png (394x153), img-035-171.png (373x99)]*

## Page 36 — Message
                                    Message
                                   World state
         Account A                                            Account B
                                   Message
    Message is passed between two Accounts.
    Message is Data (as a set of bytes) and Value (specified as Ether) .
                                                                   References : [E1] Ch.8, Appendix A
*[embedded images: img-036-172.png (2048x732)]*

## Page 37 — Message
                                                  Message
              Triggered by transaction                         Triggered by EVM code
                      Transaction
                       Message                               Contract        Message
             EOA                     Account                                           Account
                                                             account
                                                                  EVM code
                       World state                                      World state
    Transaction triggers an associated message.             EVM can also send a message.
                                                                                       References : [E1] Ch.8
*[embedded images: img-037-173.png (2048x732), img-037-174.png (409x100), img-037-175.png (409x100), img-037-176.png (265x135), img-037-177.png (265x135)]*

## Page 38 — Four cases of message
                                 Four cases of message
             By Transaction     From EOA             By EVM code      From CA
                       Transaction
                        Message                                                    EOA
             EOA                        EOA
    To EOA
                                                     CA          Message
                                                          code
                       Transaction
             EOA
                              Message
    To CA
                                                                 Message
                                           CA        CA   code
                                                                                    CA
                                                                           References : [E1] Ch.8
*[embedded images: img-038-178.png (2048x732)]*

## Page 39 — Ethereum virtual machine (EVM)
                                     Ethereum virtual machine (EVM)
                                       Transaction of message call
                                                 input data
                World state   σt                                                     World state σ
                                                                                                     t+1
    Address N            Account state N                                 Address N          Account state N
                                                                                                                                e
                                                                                                                        updat
                              code     storage                                                   code       storage
                                                      EVM
                                            (Ethereum Virtual Machine)
                    EVM code is executed on Ethereum Virtual Machine (EVM).
                                                                                         References : [E1] Ch.9, Appendix H
*[embedded images: img-039-179.png (2048x732), img-039-180.png (676x177), img-039-181.png (676x177)]*

## Page 40 — Ethereum virtual machine
                                   Ethereum virtual machine
         Code                                  EVM code
        Virtual machine               EVM (Ethereum Virtual Machine)
    The Ethereum Virtual Machine is the runtime environment for smart contracts in Ethereum.
                                                                    References : [E1] Ch.9, Appendix H, [E4], [W1]
*[embedded images: img-040-182.png (2048x732), img-040-183.png (1000x152), img-040-184.png (1000x152), img-040-185.png (882x177), img-040-186.png (882x177)]*

## Page 41 — EVM architecture
                            EVM architecture
                        Ethereum Virtual Machine (EVM)
     Virtual ROM
      EVM code
      (immutable)
    Program counter        Stack             Memory            (Account) storage
          PC
     Gas available
         Gas
                      Machine state μ                               World state σ
                         (volatile)                                  (persistent)
              The EVM is a simple stack-based architecture.
                                                          References : [E1] Ch.9, Appendix H, [E4]
*[embedded images: img-041-187.png (2048x732), img-041-188.png (311x304), img-041-189.png (311x304), img-041-190.png (311x304), img-041-191.png (311x304), img-041-192.png (311x304), img-041-193.png (311x304), img-041-194.png (375x190), img-041-195.png (375x190), img-041-196.png (349x105), img-041-197.png (349x105), img-041-198.png (349x105), img-041-199.png (349x105)]*

## Page 42 — Machine space of EVM
                                 Machine space of EVM
    Registers            Stack                  Memory                         (Account) storage
         -
                     stack memory             volatile memory                  persistent memory
                256 bits x 1024 elements     byte addressing                   256 bits to 256 bits
                                              linear memory                     key-value store
                        There are several resources as space.
                                                           References : [E1] Ch.9, Appendix H, [E3], [E7], [W2]
*[embedded images: img-042-200.png (2048x732), img-042-201.png (368x332), img-042-202.png (368x332), img-042-203.png (368x332), img-042-204.png (368x332), img-042-205.png (368x332), img-042-206.png (368x332)]*

## Page 43 — Stack
                                     Stack
                                    Stack
        256-bit read/write
                                        :
    operation with 16 elements
            in stack top                :                   1024 elements
                                     256 bits
       All operation are performed on the stack.
       Access with many instructions such as PUSH/POP/COPY/SWAP, ...
                                                        References : [E1] Ch.9, Appendix H, [E7], [W2]
*[embedded images: img-043-207.png (2048x732), img-043-208.png (697x517), img-043-209.png (697x517)]*

## Page 44 — Memory
                                Memory
                                Memory
     256-bit load
                                     :
     256-bit store
          or
      8-bit store
                                   8 bits
    Memory is linear and can be addressed at byte level.
    Access with MSTORE/MSTORE8/MLOAD instructions.
    All locations in memory are well-defined initially as zero.
                                                        References : [E1] Ch.9, Appendix H, [E7], [W2]
*[embedded images: img-044-210.png (2048x732), img-044-211.png (368x517), img-044-212.png (368x517)]*

## Page 45 — Account storage
                                    Account storage
                                           (Account) storage
                                   Key 1                       Value 1
    256-bit load/store             Key2                        Value 2
                                     :                            :
                                   Key n                       Value n
                                  256 bits                     256 bits
         Storage is a key-value store that maps 256-bit words to 256-bit words.
         Access with SSTORE/SLOAD instructions.
         All locations in storage are well-defined initially as zero.
                                                                   References : [E1] Ch.9, Appendix H, [E7], [W2]
*[embedded images: img-045-213.png (2048x732), img-045-214.png (1000x256), img-045-215.png (1000x256)]*

## Page 46 — EVM code
                                 EVM code
      Assembly view                                   Bytecode view
     PUSH1 e0
     PUSH1 02
     EXP                                           0x60e060020a600035...
     PUSH1 00
     CALLDATALOAD
       :
    EVM Code is the bytecode that the EVM can natively execute.
                                                                  References : [E1] Ch.9, Appendix H
*[embedded images: img-046-216.png (2048x732), img-046-217.png (861x193), img-046-218.png (861x193), img-046-219.png (656x532), img-046-220.png (656x532)]*

## Page 47 — https://ether
    https://ether
    eum.org/en
    /developers
    /docs/evm/
    opcodes/
*[embedded images: img-047-221.png (2048x732), img-047-222.png (1376x919)]*

## Page 48
*[embedded images: img-048-223.png (2048x732), img-048-224.png (962x667)]*

## Page 49
*[embedded images: img-049-225.png (2048x732), img-049-226.png (1507x865)]*

## Page 50
*[embedded images: img-050-227.png (2048x732), img-050-228.png (752x914)]*

## Page 51
*[embedded images: img-051-229.png (2048x732), img-051-230.png (1535x928)]*

## Page 52 — Execution model
                                          Execution model
                                                   EVM
                         EVM code
                                 instructions
                                                          Stack                   Memory
          PC             operations                      stack top
                                       push/pop/...
                                                                      random
       Gas avail
                                                                      access
                                                                               (Account) storage
                                                                      random
                                                                      access
    https://ethereum.org/en/developers/docs/evm/                     References : [E1] Ch.9, Appendix H
*[embedded images: img-052-231.png (2048x732), img-052-232.png (368x332), img-052-233.png (368x332), img-052-234.png (368x332), img-052-235.png (368x332), img-052-236.png (368x332), img-052-237.png (368x332), img-052-238.png (435x149), img-052-239.png (435x149), img-052-240.png (182x146), img-052-241.png (182x146), img-052-242.png (347x116), img-052-243.png (347x116), img-052-244.png (347x116), img-052-245.png (347x116)]*

## Page 53 — Message call
                               Message call
                                 World state
                                                              EOA
    Contract account            Message
            EVM code
                                                       Contract account
                                Message
                                                               EVM code
      EVM can send a message to other account.
      The depth of message call is limited to less than 1024 levels.
                                                                 References : [E1] Ch.8, Appendix A
*[embedded images: img-053-246.png (2048x732), img-053-247.png (265x135), img-053-248.png (265x135)]*

## Page 54 — Gas refers to the unit that measures the amount of computational effort required to execut
    Gas refers to the unit that measures the amount of computational effort required to execute specific
    operations on the Ethereum network (e.g liters to go from Rome to Milan).
    Since each Ethereum transaction requires computational resources to execute, each transaction
    requires a fee. Gas refers to the fee required to conduct a transaction on Ethereum successfully.
    Gas fees are paid in Ethereum's native currency, ether (ETH) (e.g. euros per liters). Gas prices are
    denoted in gwei, which itself is a denomination of ETH - each gwei is equal to 0.000000001 ETH
    (10-9 ETH). For example, instead of saying that your gas costs 0.000000001 ether, you can say
    your gas costs 1 gwei.
                   Rome                                                                   Milan
                                                                                     https://ethereum.org/en/developers/docs/gas/
*[embedded images: img-054-249.png (2048x732), img-054-250.png (200x200), img-054-251.png (1579x1577), img-054-252.png (1579x1577), img-054-253.png (659x321), img-054-254.png (670x325)]*

## Page 55 — Gas and fee
                                        Gas and fee
                Message call
                Transaction
                                         World state
                  EOA
                                 Gas supply
                                                 Message
                                                               Contract account
                                        Refund
                                                                                 Gas
                                                                   EVM code
    All programmable computation in Ethereum is subject to fees (denominated in gas).
                                                                    References : [E1] Ch.5, Ch.9, Appendix G
*[embedded images: img-055-255.png (2048x732), img-055-256.png (265x166), img-055-257.png (265x166)]*

## Page 56 — Gas
                                    Gas
                              EVM
                 EVM code
                                                                  more
                                                                  Gas
                                            Message call
                                    Stack   Memory
       PC       operations
                        Gas
    Gas avail
                                                                         Storage
                                                      more
                                                      Gas
                                              References : [E1] Ch.5, Ch.9, Appendix G
*[embedded images: img-056-258.png (2048x732), img-056-259.png (368x332), img-056-260.png (368x332), img-056-261.png (435x149), img-056-262.png (435x149), img-056-263.png (265x166), img-056-264.png (265x166), img-056-265.png (265x166), img-056-266.png (265x166), img-056-267.png (265x166), img-056-268.png (265x166)]*

## Page 57 — https://ethereum.github.io/yellowpaper/paper.pdf
    https://ethereum.github.io/yellowpaper/paper.pdf
*[embedded images: img-057-269.png (2048x732), img-057-270.png (707x658)]*

## Page 58 — Prior to London Upgrade
                                                   Prior to London Upgrade
                  Let's say Alice had to pay Bob 1 ETH. In the transaction, the gas limit is 21,000 units (to
                  execute the transaction), and the gas price is 200 gwei (defined by the market).
                  Total fee would have been: Gas units (limit) * Gas price per unit i.e 21,000 * 200 = 4,200,000
                  gwei or 0.0042 ETH
                  When Alice sent the money, 1.0042 ETH would be deducted from Alice's account. Bob would
                  be credited 1.0000 ETH. Miner would receive 0.0042 ETH.
                                                                         https://www.youtube.com/watch?v=AJvzNICwcwc
    https://ethereum.org/en/developers/docs/gas/
*[embedded images: img-058-271.png (2048x732), img-058-272.png (1280x720)]*

## Page 59 — EVM code generation
                           EVM code generation
    Solidity source              Viper source            LLL source
    Solidity compiler            Viper compiler         LLL compiler
                                 EVM code
                        Ethereum virtual machine code
                                                                       References : [E7]
*[embedded images: img-059-273.png (2048x732), img-059-274.png (532x193), img-059-275.png (532x193), img-059-276.png (532x193), img-059-277.png (532x193), img-059-278.png (532x193), img-059-279.png (532x193), img-059-280.png (532x193), img-059-281.png (532x193), img-059-282.png (645x139), img-059-283.png (645x139), img-059-284.png (645x139), img-059-285.png (645x139), img-059-286.png (645x139), img-059-287.png (645x139)]*

## Page 60 — Ethereum virtual machine layer
                                 Ethereum virtual machine layer
               code                          EVM code
                                                    EVM
               virtual machine
                                         Ethereum Virtual Machine
               runtime system               Ethereum node
               (process)                       (Geth, Parity, ...)
    software
    hardware                                Physical Processor
                                                (x86, ARM, ...)
                                                                     References : [E1] Ch.9
*[embedded images: img-060-288.png (2048x732), img-060-289.png (1000x152), img-060-290.png (1000x152), img-060-291.png (1000x126), img-060-292.png (1000x126), img-060-293.png (1000x152), img-060-294.png (1000x152), img-060-295.png (882x177), img-060-296.png (882x177)]*

## Page 61 — https://remix.ethereum.org
    https://remix.ethereum.org
*[embedded images: img-061-297.png (2048x732), img-061-298.png (703x259), img-061-299.png (269x187)]*

## Page 62 — EVM bytecode(Bytecode)
    EVM bytecode(Bytecode)
    EVM bytecode is a low-level programming language which is
    compiled from a high-level programming language such as solidity.
    EVM is a virtual machine which places between OS and application
    layer to mitigate OS dependency. Thankfully to EVM, Ethereum
    smart contract can be run on almost any of computers. If you are a
    Java developer, you can think of JVM(Java Virtual Machine) as the
    same mechanism. EVM is not human-readable but readable for the
    machine.
    Contract ABI
    In computer science, ABI(Application Binary Interface) is an
    interface between two program modules; often, between an
    operating system and user programs. In Ethereum, Contract ABI is
    an interface that defines a standard scheme of how to call functions
    in a smart contract and get data back.
    Contract ABI is designed for external use to enables
    application-to-contract and contract-to-contract interaction. For
    example, if you want to call a smart contract function from your
    dApp, you call via Contract ABI.
    https://medium.com/@eiki1212/explaining-ethereum-contract-abi-evm-bytecode-6afa6e917c3b
*[embedded images: img-062-300.png (2048x732), img-062-301.png (951x658)]*

## Page 63 — ABI and Bytecode
    ABI and Bytecode
      [
          {
               "inputs": [],
               "name": "retrieve",                          6080604052348015600e575f5ﬀd5b506101298061001c5f395ﬀ3fe
               "outputs": [                                 6080604052600436106025575f3560e01c80632e64cec114602957
                        {
                               "internalType": "uint256",   80636057361d14604e575b5f5ﬀd5b3480156033575f5ﬀd5b50603
                               "name": "",                  a6066565b60405160459190608d565b60405180910390f35b60646
                               "type": "uint256"
                        }                                   0048036038101906060919060cd565b606e565b005b5f5f5490509
               ],                                           0565b805f8190555050565b5f819050919050565b6087816077565
               "stateMutability": "view",
               "type": "function"                           b82525050565b5f602082019050609e5f8301846080565b9291505
          },                                                0565b5f5ﬀd5b60af816077565b811460b8575f5ﬀd5b50565b5f81
          {
               "inputs": [                                  35905060c78160a8565b92915050565b5f6020828403121560df57
                       {                                    60de60a4565b5b5f60ea8482850160bb565b9150509291505056fe
                               "internalType": "uint256",
                               "name": "num",               a2646970667358221220212123d22773e30f2d7fb0e76930405c98
                               "type": "uint256"            ebb16ee18c5ec3fd5d8102cea428ae64736f6c634300081e0033
                        }
               ],
               "name": "store",
               "outputs": [],
               "stateMutability": "payable",
               "type": "function"
          }
      ]
*[embedded images: img-063-302.png (2048x732)]*

## Page 64 — A testnet
    A testnet
          source: https://hackernoon.com/hn-images/1*Sz1a7G2pQ62UnkHoieve4w.jpeg
*[embedded images: img-064-303.png (2048x732), img-064-304.png (2048x1172)]*

## Page 65 — https://docs.soliditylang.org
                              https://docs.soliditylang.org
                              /en/latest/abi-spec.html
                               https://youtu.be/upVloLU
                               w5Z0?si=lEP7XJ0b_ApIR
                               lPc
                               https://youtu.be/3nkU9RK
                               65Wk?si=BhAQ_IA85lHc
                               UN3y
    https://abi.hashex.org/
*[embedded images: img-065-305.png (2048x732), img-065-306.png (673x381)]*

## Page 66 — https://abi.hashex.org/
    https://abi.hashex.org/
         function baz(uint32 x, bool y) public pure returns (bool r) { r = x > 32 || y; }
*[embedded images: img-066-307.png (2048x732), img-066-308.png (727x240)]*

## Page 67 — https://abi.hashex.org/
    https://abi.hashex.org/
*[embedded images: img-067-309.png (2048x732), img-067-310.png (775x805), img-067-311.png (744x690)]*

## Page 68 — VULNERABILITIES
    VULNERABILITIES
          https://github.com/crytic/not-so-smart-contracts
                                                             https://moralis.io/what-is-reentrancy-reentrancy-smart-contract-example/
*[embedded images: img-068-312.png (2048x732), img-068-313.png (1272x635)]*

## Page 69 — Some useful resources
    Some useful resources
    https://ethereum.github.io/execution-apis/api-documentation/
    https://ethereumnodes.com/
    https://etherscan.io/
*[embedded images: img-069-314.png (2048x732)]*
