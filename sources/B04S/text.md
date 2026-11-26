## Page 1 — Smart Contracts in Solidity
    Smart Contracts in Solidity
                 Andrea Vitaletti
           vitaletti@diag.uniroma1.it
*[embedded images: img-001-000.png (2048x732)]*

## Page 2 — https://soliditylang.org/
              https://soliditylang.org/
    code: https://github.com/andreavitaletti/solidity
*[embedded images: img-002-001.png (2048x732), img-002-002.png (1085x555), img-002-003.png (512x512), img-002-004.png (512x512)]*

## Page 3 — https://remix-project.org/?lang=en
    https://remix-project.org/?lang=en
*[embedded images: img-003-005.png (2048x732), img-003-006.png (1249x496)]*

## Page 4
*[embedded images: img-004-007.png (2048x732), img-004-008.png (384x216), img-004-009.png (370x263)]*

## Page 5 — https://remix.ethereum.org
    https://remix.ethereum.org
     https://ethereum-blockchain-developer.com/
*[embedded images: img-005-010.png (2048x732), img-005-011.png (496x552), img-005-012.png (526x897)]*

## Page 6 — Remixd : give the Remix IDE access to a folder on your computer
    Remixd : give the Remix IDE access to a folder on your computer
    remixd -s <absolute-path-to-the-shared-folder> --remix-ide https://remix.ethereum.org
*[embedded images: img-006-013.png (2048x732), img-006-014.png (535x412), img-006-015.png (981x631)]*

## Page 7 — Storage Example
    Storage Example
    https://docs.soliditylang.org/en/latest/introduction-to-smart-contracts.html#storage-example
    Exercise: modify the storage to allow modiﬁcation if and only if at least 5 wei are provided (i.e. receive eth
    from function call):
      ● hint payable and msg.value (see The Payable Modiﬁer)
      ● hint use require
    Exercise: modify storage to store a list of addresses pointing to a value
                hint mapping
    struct
     https://github.com/andreavitaletti/solidity/commits
*[embedded images: img-007-016.png (2048x732), img-007-017.png (512x512), img-007-018.png (512x512)]*

## Page 8 — Events
    Events
    Events are a mechanism for emitting information from a smart contract execution to the outside
    world, primarily so that external applications, wallets, frontends, and blockchain indexing services
    can observe what happened.
    Events are stored in the transaction's logs, not in the contract's storage.
    event Transfer(address indexed from, address indexed to, uint256 value); // declare
    emit Transfer(msg.sender, recipient, amount); // emit when something happens
    For example, a contract may store the current owner of an NFT, but emit an event every time
    ownership changes. The event lets external applications reconstruct the history of transfers without
    the contract having to store the entire history in its state.
*[embedded images: img-008-019.png (2048x732)]*

## Page 9 — Up to now
    Up to now
    git log --oneline
    750bc48 (HEAD -> master) mapping of struct
    712c625 array of struct
    d105cd5 use of the struct to store a name and an amount
    1f42b1f use of revert to check conditions and notify users
    5317a38 use payable and msg.value note that no feedback to the user   git show 5317a38:storage.sol
    599ec0d Original storage available on remix
    https://github.com/andreavitaletti/solidity/commits
    git reset and git revert
*[embedded images: img-009-020.png (2048x732)]*

## Page 10 — Wrap up: The Wallet Example
     Wrap up: The Wallet Example
                                                       // Send Ether to another address
                                                       function sendEther(address payable _to, uint256 _amount) public {
                                                           require(msg.sender == owner, "Not the owner");
                                                           require(address(this).balance >= _amount, "Insuf. balance");
    // SPDX-License-Identifier: MIT                        (bool sent, ) = _to.call{value: _amount}("");
    pragma solidity ^0.8.0;                                require(sent, "Failed to send Ether");
                                                       }
    contract SimpleWallet {
        address public owner;                          // Change owner
                                                       function changeOwner(address _newOwner) public {
       constructor() {                                     require(msg.sender == owner, "Not the owner");
           // Set contract deployer as the owner           owner = _newOwner;
           owner = msg.sender;                         }
       }                                         }
       // Allow contract to receive Ether
       receive() external payable {}
       // Fallback function (for non-empty calldata)
       fallback() external payable {}                            ●   Anyone can send Ether to the wallet (receive()
       // Get wallet balance
                                                                     and fallback() handle it).
       function getBalance() public view returns                 ●   Only the owner can send Ether from the wallet.
            (uint256) {                                          ●   The owner can transfer ownership to another
                   return address(this).balance;
            }                                                        address.
                                                                 ●   getBalance() shows the contract’s current
                                                                     balance.
