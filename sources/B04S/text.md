## Slide 1 — Smart Contracts in Solidity
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2
- https://soliditylang.org/
- code: https://github.com/andreavitaletti/solidity
*[images: s002_k1.png (1085x555), s002_k2.png (512x512)]*

## Slide 3
- https://remix-project.org/?lang=en
*[images: s003_k1.png (1249x496)]*

## Slide 4
- https://ethereum-blockchain-developer.com/
- https://remix.ethereum.org
*[images: s004_k1.png (496x552), s004_k2.png (526x897)]*

## Slide 5 — Remixd : give the Remix IDE access to a folder on your computer
- remixd -s <absolute-path-to-the-shared-folder> --remix-ide https://remix.ethereum.org
*[images: s005_k1.png (535x412), s005_k2.png (981x631)]*

## Slide 6 — Storage Example
- https://docs.soliditylang.org/en/latest/introduction-to-smart-contracts.html#storage-example
- Exercise: modify the storage to allow modification if and only if at least 5 wei are provided (i.e. receive eth from function call):
- hint payable and  msg.value (see The Payable Modifier)
- hint use require
- Exercise: modify the storage to handle a structure containing a field address and an amount expressed as a unit (hint struct)
- hint: struct
- Exercise: modify storage to store a list of addresses
- hint mapping

## Slide 7 — Up to now
- git log --oneline
- 750bc48 (HEAD -> master) mapping of struct
- 712c625 array of struct
- d105cd5 use of the struct to store a name and an amount
- 1f42b1f use of revert to check conditions and notify users
- 5317a38 use payable and  msg.value note that no feedback to the user
- 599ec0d Original storage available on remix
- https://github.com/andreavitaletti/solidity/commits
- git reset and git revert
- git show 5317a38:storage.sol

## Slide 8 — Wrap up: The Wallet Example
- // SPDX-License-Identifier: MIT
- pragma solidity ^0.8.0;
- contract SimpleWallet {
- address public owner;
- constructor() {
- owner = msg.sender; // Set contract deployer as the owner
- }
- // Allow contract to receive Ether
- receive() external payable {}
- // Fallback function (for non-empty calldata)
- fallback() external payable {}
- // Get wallet balance
- function getBalance() public view returns (uint256) {
- return address(this).balance;
- }
- // Send Ether to another address
- function sendEther(address payable _to, uint256 _amount) public {
- require(msg.sender == owner, "Not the owner");
- require(address(this).balance >= _amount, "Insufficient balance");
- (bool sent, ) = _to.call{value: _amount}("");
- require(sent, "Failed to send Ether");
- }
- // Change owner
- function changeOwner(address _newOwner) public {
- require(msg.sender == owner, "Not the owner");
- owner = _newOwner;
- }
- }
- Anyone can send Ether to the wallet (receive() and fallback() handle it).
- Only the owner can send Ether from the wallet.
- The owner can transfer ownership to another address.
- getBalance() shows the contract’s current balance.

## Slide 9 — Send Ether to the wallet
- receive eth from plain transactions
- // Allow contract to receive Ether
- receive() external payable {}
- // Fallback function (for non-empty calldata)
- fallback() external payable {}
- receive() is a function that gets priority over fallback() when a calldata is empty. But fallback gets precedence over receive when calldata does not fit a valid function signature.
*[images: s009_k1.png (296x887), s009_k2.png (786x205)]*

## Slide 10 — OO when using the resources cost!
- //SPDX-License-Identifier: MIT
- pragma solidity 0.8.15;
- contract PaymentReceived {
- address public from;
- uint public amount;
- constructor(address _from, uint _amount) {
- from = _from;
- amount = _amount;
- }
- }
- contract Wallet {
- PaymentReceived public payment;
- function payContract() public payable {
- payment = new PaymentReceived(msg.sender, msg.value);
- }
- }
- //SPDX-License-Identifier: MIT
- pragma solidity 0.8.15;
- contract Wallet2 {
- struct PaymentReceivedStruct {
- address from;
- uint amount;
- }
- PaymentReceivedStruct public payment;
- function payContract() public payable {
- payment = PaymentReceivedStruct(msg.sender, msg.value);
- }
- }
- GAS ?
- Create a new contract “PaymentReceived”, then links it
- interact with PaymentReceived
- GAS?
- You can directly interact with the payment public getter function without interacting with a separate contract
*[images: s010_k1.png (225x225)]*

