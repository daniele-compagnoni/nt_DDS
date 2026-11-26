# Blockchain material update: differences and implementation plan

Analysis date: 26/11/2026. Status: **phases 0-2 implemented on 26/11/2026**; phase 3 self-check done, independent chapter reviews pending. Per-chapter logs are in the briefs.

Method: new PDFs extracted to a temporary folder, compared page by page with the old PPTX digests in `sources/B0x/`, every new page looked at on contact sheets, and the main candidate gaps searched in `chapters/ch19`–`ch25`. The contact sheets are small, so each addition must be re-read at full size before it is written. "Not in the chapter" below comes from keyword search plus reading of the relevant sections (ch20 §2–4 and ch22 read in full; others searched).

## 1. File mapping

| Id | Old file (slides) | New file (pages) | Amount of change |
|---|---|---|---|
| B00 | Intro DDS: Blockchain and Dependability | unchanged file | none |
| B01 | DDS-1-Blockchain_Intro (60) | **no replacement** | see §2 |
| B02 | DDS-2 (47) | 2. Blockchain Tech ingredients.pdf (59) | medium |
| B03 | DDS-3-Consensus (163) | 3. Consensus.pdf (183) | **large** |
| B03S | DDS-3.5 (16) | 3.5 Safety and Liveness of Bitcoin.pdf (17) | minimal |
| B04 | DDS-4 (73) | 4. Smart Contracts: Beyond transactions.pdf (69) | minimal |
| B04S | DDS-4.5 (34) | 4.1 Smart Contracts in Solidity.pdf (49) | **large** |
| B05 | DDS-5 (39) | 5 ZKP.pdf (39) | none of substance |
| B07 | DDS-7 Web 3 (14) | 8 WEB3.pdf (14) | none of substance |

## 2. Open questions (for the owner)

1. **Is a "1. Blockchain Intro" deck missing?** The old B01 was deleted and the new numbering starts at 2. Part of B01 moved into B02 (currency versus cryptocurrency, pages 52–59) and B02/B03 recap a few slides, but much of it (trust, double spending, ordering of events, classification, censorship resistance, Wüst–Gervais, smart contracts, oracles) appears nowhere new. ch19 and the oracle section of ch23 rest on it. Default: **keep all of it**.
2. **Is there a deck 6 or 7?** The files go 5 → 8. A new topic may not be downloaded yet.
3. **Material that disappeared from the new decks** (default: keep, move into `remark` boxes saying it is not in the current material):
   - Algorand termination: the three-step loop, property (C), `alg:ch22-ba` and its worked run. The new deck stops at properties (A) and (B).
   - The "below one in a trillion" committee bound of the beacon chain.
   - Algorand topology figures (more than 1600 non-relay nodes).
   Check each against the full new deck before relabelling.

## 3. Differences and actions, chapter by chapter

Page numbers refer to the **new** PDFs.

### ch22 PoS, Algorand, DAG ledgers (largest)

| New content | Pages | Action |
|---|---|---|
| Fork choice when the delay exceeds the slot: the branch with most stake-weighted votes wins | B03 113 | new subsection after slots/committees |
| Finality on Ethereum: checkpoints at epoch start, supermajority link between two checkpoints, 66% of staked ETH; why one 12 s slot is not enough | B03 114 | definition `finality-checkpoint`, timeline figure, T/F items, exercise |
| 32 ETH as a barrier to participation; liquid staking (Lido, stETH) and the concentration risk | B03 116–117 | short subsection with flow figure |
| Common coin properties: consistency, unpredictability, unbiasedness (Pr[c=b] ≥ ε) | B03 139 | definition before the agreement protocol |
| Rule names STRONG_0, STRONG_1, FALLBACK; why 2t+1; mutual exclusivity | B03 140–143 | rename rules in the core step, align lemma (A, B) |
| Coin implementation spelled out: credential = VRF_sign(sk, round‖step), argmin hash, lsb; honest and Byzantine leader cases; overlapping sets SV (marked bonus) | B03 144–147 | rewrite §"Implementing the common coin" |
| Algorand in practice: two layers, DNS run by the foundation, stake concentration from early allocation; trade-off versus Bitcoin | B03 148–153 | extend §network, add comparison table |
| DAG projects: Hedera, Sui, Kaspa, IOTA, Sonic (architecture, consensus, strength) | B03 155 | table |
| Transaction approval pipeline in IOTA; explicit tip-walk steps; "approve two" rule | B03 159, 163, 173 | flow figure; check wording |

### ch24 Solidity, tokens, DApps

| New content | Pages | Action |
|---|---|---|
| Events: what they are, stored in the transaction logs (not in contract storage), `indexed`, `emit`, off-chain consumers | B04S 8 | new subsection with definition and T/F item |
| Memory versus storage code example and its gas effect | B04S 14 | add to gas optimisation |
| Toy stablecoin: `mint`, `burn`, `totalSupply`, `Minted`/`Burned` events, 1:1 peg | B04S 17–18 | new example, trace, exercise |
| Why contracts need care; DAO failure (ICO, flaw, drain, hard fork, Ethereum Classic) | B04S 19–20 | short subsection, cross-reference ch23 |
| Re-entrancy: `EtherStore`/`Attack` code, trace, fix | B04S 21–22 | **remove the "Beyond the course" label**; use the course's contract names; avoid duplicating ch23 |
| Standards and libraries: performance, fewer bugs, interoperability | B04S 23–25 | check coverage, add the three reasons if absent |
| Wallet connection from Remix (WalletConnect), NFT creation and sale flows | B04S 35–36 | minor additions |
| Circom tutorials in Remix | B04S 47, 49 | one line, or log as omitted |