*[embedded images: img-010-021.png (2048x732)]*

## Page 11 — Send Ether to the wallet
    Send Ether to the wallet
     receive eth from plain transactions
     calldata:
      1.    Function selector (first 4 bytes): identifies which function
            should be called.
      2.    Encoded arguments: the parameters passed to that
            function.
     receive:
       ●    The contract receives ETH.
       ●    The transaction contains empty calldata (no function call or
            additional data).
     fallback
       ●    A transaction calls a function that does not exist in the
            contract.
       ●    The transaction contains calldata that does not match any
            existing function.
     receive() is a function that gets priority over fallback() when
     a calldata is empty. But fallback gets precedence over receive when
     calldata does not fit a valid function signature.
*[embedded images: img-011-022.png (2048x732), img-011-023.png (296x887), img-011-024.png (415x144)]*

## Page 12 — OO when using the resources cost!
    OO when using the resources cost!
     //SPDX-License-Identifier: MIT                                 //SPDX-License-Identifier: MIT
     pragma solidity 0.8.15;                                        pragma solidity 0.8.15;
     contract PaymentReceived {                                     contract Wallet2 {
       address public from;                                                 struct PaymentReceivedStruct {
       uint public amount;                                                  address from;
                                                                            uint amount;
          constructor(address _from, uint _amount) {                        }
            from = _from;
            amount = _amount;                                                PaymentReceivedStruct public payment;
          }
     }                                                                       function payContract() public payable {
                                                                             payment = PaymentReceivedStruct(msg.sender, msg.value);
     contract Wallet {                                                       }
       PaymentReceived public payment;                              }
          function payContract() public payable {
            payment = new PaymentReceived(msg.sender, msg.value);
          }
     }
         1.    GAS ? (3X)                                               1.     GAS?
         2.    Create a new contract “PaymentReceived”,                 2.     You can directly interact with the payment
               then links it                                                   public getter function without interacting with
         3.    interact with PaymentReceived                                   a separate contract
*[embedded images: img-012-025.png (2048x732), img-012-026.png (225x225)]*

## Page 13 — Gas Optimization in Ethereum Smart Contracts: 10 Best Practices
    Gas Optimization in Ethereum Smart Contracts: 10 Best Practices
      ●   https://docs.soliditylang.org/en/latest/types.html
      ●   https://www.freecodecamp.org/news/what-are-solidity-modifiers/
      ●   https://github.com/harendra-shakya/solidity-gas-optimization
*[embedded images: img-013-027.png (2048x732), img-013-028.png (225x225)]*

## Page 14 — function foo() public pure returns (uint) {
    function foo() public pure returns (uint) {
      uint[] memory numbers = new uint[](3);
      numbers[0] = 10;
      numbers[1] = 20;
      numbers[2] = 30;
        return numbers[0];
    }
                                                  contract Example {
                                                    uint public counter; // storage
                                                      function increment() public {
                                                        counter += 1;
                                                      }
                                                  }
*[embedded images: img-014-029.png (2048x732), img-014-030.png (225x225), img-014-031.png (720x405), img-014-032.png (720x405), img-014-033.png (720x1018)]*

## Page 15 — Public vs External costs
                                                                                           Public vs External costs
                                                                                                ●   public - all can access
                                                                                                ●   external - Cannot be accessed
                                                                                                    internally, only externally
                                                                                                ●   internal - only this contract and
                                                                                                    contracts deriving from it can
                                                                                                    access
                                                                                                ●   private - can be accessed only
                                                                                                    from this contract
    https://ethereum.stackexchange.com/questions/19380/external-vs-public-best-practices
*[embedded images: img-015-034.png (2048x732), img-015-035.png (666x658), img-015-036.png (225x225)]*

## Page 16 — TOKENS
    TOKENS
    In the blockchain ecosystem, a
    token is any digitally
    transferable asset between two
    people
    Fungibility is the
    interchangeability of a good or
    asset with other speciﬁc
    goods/assets of the same type.
*[embedded images: img-016-037.png (2048x732), img-016-038.png (900x806)]*