## Slide 11 — Gas Optimization in Ethereum Smart Contracts: 10 Best Practices
- https://docs.soliditylang.org/en/latest/types.html
- https://www.freecodecamp.org/news/what-are-solidity-modifiers/
- https://github.com/harendra-shakya/solidity-gas-optimization
*[images: s011_k1.png (225x225)]*

## Slide 12 — Public vs External costs
- https://ethereum.stackexchange.com/questions/19380/external-vs-public-best-practices
- public - all can access
- external - Cannot be accessed internally, only externally
- internal - only this contract and contracts deriving from it can access
- private - can be accessed only from this contract
*[images: s012_k1.png (666x658), s012_k2.png (225x225)]*

## Slide 13 — Subcurrency Example
- https://docs.soliditylang.org/en/latest/introduction-to-smart-contracts.html#subcurrency-example
- https://solidity-by-example.org/events/
- https://solidity-by-example.org/events-advanced/
- Exercise: make a function to change the minter

## Slide 14 — TOKENS
- In the blockchain ecosystem, a token is any digitally transferable asset between two people
- Fungibility is the interchangeability of a good or asset with other specific goods/assets of the same type.
*[images: s014_k1.png (900x806)]*

## Slide 15 — A library for secure smart contract development.
- https://github.com/OpenZeppelin/openzeppelin-contracts
- import "@openzeppelin/contracts@4.4.0/token/ERC20/ERC20.sol";
*[images: s015_k1.png (1454x653)]*

## Slide 16 — Fungible Tokens: ERC20
- https://docs.openzeppelin.com/contracts/5.x/erc20
- note: smart contrast works only on integers → decimals
*[images: s016_k1.png (313x313)]*

## Slide 17
- Exercise: implement the subcurrency functionalities compliant with ERC20 standard

## Slide 18
*[images: s018_k1.png (750x360)]*

## Slide 19
- https://www.cryptokitties.co/catalogue/cryptokitties
- https://boredapeyachtclub.com/
*[images: s019_k1.png (700x1222)]*

## Slide 20
*[images: s020_k1.png (1800x1200)]*

## Slide 21
- https://blog.aelf.com/posts/testnet-vs-mainnet-guide-tokens
*[images: s021_k1.png (1400x788)]*

## Slide 22 — https://www.alchemy.com/faucets/ethereum-sepolia
- https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a91765346e11713cb04930
*[images: s022_k1.png (1053x921), s022_k2.png (1246x694), s022_k3.png (647x270), s022_k4.png (634x405)]*

## Slide 23 — https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a91765346e11713cb04930
*[images: s023_k1.png (1385x725), s023_k2.png (438x658)]*

## Slide 24
*[images: s024_k1.png (520x689), s024_k2.png (425x711), s024_k3.png (337x242)]*

## Slide 25
*[images: s025_k1.png (1024x435)]*

## Slide 26 — Non-fungible tokens: ERC 721
- https://docs.openzeppelin.com/contracts/5.x/erc721
*[images: s026_k1.png (313x313)]*

## Slide 27
- Smart contract: defines ownership and rules (on-chain).
- Metadata: describes the NFT (off-chain, usually immutable).
- Image / asset: the actual digital content referenced by metadata.
- https://devpost.com/software/nft-me
*[images: s027_k1.png (1740x976), s027_k2.png (422x659), s027_k3.png (352x709)]*

## Slide 28 — Why not storing in-chain
- A kilobyte of data is 640k gas
- It might be too expensive

## Slide 29 — Address vs Content
- h(content1) mod 6
- h(content2) mod 6
*[images: s029_k1.png (2048x1066)]*

## Slide 30 — Can you clone an NFT?
- An NFT clone is created by replicating references, not ownership:
- Copy the metadata Duplicate the JSON file (or reuse the same URI).
- Reuse or copy the asset Point to the same image (e.g. IPFS hash) or upload a copy.
- Deploy a new smart contract A different contract address = a different NFT collection.
- Mint a new token The new tokenId + new contract makes it a distinct NFT.

## Slide 31 — Solidity by example Voting
- Solidity by example
- Voting
- https://docs.soliditylang.org/en/latest/solidity-by-example.html#voting
- The constructor gets in input an array of proposal names as bytes32 https://www.devoven.com/encoding/string-to-bytes32
- proposals are public, to access use the index, as well for the voters
- weight = # of delegations received

## Slide 32 — AUCTION
- my offer is hash(offer)
- i know offer such that hash(offer)
- 2$
- 2$
*[images: s032_k1.png (100x105), s032_k2.png (100x105)]*

## Slide 33
*[images: s033_k1.png (313x313)]*

## Slide 34 — ZKP in Solidity
*[images: s034_k1.png (640x520)]*
