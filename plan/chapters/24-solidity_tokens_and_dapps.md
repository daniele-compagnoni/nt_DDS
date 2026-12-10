# Chapter 24 — Solidity, Tokens and Decentralised Applications

- **Status:** written   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch24_solidity_tokens_and_dapps.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch23
- **Target size:** ~18 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 48 lecture slides/pages. Fewer than 12 is almost certainly incomplete; more than 26 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B04S` pages/slides **1-49** — Solidity examples, gas optimisation, tokens ERC20/721, voting, auction, ZKP in Solidity *(file: `material/4.1 Smart Contracts in Solidity.pdf`)*
- `B07` pages/slides **1-14** — from Web2 to Web3, wallets, faucets, Remix, serving a DApp front-end *(file: `material/8 WEB3.pdf`)*

## Learning objectives (to reproduce in the `objectives` box; refine after reading the sources)

- Read and write basic Solidity contracts (storage, functions, visibility, payable, events, modifiers)
- Reason about gas costs (public vs external, storage vs memory)
- Explain fungible (ERC20) and non-fungible (ERC721) tokens and implement a subcurrency
- Understand the voting and auction examples and NFT storage trade-offs (address vs content)
- Describe the Web2 -> Web3 shift and the DApp stack: wallet, node provider, faucet, testnet, Remix

## Required section structure

Use this as the skeleton; you may split or reorder when the pedagogy needs it, but every item must be covered. Do **not** follow slide order blindly.

1. **Tools** — Solidity, Remix, remixd, development workflow
2. **Solidity by examples** — storage, the wallet example, sending Ether, OO and resource cost, gas optimisation, public vs external
3. **Tokens** — subcurrency example, OpenZeppelin, ERC20, exercise, testnet vs mainnet, faucets, Etherscan Sepolia
4. **NFTs and ERC721** — ownership and rules in contract, why not store in chain, address vs content, cloning an NFT, CryptoKitties
5. **Voting and auction** — Solidity-by-example contracts, walk-through, security considerations
6. **Web2 vs Web3** — architecture comparison, connecting a wallet, getting coins from a faucet, Rootstock testnet explorer, Remixd + local http server
7. **ZKP in Solidity (teaser)** — verifier contract (link to ch25)
8. **Chapter summary**, **Review questions**, **True/False**, **Exercises**, **Solutions** (mandatory end matter — see CLAUDE.md §6)

## Required artefacts

- Annotated Solidity listings (listings package, language=Solidity)
- table: ERC20 vs ERC721 interface
- Gas optimisation checklist
- Web2 vs Web3 comparison table

## Figures plan

Default: redraw in TikZ (`style/tikz-ds.sty`). Extract only screenshots/photos/charts via `tools/figure.py`.

- [x] TikZ: DApp architecture (browser, wallet, node, contract)
- [x] extract: screenshots of Remix/Etherscan when informative

## Beyond the slides (the notes must be more complete than the lectures)

- Brief explanation of checks-effects-interactions
- Add intuition, motivation, a worked example for every algorithm/definition, proofs the slides skip, comparison tables, common mistakes, and an *Exam focus* box.
- Anything not supported by the course material must be marked as extra background (`remark` box titled *Beyond the course*) and be factually safe.

## Exam focus

Read/complete a Solidity contract; explain token standards; Web3 architecture.

## Exercise seeds (turn each into a full, numbered `exercise` + `solution`; add new ones to reach the minimums in CLAUDE.md §6)

- Implement the subcurrency exercise (B04S s17)
- Explain ERC721 ownership model
- Find the bug in a given contract (re-entrancy)
- Why store NFT metadata off-chain?

## Cross-references

Forward/backward links to: ch23, ch25

## Coverage checklist (auto-generated from the slide titles; tick when the concept is fully covered in the chapter)

- [x] `B04S` s1 — Smart Contracts in Solidity
- [x] `B04S` s2 — https://soliditylang.org/
- [x] `B04S` s3 — https://remix-project.org/?lang=en
- [x] `B04S` s4 — https://ethereum-blockchain-developer.com/
- [x] `B04S` s5 — Remixd : give the Remix IDE access to a folder on your computer
- [x] `B04S` s6 — Storage Example
- [x] `B04S` s7 — Up to now
- [x] `B04S` s8 — Wrap up: The Wallet Example
- [x] `B04S` s9 — Send Ether to the wallet
- [x] `B04S` s10 — OO when using the resources cost!
- [x] `B04S` s11 — Gas Optimization in Ethereum Smart Contracts: 10 Best Practices
- [x] `B04S` s12 — Public vs External costs
- [x] `B04S` s13 — Subcurrency Example
- [x] `B04S` s14 — TOKENS
- [x] `B04S` s15 — A library for secure smart contract development.
- [x] `B04S` s16 — Fungible Tokens: ERC20
- [x] `B04S` s17 — Exercise: implement the subcurrency functionalities compliant with ERC20 standar
- [x] `B04S` s18 — (untitled / figure only)
- [x] `B04S` s19 — https://www.cryptokitties.co/catalogue/cryptokitties
- [x] `B04S` s20 — (untitled / figure only)
- [x] `B04S` s21 — https://blog.aelf.com/posts/testnet-vs-mainnet-guide-tokens
- [x] `B04S` s22 — https://www.alchemy.com/faucets/ethereum-sepolia
- [x] `B04S` s23 — https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a917
- [x] `B04S` s24-25 — (untitled / figure only)
- [x] `B04S` s26 — Non-fungible tokens: ERC 721
- [x] `B04S` s27 — Smart contract: defines ownership and rules (on-chain).
- [x] `B04S` s28 — Why not storing in-chain
- [x] `B04S` s29 — Address vs Content
- [x] `B04S` s30 — Can you clone an NFT?
- [x] `B04S` s31 — Solidity by example Voting
- [x] `B04S` s32 — AUCTION
- [x] `B04S` s33 — (untitled / figure only)
- [x] `B04S` s34 — ZKP in Solidity
- [x] `B07` s1 — From Web2.0 to Web3.0
- [x] `B07` s2 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [x] `B07` s3-6 — Web2
- [x] `B07` s7 — Connect the wallet
- [x] `B07` s8 — Get coins from faucet
- [x] `B07` s9 — https://explorer.testnet.rootstock.io/address/0x4b0dac5616574bee18cb60e78f59b97b
- [x] `B07` s10 — Remixd
- [x] `B07` s11-12 — python3 -m http.server
- [x] `B07` s13-14 — Web3

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- Outline: tools; Solidity by examples (storage, wallet, receive/fallback, contract-vs-struct, visibility, gas checklist, re-entrancy/CEI); tokens (Coin, ERC20, testnet/faucet/Sepolia); NFTs (ERC721, three layers, address vs content, cloning); ballot + blind auction; Web2 vs Web3 (DApp stack, Rootstock session, JS front-end); end matter (8 exercises).
- Slide errors/ambiguities: B04S s11 (gas best practices) has only links, checklist table built from standard knowledge (flagged Beyond the course in the remark/table caption); s12 public/external 496 vs 261 gas figures come from an old compiler (0.4.12), noted. s31/s32 (voting, auction) contain no code on the slides: Ballot is the Solidity-docs contract, BlindAuction is a simplified commit-reveal contract written by the author (not compiled: solc unavailable; traced by hand). s23 Etherscan fee check: 21000 x 2.000000034 gwei = 0.000042000000714 ETH, consistent.
- Omitted deliberately: URL lists, OpenZeppelin/Remix tutorial menu screenshots (s16, s26, s33), generic NFT infographic (s18, s20, kept as prose), personal photos (s27).
- Figures all redrawn in TikZ; no raster extraction (Etherscan/faucet screenshots have tiny text; REGISTRY untouched).
- Chapter is ~27 pages (above target 18+25%) because of listings; trimmed end matter once. Solidity code not compiled (no solc here): reviewer should check listings in Remix.
- Cross-chapter: references only chapter labels (ch:smart_contracts_and_ethereum, ch:blockchain_building_blocks, ch:zero_knowledge_proofs). cref has no format for lstlisting, so listings are referenced with Listing~\ref.

### Review 2026-11-13
Method: re-read B04S/B07 digests and slide images (s12, 22-25, 29, 32-34; B07 s3-9, 13-14); compiled every Solidity listing with solc 0.8.26 (and 0.8.15 for the 0.8.15 pragma, 0.4.26 for the old Test contract) via py-solc-x with OpenZeppelin 5 from npm: all compile (fragments compiled with a pragma / with VulnerableBank prepended; `test`/`test2` need `pure` and calldata/memory on modern compilers, already flagged as old-compiler code). Recomputed: 21000 x 2.000000034 gwei = 0.000042000000714 ETH; 32 x 20000 = 640000 gas/KB; 50 KB = 1600 slots = 3.2e7 gas; sha256("cat.png")/("dog.png") mod 6 = 1/0 (prefixes correct); ballot trace (X0,Y2,Z3, winner Z) and re-entrancy trace (11 withdrawals, 11 ETH taken) correct; fee exercises correct. Lint 0 errors/0 warnings; private build clean (only cross-chapter refs undefined in the partial build).
- (no ERROR found)
- WARN: Ballot (Solidity-docs contract) and BlindAuction (author's own design, not from the course) are NOT in the slides; both compile and were traced by hand, but BlindAuction is unaudited: an unrevealed or mistyped opening locks the deposit (stated), `auctionEnd` uses `transfer` to the beneficiary. Treat as illustrative.
- WARN: Fig. fig:ch24-dapp draws chain->IPFS; in the course figure (B07 s13-14) IPFS/Swarm is linked to the front-end and the provider, and The Graph to the front-end and the chain. Harmless; redraw if time allows.
- WARN: T/F 11 (re-entrancy "only if state updated after the call") is true for the classic single-function attack; cross-function re-entrancy also relies on stale state, so keep the answer as is, but do not extend it to "re-entrancy impossible when CEI is used with other shared state".
- NIT: Exercise 'offchain' calls a 46-byte IPFS URI; a CIDv0 is 46 characters, "ipfs://"+CID is 53 bytes; both need 2 slots, conclusion unchanged.
- NIT: slide 9 says fallback "gets precedence" for non-matching calldata: consistent with the chapter (receive only for empty calldata).
- Length: ~26 pp vs 18 target; the excess is listings and 8 exercises; no clear padding found, not trimmed.
- Fixed directly: none needed in ch24.
Status set to reviewed.

## Material update 26/11/2026 (new PDF `4.1 Smart Contracts in Solidity.pdf`; the coverage list and log above use the OLD slide numbers)

- [x] p8 events and transaction logs; p11 calldata, receive/fallback (already covered, selector sentence added)
- [x] p14 memory versus storage; p17-18 stablecoin (mint, burn, totalSupply, events)
- [x] p19-20 why care is needed, the DAO; p21-22 EtherStore/Attack re-entrancy and fix (no longer Beyond the course)
- [x] p23-24 reasons for standards and libraries; p35 WalletConnect; p47, p49 Circom tutorials (one sentence)
- [x] p36, p39, p44 (NFT flows, on-chain cost, voting) already covered

Log:
- Slide issue p20: "~$1B valuation" for the DAO sale looks wrong; only the ETH amount is quoted.
- p18: the burn function lets the minter destroy any holder's coins; pointed out as a pitfall.
- p22: the auditor-salary screenshot is omitted as not examinable.


## Review 2026-11-26 (independent review of the material update)

Method: all new pages B04S 1-49 and B07 1-14 viewed on contact sheets; new listings compiled with solc 0.8.26; stablecoin, EtherStore, ballot traces and T/F answers re-derived; deployment fee recomputed (8165499 gas x 1.500000017 gwei = 0.012248248638813483 ETH, exact).

Fixed in this review:
- ERROR: `lst:ch24-memsto` did not compile (file-level `public` function); `foo` moved inside the contract.
- ERROR: Fig. `fig:ch24-dapp` drew chain->IPFS; now IPFS is linked to front-end and provider, indexer to front-end and chain (B07 p13-14).
- ERROR: SC.html described as calling `set`/`get`; the page uses the Remix template's `store`/`retrieve` (B07 p12).
- WARN: custom `modifier` never explained although `onlyOwner` is used (objective of the brief; B04S p13 link): paragraph added.
- WARN: T/F 14 ("re-entrancy possible only if Ether is sent before the update", answered True with a hedge) is false in general; replaced by an unambiguous item on EtherStore.
- WARN: re-entrancy text did not say that the loot stays in `Attack` (no function to collect it), nor what `Attack` does against the fixed store; added.
- Omissions added: "3X" gas factor Wallet/Wallet2 (p12); EduCoin deployment transaction (p27-28); NFT metadata JSON with gateway URL (p41); blockchain voting benefits/challenges (p45); history of blockchain in four phases (B07 p2).
- NIT: removed "the course" from the prose.

Remaining:
- WARN: the same re-entrancy attack appears three times (ch23 Bank example and exercise; ch24 EtherStore; ch24 `exe:reentrancy`, now solvable by copying the section). Consider replacing the ch24 exercise by a cross-function or `_safeMint` hook variant.
- WARN: no review question or T/F on the DAO or on modifiers.
- WARN (from 13/11): Ballot comes from the Solidity docs, BlindAuction is the writer's own, illustrative only.
- NIT: B07 p10 `test.ts` (web3.js balance script run from Remix) not mentioned; p44 bytes32 hex example not shown.
- NIT: B07 p2 infographic places the white paper near 2009; the chapter gives 2008.
- NIT: the "Beyond the course" EVM figures (32000 + 200/byte) would give far less than 8.17M gas for the p27 deployment; the chapter quotes the explorer figure without explaining the gap (cause not established).
- NIT (cross-chapter, ch23): prose still says "the lecture's figure", "the repository of the lecture".

Gates: lint 0/0; private full build and chapter-only build clean (one pre-existing 5.7 pt overfull in the chapter-only build); figure check OK; `make print` not run (shared `build/` left alone). Length about 32 pages against a target of 18: not trimmed. Status left as set by the material update, for the author to move to `reviewed`.

**Update 10/12/2026 (2026-2027 material).** References to the removed zero-knowledge chapter replaced by a self-contained summary.