## Page 17 — An ad-hoc implementation of a coin
    An ad-hoc implementation of a coin
    https://docs.soliditylang.org/en/latest/introduction-to-smart-contracts.html#subcurrency-example
     ●   https://solidity-by-example.org/events/
     ●   https://solidity-by-example.org/events-advanced/
    Exercise: make a function to change the minter
*[embedded images: img-017-039.png (2048x732)]*

## Page 18 — The simplest stablecoin → 1EDUC :1USD
    The simplest stablecoin → 1EDUC :1USD
    uint public totalSupply; // Tracks total coins in circulation to verify 1:1   // Destroys stablecoins when a user redeems them for ﬁat
                                                                                  // Allows users to burn their own coins, or the minter
                                                                                  // to burn redeemed coins
                                                                                     function burn(address from, uint amount) public {
    function mint(address receiver, uint amount) public {                              if (msg.sender != minter && msg.sender != from) revert Unauthorized();
        require(msg.sender == minter);                                                 if (amount > balances[from]) revert InsuﬃcientBalance(amount, balances[from]);
        totalSupply += amount;                                                          balances[from] -= amount;
        balances[receiver] += amount;                                                   totalSupply -= amount;
        emit Minted(receiver, amount);                                                  emit Burned(from, amount);
      }                                                                             }
         burn(address from, uint amount): Removes tokens from circulation when someone cashes out for fiat. Without a burn
         mechanism, redeemed tokens would remain in circulation and break the 1:1 peg.
         totalSupply: Essential for stablecoin transparence: anyone can check totalSupply on-chain and verify it matches the off-chain
         reserve balance.
         Minted and Burned events: Allows off-chain accounting systems and block explorers to track supply changes in real time
*[embedded images: img-018-040.png (2048x732)]*

## Page 19 — Smart Contract
    Smart Contract
           Usually dealing with signiﬁcant economic value
            ○ Guarantee of performance
            ○ Bugs and errors might have serious consequences
*[embedded images: img-019-041.png (2048x732), img-019-042.png (547x365)]*

## Page 20 — 2016 ETHEREUM INCIDENT
    2016 ETHEREUM INCIDENT
                                                                                            11.5M ETH
    DAO Failure                                                                      Raised in early ICO $1B valuation)
       Early ICO Initial Coin Offer) Pioneer: First major Ethereum investment
       fund raising 11.5M ETH $1B.
       Unaudited Code: Slock.it creators overlooked a critical money-draining
       vulnerability.
       Reentrancy Flaw: Smart contract checked balances after sending
       funds.
       Attacker Control: Hackers drained massive ETH reserves, threatening
       network stability.
       Ethereum Hardfork: Foundation intervened to rescue investors,             THE DAO TOKEN EMBLEM
       creating Ethereum Classic.
*[embedded images: img-020-043.png (2048x732), img-020-044.png (281x281), img-020-045.png (281x281), img-020-046.png (161x181), img-020-047.png (161x181)]*

## Page 21 — Reentrancy
    Reentrancy
                                                                                                                                                1. Setup: Victims deposit 10 ETH into
                                                                                         contract Attack {                                      EtherStore.
      contract EtherStore {                                                                EtherStore public etherStore;                        2. Initial Call: The attacker calls
        mapping(address => uint) public balances;                                                                                               attack() with 1 ETH, which deposits 1
                                                                                             constructor(address _etherStoreAddress) {
                                                                                               etherStore = EtherStore(_etherStoreAddress);     ETH and calls withdraw().
          function deposit() public payable {                                                                                                   3. The Loop: EtherStore checks that
            balances[msg.sender] += msg.value;                                               }
                                                                                                                                                the attacker has 1 ETH and sends it via
          }                                                                                  // Triggered automatically whenever                .call{value: bal}("").
                                                                                             // this contract receives ETH                      4. Reentrancy: Receiving ETH triggers
          function withdraw() public {                                                       receive() external payable {                       the attacker's receive() function,
            uint bal = balances[msg.sender];                                                    if (address(etherStore).balance >= 1 ether) {   which immediately calls
            require(bal > 0);                                                                      // Re-enters before balance is set to 0
                                                                                                                                                etherStore.withdraw() again.
                                                                                                   etherStore.withdraw();
                                                                                                }                                               Because balances[msg.sender] =
              // 1. Sends ETH before updating state (VULNERABILITY)                                                                             0 hasn't run yet, EtherStore still thinks
              (bool sent, ) = msg.sender.call{value: bal}("");                               }
                                                                                                                                                the attacker has 1 ETH and sends
              require(sent, "Failed to send Ether");                                         function attack() external payable {               another 1 ETH.
                                                                                               require(msg.value >= 1 ether);                   5. Drain: This loop repeats until
              // 2. Balance is updated too late                                                etherStore.deposit{value: 1 ether}();            EtherStore is empty, at which point
              balances[msg.sender] = 0;                                                        etherStore.withdraw();                           the call stack unwinds and
          }                                                                                  }
                                                                                                                                                balances[msg.sender] = 0
      }                                                                                  }
                                                                                                                                                executes.
                                           https://www.cyfrin.io/glossary/re-entrancy-hack-solidity-code-example
