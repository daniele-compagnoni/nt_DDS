## Slide 1 — Zero Knowledge Proofs a very gentle introduction!
- Zero Knowledge Proofs
- a very gentle introduction!
- Andrea Vitaletti
- vitaletti@diag.uniroma1.it

## Slide 2 — Disclaimer
- I have the lucky to work with experts on Zero Knowledge, but I consider myself an humble learner.
- As soon as you try to use ZK beyond toy examples, in many cases there are significant efficiency issues, only looking inside you can hope to address such issues.
- I believe ZK is beautiful and one of the most interesting tools to integrate off-chain and in-chain computations.
- If I was about to start a Ph.D. ZK would be a fascinating topic with high potentials both in companies and academia

## Slide 3 — A definition
- A zero-knowledge proof (also known as a ZK proof or ZKP) is a protocol in which one party (the prover) can convince another party (the verifier) that some given statement is true, without conveying to the verifier any information beyond the mere fact of that statement's truth.
- NOTE. It is trivial to prove possession of the relevant information simply by revealing it; the hard part is to prove this possession without revealing this information (or any aspect of it whatsoever).

## Slide 4 — You already know a number of techniques to prove something in the blockchain

## Slide 5 — How to prove a Block has not been modified?
*[images: s005_k1.png (850x463)]*

## Slide 6 — How to prove a transaction is in a block efficiently?
*[images: s006_k1.png (850x463)]*

## Slide 7 — How to prove you are eligible?
*[images: s007_k1.png (794x345)]*

## Slide 8 — Succinct Non-Interactive ARgument of Knowledge
- Succinct
- Non-Interactive
- ARgument
- of
- Knowledge
- source: https://en.wikipedia.org/wiki/The_Hunting_of_the_Snark
- Resources
- https://zkhack.dev/whiteboard/
- https://www.rareskills.io/zk-book
- A more general proof system
*[images: s008_k1.jpg (1381x2048)]*

## Slide 9 — What is a SNARK?
- A succinct proof that a certain statement is true
- “I know an w such that SHA256(w) = x”
- x is public
- w is secret
- The proof is “short” and “fast” to verify
- ZK-SNARK
- The proof reveals nothing about w
- adapted from  https://zkhack.dev/whiteboard/module-one/
- Encoded in a Circuit C(x,w) made of  |C| gates
- Works on Finite Field
- Chash(h, m)=h-SHA256(m)
  - 0 True
  - ≠0  otherwise
- X1
- X2
- 1
- -
- +
- ×
- X1(X1-X2-1)(X2+1)

## Slide 10 — Interactive Argument Systems
- Public arithmetic Circuit: C(public statement x, secret witness w)
- The Prover goal is to convince the Verifier that he knows w, s.t. C(x,w)=0
- Prover
- Verifier
- x,w
- x
- Accept
- or
- Reject
- adapted from  https://zkhack.dev/whiteboard/module-one/

## Slide 11 — Interactive Argument Systems
- statement: I have the secret key to open the door
- public x = the layout of the cave (two paths, door in between)
- secret w = the key to open the door
- C(x,w) = 0 if w open the door, ≠0 otherwise
- source https://en.wikipedia.org/wiki/Zero-knowledge_proof
*[images: s011_k1.png (773x541), s011_k2.png (666x541), s011_k3.png (666x541)]*

## Slide 12 — (non-interactive) Preprocessing argument systems
- Preprocessing (setup): S(c) ⇾ public parameters (sP, sv )
- Prover
- Verifier
- x,w,sP
- x,sv
- Accept
- or
- Reject
- adapted from https://zkhack.dev/whiteboard/module-one/
- proof 𝜋

## Slide 13
- statement: I know where           is
- public x = the image containing
- secret w =           ’s coordinates
- C(x,w) = 0 if w correspond to the location of             in x, ≠0 otherwise
- source: https://commonreader.wustl.edu/wheres-waldo-now/
*[images: s013_k1.png (1024x1024), s013_k5.png (1024x1024)]*

## Slide 14
- sP
- sV
*[images: s014_k1.png (1024x1024), s014_k2.png (1024x1024), s014_k4.png (768x768), s014_k5.png (2048x2048)]*