### ch21 Proof of work and Nakamoto consensus

| New content | Pages | Action |
|---|---|---|
| Transaction life cycle in two stages: individual validation and mempool, then full block re-validation (one invalid transaction rejects the block) | B03 5, 44, 64, 82 | figure and text, shared with ch19 |
| Bridge from BFT to blockchain: what changes when permissionless, Sybil resistance, consensus power (hash or stake) and its bound, communication, delays and partitions | B03 40–42 + linked page* | extend §"Comparison with classical consensus" |
| Deterministic finality, then probabilistic ("agree on the probability of being correct") | B03 42, 57 | check wording against §finality |
| Safety: honest nodes never commit conflicting blocks at the same height; safety versus finality; liveness: valid transactions of honest users are eventually committed | B03S 4 | adjust the two definitions |

\* `https://andreavitaletti.github.io/serve/slides/from_BFT_to_Blockchain.html`, linked from B03 41. It was read through a text conversion that **lost all formulas**; open it in a browser before using any bound from it. Its table gives PoW < 50% hash power and BFT-style PoS < 1/3 voting power.

### ch17 Byzantine consensus

Add a two-sentence forward reference on deterministic finality and the move to permissionless systems (B03 40–42). No other change.

### ch20 Building blocks

| New content | Pages | Action |
|---|---|---|
| Roles of the block timestamp: difficulty adjustment, time lock, timestamping transactions, larger search space (ordering comes from the hash links) | B02 14 | paragraph, pitfall, T/F item |
| The header chain alone suffices to check the chain structure | B02 12 | check the light-node text |

### ch19 Foundations

| New content | Pages | Action |
|---|---|---|
| CBDC versus cryptocurrency: control, legal tender, stability, privacy, technology | B02 53 | comparison table, review question |
| Two-stage validation diagram | B03 5 | update §"How a transaction gets into the blockchain" |
| Currency comparison now in B02 52, 54–59 | | already covered; update sources only |

### ch23 Smart contracts and EVM

Optional example: two insertion orders give different Merkle roots but the same Patricia trie (B04 35). Re-check the "Beyond the course" remark on checks-effects-interactions, now course material. Update the Etherscan figure provenance.

### ch25 ZKP, ch02, ch09

Renumber source ranges only.

## 4. Slide errors to record in the writer's logs

- B03 142: "STRONG_1 or STRONG_2" should read "STRONG_0 or STRONG_1".
- B03 146: the 1/3 with a Byzantine leader is loosely worded. The safe statement is the overall bound 2/3 · 1/2 = 1/3.
- B04S 20: "~$1B valuation" for the DAO sale looks wrong; quote only the ETH amount.
- Any further ones found during the full-size reading.

## 5. Implementation order

**Phase 0 – registry and sources** (one short session)
1. `plan/sources.json`: point B02, B03, B03S, B04, B04S, B05, B07 to the PDFs, `kind: pdf`; keep B01 with a note that its file exists only in git history.
2. Move old `sources/B02…B07` aside, then `python3 tools/extract_all.py B02 B03 B03S B04 B04S B05 B07` (takes several minutes). Do not mix old and new images.
3. New page ranges in `plan/chapters.json`, `plan/PLAN.md` and the briefs:

| Chapter | New ranges (verify at full size) |
|---|---|
| ch02 | B03 8–14 |
| ch09 | B03 15–23 |
| ch17 | B03 24–42 |
| ch19 | B00 1–13, B01 (old), B02 2–7 and 52–59, B03 1–6 |
| ch20 | B02 8–51 |
| ch21 | B03 43–104, B03S 1–17 |
| ch22 | B03 105–183 |
| ch23 | B04 1–69, B01 52–57 (old) |
| ch24 | B04S 1–49, B07 1–14 |
| ch25 | B05 1–39 |

4. Remap old slide numbers in `\figsource{}` captions and `assets/figures/REGISTRY.tsv` (the only blockchain raster found is `ch23/etherscan-tx`, old slide 16).
5. Correct the "no Blockchain 6 deck" note in `plan/PLAN.md`.

**Phase 1 – chapters**, one at a time: ch22 → ch24 → ch21 (+ ch17 pointer) → ch19 → ch20 → ch23 → ch25 (check only).
For each: set the brief to `drafting`; read all its new pages at `--cols 2 --tile 1100`; add the content above plus anything the full reading reveals; add end-matter items (review questions, T/F, exercises with solutions) for new topics; extend the coverage checklist and writer's log; `python3 tools/lint.py chNN`; `make chapter CH=chNN`.

**Phase 2 – back matter**: appendix C (new coin and finality notions), D (66% checkpoint supermajority, coin probabilities), A if question types change; `chaptersources` lines; `frontmatter` if notation is added.

**Phase 3 – verification**: `make`, `python3 tools/lint.py --log`, `python3 tools/figure.py check`, `make print`; then `/review-chapter` for ch22, ch24, ch21. Chapter status returns to `written` until reviewed.

No commits unless asked. The deletion of the old PPTX files is currently unstaged and is left as it is.

## Addendum: deck 1 received

`1. Blockchain Intro.pdf` (53 pages) replaces the old 60-slide deck, so open question 1 is closed: B01 is registered and extracted, ch19 has the few new items, ch19 and ch23 ranges are updated. Question 2 (decks 6 and 7) is still open.