*[embedded images: img-021-058.png (2048x732), img-021-059.png (512x512), img-021-060.png (512x512), img-021-061.png (512x512), img-021-062.png (512x512)]*

## Page 22 — Fix Reentrancy
    Fix Reentrancy
    function withdraw() public {
      uint bal = balances[msg.sender];
      require(bal > 0);
        // 1. Eﬀect: Update balance FIRST
        balances[msg.sender] = 0;
        // 2. Interaction: Send ETH LAST
        (bool sent, ) = msg.sender.call{value: bal}("");
        require(sent, "Failed to send Ether");
    }
*[embedded images: img-022-063.png (2048x732), img-022-064.png (727x700)]*

## Page 23 — Need for standards/libraries in Smart Contract
    Need for standards/libraries in Smart Contract
        ●   Guarantee of performance
        ●   Minimize the risk of bugs and errors
        ●   Interoperability
*[embedded images: img-023-065.png (2048x732)]*

## Page 24 — A library for secure smart contract development.
    A library for secure smart contract development.
     https://github.com/OpenZeppelin/openzeppelin-contracts
     import "@openzeppelin/contracts@4.4.0/token/ERC20/ERC20.sol";
*[embedded images: img-024-066.png (2048x732), img-024-067.png (1454x653)]*

## Page 25 — Fungible Tokens: ERC20
    Fungible Tokens: ERC20
    https://docs.openzeppelin.com/contracts/5.x/erc20
    note: smart contrast works only on integers → decimals
*[embedded images: img-025-068.png (2048x732), img-025-069.png (313x313)]*

## Page 26 — Exercise: implement the subcurrency functionalities compliant with ERC20 standard
    Exercise: implement the subcurrency functionalities compliant with ERC20 standard
*[embedded images: img-026-070.png (2048x732)]*

## Page 27
*[embedded images: img-027-071.png (2048x732), img-027-072.png (1416x881)]*

## Page 28 — https://sepolia.etherscan.io/address/0x4e3B6bfd8A5A1EB20e1928483158BD4943dF0060
    https://sepolia.etherscan.io/address/0x4e3B6bfd8A5A1EB20e1928483158BD4943dF0060
*[embedded images: img-028-073.png (2048x732), img-028-074.png (1416x881)]*

## Page 29 — NFT
    NFT
*[embedded images: img-029-075.png (2048x732), img-029-076.png (750x360)]*

## Page 30 — https://www.cryptokitties.co/catalogue/cryptokitties
    https://www.cryptokitties.co/catalogue/cryptokitties
    https://boredapeyachtclub.com/
*[embedded images: img-030-077.png (2048x732), img-030-078.png (700x1222), img-030-079.png (387x516)]*

## Page 31
*[embedded images: img-031-080.png (2048x732), img-031-081.png (1800x1200), img-031-082.png (1800x1200)]*

## Page 32 — https://blog.aelf.com/posts/testnet-vs-mainnet-guide-tokens
    https://blog.aelf.com/posts/testnet-vs-mainnet-guide-tokens
*[embedded images: img-032-083.png (2048x732), img-032-084.png (1400x788)]*

## Page 33 — https://www.alchemy.com/faucets/ethereum-sepolia
     https://www.alchemy.com/faucets/ethereum-sepolia
    https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a91765346e11713cb04930
*[embedded images: img-033-085.png (2048x732), img-033-086.png (1053x921), img-033-087.png (1246x694), img-033-088.png (647x270), img-033-089.png (634x405)]*

## Page 34 — https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a91765346e1171
    https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a91765346e11713cb04
    930
*[embedded images: img-034-090.png (2048x732), img-034-091.png (1385x725), img-034-092.png (438x658)]*

## Page 35 — You might need to reload remix to make it visible
    You might need to reload remix to make it visible