## Slide 15 — SNARK: a Succinct ARgument of Knowledge
- A succinct preprocessing argument system is a triple (S, P, V):
- S(C) ⇾ public parameters (SP, SV) for Prover and Verifier
- P(SP,x,w)  ⇾ short proof 𝜋 ; |𝜋| = 𝑂( log |C| , 𝜆)
- V(SV, x, 𝜋) fast to verify ; time(V) = 𝑂( |x| , log(|C| , 𝜆)
- adapted from  https://zkhack.dev/whiteboard/module-one/
- (non-interactive) Preprocessing argument systems: requirements
- Complete: ∀x, w: C(x,w) = 0 ⇒ Pr[ V(Sv, x, 𝜋) = accept ] = 1
- Knowledge sound: V accepts ⇒ P “knows” w s.t. C(x,w) = 0
  - P* does not “know” w ⇒ Pr[ V(Sv, 𝑥, 𝜋) = accept ] < negligible
- Zero knowledge: (C, Sp, Sv, x, 𝜋) “reveal nothing” about w
- we cannot even read C
- short summary of C
- Security parameter
- We need at least to read x

## Slide 16 — The trivial argument system
- Prover sends w to Verifier and Verifier checks C(x,w)=0
- w might be secret
- w might be long ← it might not be a short proof
- computing C(x,w) may be slow ←it might not be fast to verify?
- adapted from https://zkhack.dev/whiteboard/module-one/

## Slide 17 — Types of pre-processing
- Setup for a circuit C:  S(C,r) ⇾ public parameters (SP, SV) for Prover and Verifier
- Types of setup:
- trusted setup per circuit: S(C,r)  random r must be kept secret from prover and destroyed
- If the prover learns r ⇒ it can prove false statements
- Instead of one party running the setup, many participants contribute randomness in an MPC protocol.
- As long as at least one is honest, no problem.
- trusted but universal (updatable) setup: secret r is independent of C
- transparent setup: S(C) does not use secret data (no trusted setup)
- adapted from  https://zkhack.dev/whiteboard/module-one/

## Slide 18 — A fast evolution
- adapted from  https://zkhack.dev/whiteboard/module-one/
- Size of proof 𝜋
- Size of SP (beyond C)
- Verifier Time
- (Common task)
- Trusted Setup?
- Groth16
- ~ 200 Bytes
- O𝜆(1)
- O𝜆(|C|)
- ~ 3 msO𝜆(1)
- yes/per circuit
- Plonk/Marlin
- ~ 400 Bytes
- O𝜆(1)
- O𝜆(|C|)
- ~ 6 ms
- O𝜆(1)
- yes/universal
- Bulletproofs
- ~ 1.5 KB
- O𝜆(log|C|)
- O𝜆(1)
- ~ 1.5 ms
- O𝜆(|C|)
- no
- STARK
- ~ 80 KB
- O𝜆(log2|C|)
- O𝜆(1)
- ~ 10 ms
- O𝜆(log|C|)
- no
- DARK
- ~ 10 KB
- O𝜆(log|C|)
- O𝜆(1)
- O𝜆(log|C|)
- no
- …
- …
- …
- …
- …

## Slide 19 — Commitment
- Properties
- A prover P hides a secret (sn) in the commit phase and opens it to a verifier V in the open phase
- Commit Phase.
- P computes and sends to V:
- r=random()
- c=COMMr(sn)
- Open Phase.
- P opens seret sn and r to V:
- V can verify(c,r,sn) = T/F
- Hiding: V cannot find clues of sn, r in the commit phase
- Binding: P cannot open (sn’,r’) ≠ (sn,r) s.t. verify(c,sn’,r’)=T

## Slide 20 — SNARK friendly hash functions
- “I know an w such that SHA256(w) = x”
- SHA-256 is not efficiently represented as a circuit
- Poseidon is an hash function designed to be more efficient when expressed as a circuit over a finite field
- “I know an w such that Poseidon(w) = x”
- https://www.rareskills.io/post/zk-friendly-hash

## Slide 21 — Remix: a convenient tool to experiment
- https://remix-project.org/
*[images: s021_k1.png (627x485), s021_k2.png (328x568), s021_k3.png (118x49)]*

## Slide 22 — Poseidon in Circom
- pragma circom 2.0.0;
- include "circomlib/circuits/poseidon.circom";
- template CalculateHash() {
- signal input value1;
- signal input value2;
- signal output out;
- component poseidon = Poseidon(2);
- poseidon.inputs[0] <== value1;
- poseidon.inputs[1] <== value2;
- //log("hash", poseidon.out);
- out <== poseidon.out;
- }
- template HashChecker() {
- signal input value1;
- signal input value2;
- signal input hash;
- component calculateSecret = CalculateHash();
- calculateSecret.value1 <== value1;
- calculateSecret.value2 <== value2;
- signal calculatedHash;
- calculatedHash <== calculateSecret.out;
- assert(hash == calculatedHash);
- }
- component main { public [ hash ] } = HashChecker();
- /* INPUT = {
- "value1": "5",
- "value2": "77",
- "hash": "6008246173323011098915936938805752727781568490715388424063708882447636047656"
- } */
- https://zkrepl.dev/
- https://poseidon-online.pages.dev/
*[images: s022_k1.png (547x219), s022_k2.png (962x508)]*

## Slide 23 — SAH256 in Circom
- pragma circom 2.1.6;
- include "circomlib/circuits/sha256/sha256.circom";
- include "circomlib/bitify.circom";
- template CalculateHash() {
- signal input value1;
- signal input value2;
- signal output out[256];
- // Convert `value1` and `value2` to bit arrays (32 bits each for simplicity)
- component value1_bits = Num2Bits(32);
- component value2_bits = Num2Bits(32);
- value1_bits.in <== value1;
- value2_bits.in <== value2;
- // Concatenate bits of value1 and value2 (64 bits in total)
- signal concatenated[64];
- for (var i = 0; i < 32; i++) {
- concatenated[i] <== value1_bits.out[i];
- concatenated[32 + i] <== value2_bits.out[i];
- }
- // Apply SHA256 to the concatenated bits
- component hash = Sha256(64);
- for (var i = 0; i < 64; i++) {
- hash.in[i] <== concatenated[i];
- }
- // Output the first 256 bits of the hash
- for (var i = 0; i < 256; i++) {
- out[i] <== hash.out[i];
- }
- // Optionally log the hash for debugging
- //for (var i = 0; i < 256; i++) {
- //    log("hash bit", hash.out[i]);
- //}
- }
- template HashChecker() {
- signal input value1;
- signal input value2;
- signal input hash[256];  // Input hash is now a 256-bit array
- // Instantiate the CalculateHash template
- component calculateSecret = CalculateHash();
- calculateSecret.value1 <== value1;
- calculateSecret.value2 <== value2;
- // Ensure the output of CalculateHash matches the input hash
- for (var i = 0; i < 256; i++) {
- assert(calculateSecret.out[i] == hash[i]);
- }
- }
- component main { public [hash] } = HashChecker();
- /* INPUT = {
- "value1": "5",
- "value2": "77",
- "hash": [
- "1", "1", "1", "1", "0", "1", "1", "1", "1", "1", "1", "1", "1", "0", "0", "0",
- "1", "1", "1", "0", "0", "0", "1", "1", "1", "1", "1", "0", "0", "0", "0", "0", "0",
- "1", "0", "1", "0", "1", "0", "0", "1", "1", "1", "1", "0", "1", "0", "0", "0",
- "1", "1", "1", "1", "1", "1", "1", "0", "1", "0", "1", "0", "1", "0", "1", "1",
- "0", "1", "0", "1", "0", "1", "1", "1", "0", "0", "1", "1", "0", "0", "1", "1",
- "1", "0", "0", "1", "1", "0", "1", "1", "1", "1", "0", "0", "0", "1", "1", "0",
- "0", "0", "0", "1", "1", "0", "0", "1", "1", "1", "1", "0", "1", "0", "1", "0",
- "1", "0", "0", "1", "0", "1", "1", "1", "0", "0", "1", "0", "1", "1", "0", "0",
- "0", "0", "1", "0", "0", "0", "1", "1", "1", "1", "0", "0", "0", "0", "0", "0",
- "0", "1", "1", "1", "0", "0", "0", "1", "0", "1", "0", "0", "0", "1", "1", "1",
- "0", "1", "1", "0", "0", "0", "1", "0", "0", "0", "1", "0", "0", "1", "0", "0",
- "0", "1", "1", "1", "0", "1", "1", "1", "0", "1", "1", "0", "0", "1", "1", "1",
- "1", "1", "0", "0", "1", "0", "1", "1", "0", "1", "1", "0", "0", "0", "1", "1",
- "0", "1", "0", "1", "0", "1", "0", "1", "0", "1", "1", "0", "1", "0", "1", "1",
- "1", "1", "0", "1", "1", "0", "0", "1", "0", "1", "1", "0", "0", "0", "1", "0",
- "0", "1", "1", "1", "0", "0", "1", "1", "1", "1", "1", "0", "1", "1", "0"
- ]

## Slide 24 — Snark friendly effects
- Poseidon
- SHA256
*[images: s024_k1.png (557x487), s024_k2.png (557x487)]*

## Slide 25 — Compute SHA256 in python
- import hashlib
- def sha256_of_concatenation(a, b):
- binary_num1_big_endian = bin(a)[2:].zfill(32)
- binary_num1_little_endian = binary_num1_big_endian[::-1]
- binary_num2_big_endian = bin(b)[2:].zfill(32)
- binary_num2_little_endian = binary_num2_big_endian[::-1]
- concatenated_binary = binary_num1_little_endian + binary_num2_little_endian
- print(f"Concatenated 64-bit little-endian binary: {concatenated_binary}")
- # Convert the binary string to an integer
- binary_as_int = int(concatenated_binary, 2)
- # Convert the integer to bytes (8 bytes, since 64 bits = 8 bytes)
- binary_as_bytes = binary_as_int.to_bytes(8, byteorder="big")
- sha256_hash = hashlib.sha256(binary_as_bytes).hexdigest()
- print(f"SHA-256 Hash: {sha256_hash}")
- return sha256_hash
- def print_sha256_in_binary(hash_hex):
- # Convert hex hash to binary
- hash_binary = bin(int(hash_hex, 16))[2:].zfill(256)  # Ensure 256 bits long
- # Print each bit in the required format
- for i in range(len(hash_binary)):
- print(f"hash_out[{i}] = {hash_binary[i]}")
- # Example inputs
- a = 5
- b = 77
- hash_result = sha256_of_concatenation(a, b)
- # Print the hash in hexadecimal
- print("SHA256 Hash (Hex):", hash_result)
- # Print the hash in binary, logging each bit in the required format
- print("\nSHA256 Hash (Binary):")
- print_sha256_in_binary(hash_result)
*[images: s025_k1.png (300x168)]*

## Slide 26 — We do not want to trust, we want a proof.
- ORACLE
- statement: “I computed this result according to the agreed program, using this input source.”
*[images: s026_k1.jpg (2048x2048), s026_k2.jpg (2048x2048), s026_k3.png (871x581)]*

## Slide 27 — From Web to Web3.0: TLS Notary
- https://tlsnotary.org/docs/intro
- A verifier who trusts the notary verifies:
- that the signature on the encrypted TLS packets is correct
- and
- the ZK-proof received from the Prover that guarantees that data in the hidden plaintext satisfy some properties
- https://blog.chain.link/deco-sandbox/
*[images: s027_k1.png (1179x728)]*

## Slide 28 — ZKVM: prove the correct execution of code
- https://dev.risczero.com/api/zkvm/
- Anyone with a copy of the receipt can verify the guest program's execution and read its publicly shared outputs.
- The verification algorithm receives an ImageID as a parameter; the ImageID serves as a cryptographic identifier for the expected ELF binary.
*[images: s028_k1.png (1778x892)]*

## Slide 29 — Smart Contracts to verify the proof
- assuming Groth16
- the size of a ETH smart contract is at most 24KB (EIP-170: Contract code size limit)
- the size of the proof is constant and small (~200 Bytes)
- the size of the verification key Sv is linear in the size of the input !!! ← It might exceed 24KB

## Slide 30 — Image Authenticity is important
- But online images are edited…
- It is not possible to verify the C2PA signature of an edited image without accessing the original one
- AUTHENTICITY
- Della Monica, Visconti, Vitaletti, Zecchini Trust Nobody: Privacy-Preserving Proofs for Edited Photos with Your Laptop
*[images: s030_k1.png (512x512), s030_k2.png (512x512), s030_k3.png (380x133), s030_k4.png (1238x258), s030_k5.png (842x752)]*
*Notes:* LINK SECONDA IMG: https://www.bristolpost.co.uk/news/celebs-tv/bbc-news-presenter-maryam-moshiri-8959353

## Slide 31 — Proof of Provenance
- Prover
- Verifier
- witness
- public statement
- original image
- signature
- edited
- image
- transformation
- (i.e. editing)
- OImg
- EImg
- Sign
- - Sign is the signature of OImg
- - EImg = transformation(OImg)
- a ZK-Proof to link two images,  an original (and secret) image and the corresponding edited (and public) image
- The verification of the image hash (used for the signature) represents by far the most demanding computation.
*[images: s031_k1.png (512x512), s031_k2.png (512x512), s031_k3.png (512x512), s031_k4.png (512x512), s031_k5.png (512x512), s031_k6.png (512x512), s031_k8.png (1013x160)]*

## Slide 32 — ZK-Snark for images
- [NT S&P2016]
- Image authenticity through cryptography.
- Extremely computational intensive
- (e.g., tests on 128×128 images)
- [DB RWC2023]
- Image authenticity adopting Lattice Hash and Poseidon Hash for digital signatures.
- Test on 30 MP image but significant requirements on the computing platform.
- [NT S&P2016] A.  Naveh and E. Tromer, “PhotoProof: Cryptographic Image Authentication for Any Set of Permissible Transformations” - S&P - 2016
- [KHSS 2022] D. Kang, T. Hashimoto, I. Stoica, and Y. Sun, “ZK-IMG: Attested Images via Zero-Knowledge Proofs to Fight Disinformation.”  - arXiv.org - 2022
- [DB RWC2023] T. Datta and D. Boneh, “Using zk-proofs to fight disinformation” - RWC - 2023
- [LHCLCC MIPR2023] K. Li, C. Hsu, M. Chang, F. Liu, S. Chien, and W. Chen, “Region-aware photo assurance system for image authentication” - MIPR - 2023
- [LHCLCC MIPR2023]  [concurrent work]
- Image authenticity proves correctness of a  transformation considering only a small portion of an image.
- Experimental results similar to [KHSS 2022] when the entire image is involved.
- [KHSS 2022]
- Image authenticity adopting digital signatures from cameras but deviating from  C2PA (2021) standard.
- Tests on HD image either missing confidentiality (computing on AWS) or relying on HPC.

## Slide 33 — Our Results
- Low memory consumption for the prover (no HPC, your laptop is just fine)
- Confidentiality of the original image (no TTP) and authenticity of the transformed image defined and proved (starting with [NT S&P2016])
- Succinct Fraud Proofs fast verification for usability (e.g., browsers) and compactness for blockchains
- Compliancy with C2PA standard
- (at an additional, still affordable,cost for proof computation and size)
- We propose a system to prove image authenticity guaranteeing:
- 1
- 2
- 3
- 4

## Slide 34 — Key idea: image tiling
- …
- Each tile has a reduced dimension and it is possible to split the computational effort
- For large images proving knowledge of a pre-image of the hash is the real bottleneck
- It is important that the transformation of the full image can be computed working locally tile by tile. Many natural transformations follow this approach.
- Split the image into several smaller tiles.
- For each tile, a ZKP can be defined, enabling hashing for a shorter witness and producing multiple hashes that represent different subimages.
*[images: s034_k1.png (512x512), s034_k2.png (1181x505), s034_k3.jpg (2048x2048), s034_k4.png (39x319), s034_k5.png (39x319), s034_k6.png (39x319)]*

## Slide 35 — SHAxxx
*[images: s035_k1.png (884x348), s035_k2.png (1202x305), s035_k3.png (380x133)]*

## Slide 36 — Application: NFT for Confidential Assets
- NFT smart contract
- t.id,t.data,t.owner
- IPFS
- Public
- NO SCARCITY
- Della Monica, Visconti, Vitaletti, Zecchini Public Channel-Based Fair Exchange Protocols with Advertising
- Naive Solution:
- Encrypt the artwork only to the owner
- This can limit the transfer (and thus the value) of the owned asset.
*[images: s036_k1.png (512x512), s036_k2.png (225x225), s036_k4.png (512x512), s036_k6.png (512x512), s036_k7.png (512x512)]*

## Slide 37 — Proof the ownership of encrypted asset
- Prover
- Verifier
- secret witness
- 𝛑 proof
- original image
- edited
- image
- transformation
- OImg
- EImg
- Hash_OImg
- claim
- C_OImg
- Comm_Key
- encryption key
- - Hash_OImg is the hash of OImg
- - EImg = transformation(OImg)
- - C_OImg is the Enc of the OImg with Key
- - Comm_key is the comm. of the key used in the Enc
- Key
*[images: s037_k1.png (512x512), s037_k2.png (512x512), s037_k3.png (512x512), s037_k4.png (512x512), s037_k5.png (512x512), s037_k6.png (512x512), s037_k8.png (512x512)]*

## Slide 38 — Fair exchange of confidential assets over a Blockchain
- Smart Contract
- Buyer
- If  key can decrypt the image:	The protocol ends, the buyer becomes    	the new owner, and the seller receives 	the funds.
- else:
- Complaining by sending his secret key 	to the smart contract.
- Compute Diffie-Hellman key.
- Compute the shared key.
- Decrypt the key.
- Check .
- if so, buyer becomes  the new owner, and the seller receives  the funds
- otherwise, the NFT is burned and the bid is refunded to the buyer
*[images: s038_k1.png (512x512), s038_k2.png (512x512), s038_k3.png (512x512), s038_k4.png (140x97), s038_k5.png (485x109), s038_k6.png (725x113), s038_k7.png (1141x113), s038_k8.png (1241x118), s038_k9.png (512x512), s038_k10.png (512x512)]*

## Slide 39
*[images: s039_k1.png (1107x600), s039_k2.png (1098x367)]*
