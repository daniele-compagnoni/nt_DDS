# Chapter 24 — Solidity, Tokens and Decentralised Applications

- **Status:** not-started   <!-- not-started | drafting | written | reviewed | final -->
- **LaTeX file:** `chapters/ch24_solidity_tokens_and_dapps.tex`
- **Part 7:** Blockchain and Web3
- **Prerequisites (read their text first):** ch23
- **Target size:** ~18 pages (A4, 11 pt, incl. ~6 pages of end matter); covers 48 lecture slides/pages. Fewer than 12 is almost certainly incomplete; more than 26 means padding.

## Sources (read the digests in `sources/<ID>/text.md`, then LOOK at the page renders / images for every figure, table and formula)

- `B04S` pages/slides **1-34** — Solidity examples, gas optimisation, tokens ERC20/721, voting, auction, ZKP in Solidity *(file: `material/DDS-4.5-Smart_Contracts_In_Solidity.pptx`)*
- `B07` pages/slides **1-14** — from Web2 to Web3, wallets, faucets, Remix, serving a DApp front-end *(file: `material/DDS-7-Web_3.pptx`)*

## Learning objectives (to reproduce in the `learningobjectives` box; refine after reading the sources)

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

- [ ] TikZ: DApp architecture (browser, wallet, node, contract)
- [ ] extract: screenshots of Remix/Etherscan when informative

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

- [ ] `B04S` s1 — Smart Contracts in Solidity
- [ ] `B04S` s2 — https://soliditylang.org/
- [ ] `B04S` s3 — https://remix-project.org/?lang=en
- [ ] `B04S` s4 — https://ethereum-blockchain-developer.com/
- [ ] `B04S` s5 — Remixd : give the Remix IDE access to a folder on your computer
- [ ] `B04S` s6 — Storage Example
- [ ] `B04S` s7 — Up to now
- [ ] `B04S` s8 — Wrap up: The Wallet Example
- [ ] `B04S` s9 — Send Ether to the wallet
- [ ] `B04S` s10 — OO when using the resources cost!
- [ ] `B04S` s11 — Gas Optimization in Ethereum Smart Contracts: 10 Best Practices
- [ ] `B04S` s12 — Public vs External costs
- [ ] `B04S` s13 — Subcurrency Example
- [ ] `B04S` s14 — TOKENS
- [ ] `B04S` s15 — A library for secure smart contract development.
- [ ] `B04S` s16 — Fungible Tokens: ERC20
- [ ] `B04S` s17 — Exercise: implement the subcurrency functionalities compliant with ERC20 standar
- [ ] `B04S` s18 — (untitled / figure only)
- [ ] `B04S` s19 — https://www.cryptokitties.co/catalogue/cryptokitties
- [ ] `B04S` s20 — (untitled / figure only)
- [ ] `B04S` s21 — https://blog.aelf.com/posts/testnet-vs-mainnet-guide-tokens
- [ ] `B04S` s22 — https://www.alchemy.com/faucets/ethereum-sepolia
- [ ] `B04S` s23 — https://sepolia.etherscan.io/tx/0x080a105db508f6d326450c531909f2968a75832f41a917
- [ ] `B04S` s24-25 — (untitled / figure only)
- [ ] `B04S` s26 — Non-fungible tokens: ERC 721
- [ ] `B04S` s27 — Smart contract: defines ownership and rules (on-chain).
- [ ] `B04S` s28 — Why not storing in-chain
- [ ] `B04S` s29 — Address vs Content
- [ ] `B04S` s30 — Can you clone an NFT?
- [ ] `B04S` s31 — Solidity by example Voting
- [ ] `B04S` s32 — AUCTION
- [ ] `B04S` s33 — (untitled / figure only)
- [ ] `B04S` s34 — ZKP in Solidity
- [ ] `B07` s1 — From Web2.0 to Web3.0
- [ ] `B07` s2 — SOURCE: https://intellipaat.com/blog/wp-content/uploads/2022/02/History-of-Block
- [ ] `B07` s3-6 — Web2
- [ ] `B07` s7 — Connect the wallet
- [ ] `B07` s8 — Get coins from faucet
- [ ] `B07` s9 — https://explorer.testnet.rootstock.io/address/0x4b0dac5616574bee18cb60e78f59b97b
- [ ] `B07` s10 — Remixd
- [ ] `B07` s11-12 — python3 -m http.server
- [ ] `B07` s13-14 — Web3

## Writer's log (decisions, slide ambiguities/errors found, things to ask the professor)

- (empty)