*[embedded images: img-035-093.png (2048x732), img-035-094.png (520x689), img-035-095.png (425x711), img-035-096.png (337x242)]*

## Page 36
*[embedded images: img-036-097.png (2048x732), img-036-098.png (1024x435)]*

## Page 37 — Non-fungible tokens: ERC 721
    Non-fungible tokens: ERC 721
    https://docs.openzeppelin.com/contracts/5.x/erc721
*[embedded images: img-037-099.png (2048x732), img-037-100.png (313x313)]*

## Page 38 — Smart contract: defines ownership and rules (on-chain).
    Smart contract: defines ownership and rules (on-chain).
    Metadata: describes the NFT (off-chain, usually immutable).
    Image / asset: the actual digital content referenced by metadata.
    https://devpost.com/software/nft-me
*[embedded images: img-038-101.png (2048x732), img-038-102.png (1740x976), img-038-103.png (422x659), img-038-104.png (422x659), img-038-105.png (352x709)]*

## Page 39 — Why not storing in-chain
    Why not storing in-chain
    A kilobyte of data is 640k gas
    It might be too expensive
*[embedded images: img-039-106.png (2048x732)]*

## Page 40 — https://gateway.pinata.cloud/ipfs/bafybeia3edcn2jdvr6f
    https://gateway.pinata.cloud/ipfs/bafybeia3edcn2jdvr6f
    srwxcy5knjawbhe472c4hhgvaco2eevdogbxyeu/                 h(content1) mod 6
      Address vs Content                                     h(content2) mod 6
*[embedded images: img-040-107.png (2048x732), img-040-108.png (2048x1066), img-040-109.png (2048x1066)]*

## Page 41
*[embedded images: img-041-110.png (2048x732), img-041-111.png (860x313), img-041-112.png (860x313)]*

## Page 42 — https://sepolia.etherscan.io/tx/0x3510e6b9f1f11c03675e1d962e616b21c4219d88c2b4af58f4ca0192
    https://sepolia.etherscan.io/tx/0x3510e6b9f1f11c03675e1d962e616b21c4219d88c2b4af58f4ca01922e768c30
    https://sepolia.etherscan.io/address/0x0a9214f219a97483b19b8ce0a84b06111f4cc064
*[embedded images: img-042-113.png (2048x732), img-042-114.png (321x159), img-042-115.png (368x757)]*

## Page 43 — Can you clone an NFT?
    Can you clone an NFT?
    You can replicate references, not ownership:
     1. Copy the metadata
          Duplicate the JSON ﬁle (or reuse the same URI).
     2.   Reuse or copy the asset
          Point to the same image (e.g. IPFS hash) or upload a copy.
     3.   Deploy a new smart contract
          A diﬀerent contract address = a diﬀerent NFT collection.
     4.   Mint a new token
          The new tokenId + new contract makes it a distinct NFT.
*[embedded images: img-043-116.png (2048x732)]*

## Page 44 — Voting
    Voting
    https://docs.soliditylang.org/en/latest/solidity-by-example.html#voting
    The constructor gets in input an array of proposal names as bytes32
    https://www.devoven.com/encoding/string-to-bytes32
    [OptionA,Option B]
    [
        "0x4f7074696f6e4100000000000000000000000000000000000000000000000000",
        "0x4f7074696f6e4200000000000000000000000000000000000000000000000000"
    ]
    proposals are public, to access use the index, as well for the voters
    weight = # of delegations received
*[embedded images: img-044-117.png (2048x732), img-044-118.png (670x611)]*

## Page 45 — https://chain.link/education-hub/blockchain-voting-for-elections
    https://chain.link/education-hub/blockchain-voting-for-elections
*[embedded images: img-045-119.png (2048x732), img-045-120.png (779x692)]*

## Page 46 — AUCTION
                  AUCTION
       2$                             2$
    my offer is             i know offer such that
    hash(offer)             hash(offer)
*[embedded images: img-046-121.png (2048x732), img-046-122.png (100x105), img-046-123.png (100x105), img-046-124.png (100x105), img-046-125.png (100x105)]*

## Page 47
*[embedded images: img-047-126.png (2048x732), img-047-127.png (313x313)]*

## Page 48 — ZKP in Solidity
    ZKP in Solidity
*[embedded images: img-048-128.png (2048x732), img-048-129.png (640x520), img-048-130.png (640x520)]*

## Page 49
*[embedded images: img-049-131.png (2048x732), img-049-132.png (795x715)]*
