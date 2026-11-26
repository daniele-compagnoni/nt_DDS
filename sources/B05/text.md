## Page 1 — Zero Knowledge Proofs
                 Zero Knowledge Proofs
                a very gentle introduction!
    andrea.vitaletti@uniroma1.it
*[embedded images: img-001-000.png (500x151), img-001-001.png (500x151)]*

## Page 2 — Disclaimer
         Disclaimer
         I have the lucky to work with experts on Zero Knowledge, but I consider myself an humble
         learner.
         As soon as you try to use ZK beyond toy examples, in many cases there are significant
         efficiency issues, only looking inside you can hope to address such issues.
         I believe ZK is beautiful and one of the most interesting tools to integrate off-chain and
         in-chain computations.
         If I was about to start a Ph.D. ZK would be a fascinating topic with high potentials both in
         companies and academia
    andrea.vitaletti@uniroma1.it
*[embedded images: img-002-002.png (500x151), img-002-003.png (500x151)]*

## Page 3 — A definition
         A definition
         A zero-knowledge proof (also known as a ZK proof or ZKP) is a protocol in which one party
         (the prover) can convince another party (the verifier) that some given statement is true,
         without conveying to the verifier any information beyond the mere fact of that statement's
         truth.
         NOTE. It is trivial to prove possession of the relevant information simply by revealing it; the
         hard part is to prove this possession without revealing this information (or any aspect of it
         whatsoever).
    andrea.vitaletti@uniroma1.it
*[embedded images: img-003-004.png (500x151), img-003-005.png (500x151)]*

## Page 4 — You already know a number of techniques to prove
                   You already know a number of techniques to prove
                              something in the blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-004-006.png (500x151), img-004-007.png (500x151)]*

## Page 5 — How to prove a Block has not been modified?
     How to prove a Block has not been modified?
    andrea.vitaletti@uniroma1.it
*[embedded images: img-005-008.png (500x151), img-005-009.png (500x151), img-005-010.png (850x463)]*

## Page 6 — How to prove a transaction is in a block efficiently?
     How to prove a transaction is in a block efficiently?
    andrea.vitaletti@uniroma1.it
*[embedded images: img-006-011.png (500x151), img-006-012.png (500x151), img-006-013.png (850x463)]*

## Page 7 — How to prove you are eligible?
     How to prove you are eligible?
    andrea.vitaletti@uniroma1.it
*[embedded images: img-007-014.png (500x151), img-007-015.png (500x151), img-007-016.png (794x345)]*

## Page 8 — A more general proof system
     A more general proof system
     Succinct
     Non-Interactive
     ARgument of
     Knowledge
       Resources
        ● https://zkhack.dev/whiteboard/
        ● https://www.rareskills.io/zk-book
    source: https://en.wikipedia.org/wiki/The_Hunting_of_the_Snark
    andrea.vitaletti@uniroma1.it
*[embedded images: img-008-017.png (500x151), img-008-018.png (500x151), img-008-019.png (1381x2048)]*

## Page 9 — What is a SNARK?
      What is a SNARK?
         A succinct proof that a certain statement is true                                  ●     Encoded in a Circuit C(x,w)
                                                                                                  made of |C| gates
                                                                                            ●     Works on Finite Field
                                                                                            ●     Chash(h, m)=h-SHA256(m)
                                    “I know an w such that SHA256(w) = x”                          ○ 0 True
                                      ● x is public                                                ○ ≠0 otherwise
                                      ● w is secret
                                                                                                        X1(X1-X2-1)(X2+1)
               The proof is “short” and “fast” to verify
                                                                                                                  ×
        ZK-SNARK
                                                                                                            -               +
        The proof reveals nothing about w
                                                                                                   X1             X2            1
                                                                     adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-009-020.png (500x151), img-009-021.png (500x151)]*

## Page 10 — Interactive Argument Systems
     Interactive Argument Systems
            Public arithmetic Circuit: C(public statement x, secret witness w)
            The Prover goal is to convince the Verifier that he knows w, s.t. C(x,w)=0
                                                                                                       x
                 x,w
                                                                                                                            Accept
                                                                                                     Verifier               or
                Prover                                                                                                      Reject
                                                                   adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-010-022.png (500x151), img-010-023.png (500x151)]*

## Page 11 — Interactive Argument Systems
     Interactive Argument Systems
            statement: I have the secret key to open the door
            public x = the layout of the cave (two paths, door in between)
            secret w = the key to open the door
            C(x,w) = 0 if w open the door, ≠0 otherwise
                                                         source https://en.wikipedia.org/wiki/Zero-knowledge_proof
    andrea.vitaletti@uniroma1.it
*[embedded images: img-011-024.png (500x151), img-011-025.png (500x151), img-011-026.png (773x541), img-011-027.png (773x541), img-011-028.png (666x541), img-011-029.png (666x541), img-011-030.png (666x541), img-011-031.png (666x541)]*

## Page 12 — (non-interactive) Preprocessing argument
      (non-interactive) Preprocessing argument
      systems
            Preprocessing (setup): S(c) ⇾ public parameters (sP, sv )
                                                                                                x,sv
                 x,w,sP
                                              proof 𝜋                                                               Accept
                                                                                            Verifier                or
               Prover
                                                                                                                    Reject
                                                           adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-012-032.png (500x151), img-012-033.png (500x151)]*

## Page 13 — statement: I know where                       is
      statement: I know where                       is
      public x = the image containing
      secret w =                   ’s coordinates
                                                         source: https://commonreader.wustl.edu/wheres-waldo-now/
      C(x,w) =
       ● 0 if w correspond to the
           location of      in x,
       ● ≠0 otherwise
    andrea.vitaletti@uniroma1.it
*[embedded images: img-013-034.png (500x151), img-013-035.png (500x151), img-013-036.png (1024x1024), img-013-037.png (1024x1024), img-013-038.png (1024x1024), img-013-039.png (1024x1024), img-013-040.png (1024x1024), img-013-041.png (1024x1024), img-013-042.png (1024x1024), img-013-043.png (1024x1024), img-013-044.png (1024x1024)]*

## Page 14 — sP
                                        sP
                                   sV
    andrea.vitaletti@uniroma1.it
*[embedded images: img-014-045.png (500x151), img-014-046.png (500x151), img-014-047.png (1024x1024), img-014-048.png (1024x1024), img-014-049.png (1024x1024), img-014-050.png (768x768), img-014-051.png (2048x2048)]*

## Page 15 — SNARK: a Succinct ARgument of Knowledge
     SNARK: a Succinct ARgument of Knowledge
     A succinct preprocessing argument system is a triple (S, P, V):
       ●     S(C) ⇾ public parameters (SP, SV) for Prover and Verifier
       ●     P(SP,x,w) ⇾ short proof 𝜋 ; |𝜋| = 𝑂( log |C| , 𝜆)                                            Security parameter
       ●     V(SV, x, 𝜋) fast to verify ; time(V) = 𝑂( |x| , log(|C| , 𝜆)
                                                                                    We need at least to read x
            short summary of C               we cannot even read C
      (non-interactive) Preprocessing argument systems: requirements
        ●     Complete: ∀x, w: C(x,w) = 0 ⇒ Pr[ V(Sv, x, 𝜋) = accept ] = 1
        ●     Knowledge sound: V accepts ⇒ P “knows” w s.t. C(x,w) = 0
               ○ P* does not “know” w ⇒ Pr[ V(Sv, 𝑥, 𝜋) = accept ] < negligible
        ●     Zero knowledge: (C, Sp, Sv, x, 𝜋) “reveal nothing” about w
                                                                     adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-015-052.png (500x151), img-015-053.png (500x151)]*

## Page 16 — The trivial argument system
     The trivial argument system
          Prover sends w to Verifier and Verifier checks C(x,w)=0
           ●      w might be secret
           ●      w might be long ← it might not be a short proof
           ●      computing C(x,w) may be slow ←it might not be fast to verify?
                                                         adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-016-054.png (500x151), img-016-055.png (500x151)]*

## Page 17 — Types of pre-processing
     Types of pre-processing
       Setup for a circuit C: S(C,r) ⇾ public parameters (SP, SV) for Prover and Verifier
       Types of setup:
         ●     trusted setup per circuit: S(C,r) random r must be kept secret from prover and destroyed
                 ○     If the verifier learns r ⇒ it can prove false statements
                 ○     Instead of one party running the setup, many participants contribute randomness in an
                       MPC protocol. As long as at least one is honest, no problem.
         ●     trusted but universal (updatable) setup: secret r is independent of C
         ●     transparent setup: S(C) does not use secret data (no trusted setup)
                                                                  adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-017-056.png (500x151), img-017-057.png (500x151)]*

## Page 18 — A fast evolution
     A fast evolution
                                   Size of proof 𝜋   Size of SP   Verifier Time                              Trusted Setup?
                                                     (beyond C)   (Common task)
       Groth16                     ~ 200 Bytes       O𝜆(|C|)      ~ 3 ms                                     yes/per circuit
                                   O𝜆(1)                          O𝜆(1)
       Plonk/Marlin                ~ 400 Bytes       O𝜆(|C|)      ~ 6 ms                                     yes/universal
                                   O𝜆(1)                          O𝜆(1)
       Bulletproofs                ~ 1.5 KB          O𝜆(1)        ~ 1.5 ms                                   no
                                   O𝜆(log|C|)                     O𝜆(|C|)
       STARK                       ~ 80 KB           O𝜆(1)        ~ 10 ms                                    no
                                   O𝜆(log2|C|)                    O𝜆(log|C|)
       DARK                        ~ 10 KB           O𝜆(1)        O𝜆(log|C|)                                 no
                                   O𝜆(log|C|)
       …                           …                 …            …                                          …
                                                                      adapted from https://zkhack.dev/whiteboard/module-one/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-018-058.png (500x151), img-018-059.png (500x151)]*

## Page 19 — Commitment
         Commitment
         A prover P hides a secret (sn) in the commit phase and opens it to a verifier V in the open
         phase
         Commit Phase.
                                                           Hiding: V cannot find clues of sn and
         P generates r=random() and computes and           r in the commit phase
                        sends to V:
           ●     c=COMM(sn,r)
                                                           Binding: P cannot open (sn’,r’) ≠
         Open Phase.                                       (sn,r) s.t. verify(c,sn’,r’)=T
         P opens the secrets sn and r to V:
           ●     V can verify(c,r,sn) = T/F
                                                          Properties
    andrea.vitaletti@uniroma1.it
*[embedded images: img-019-060.png (500x151), img-019-061.png (500x151)]*

## Page 20 — SNARK friendly hash functions
         SNARK friendly hash functions
         “I know an w such that SHA256(w) = x”
         SHA-256 is not efficiently represented as a circuit
         Poseidon is an hash function designed to be more efficient when expressed as a
         circuit over a finite field
         “I know an w such that Poseidon(w) = x”
    andrea.vitaletti@uniroma1.it                               https://www.rareskills.io/post/zk-friendly-hash
*[embedded images: img-020-062.png (500x151), img-020-063.png (500x151)]*

## Page 21 — Remix: a convenient tool to experiment
         Remix: a convenient tool to experiment
                                   https://remix-project.org/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-021-064.png (500x151), img-021-065.png (500x151), img-021-066.png (627x485), img-021-067.png (328x568), img-021-068.png (118x49)]*

## Page 22 — Poseidon in Circom                               template HashChecker () {
     Poseidon in Circom                               template HashChecker () {
     pragma circom 2.0.0 ;
                                                           signal input value1;
                                                           signal input value2;
     include "circomlib/circuits/poseidon.circom" ;
                                                           signal input hash;
     template CalculateHash () {
         signal input value1;
                                                           component calculateSecret = CalculateHash ();
         signal input value2;
                                                        calculateSecret.value1 <== value1;
         signal output out;
                                                        calculateSecret.value2 <== value2;
         component poseidon = Poseidon (2);
         poseidon.inputs[ 0] <== value1;
         poseidon.inputs[ 1] <== value2;                   signal calculatedHash;
                                                        calculatedHash <== calculateSecret.out;
         //log("hash", poseidon.out);
         out <== poseidon.out;
                                                           assert (hash == calculatedHash);
     }    https://zkrepl.dev/
                                                       }
                                                                                                 https://poseidon-online.pages.dev/
    andrea.vitaletti@uniroma1.it                      component main { public [ hash ] } = HashChecker ();
*[embedded images: img-022-069.png (500x151), img-022-070.png (500x151), img-022-071.png (547x219), img-022-072.png (962x508)]*

## Page 23 — SAH256 in Circom
     SAH256 in Circom
                                                                                      template HashChecker() {
                                                                                          signal input value1;
     pragma circom 2.1.6;
                                                                                          signal input value2;
     include "circomlib/circuits/sha256/sha256.circom";
                                                                                          signal input hash[256];   // Input hash is now a 256-bit array
     include "circomlib/bitify.circom";
                                                                                          // Instantiate the CalculateHash template
     template CalculateHash() {
                                                                                          component calculateSecret = CalculateHash();
       signal input value1;
                                                                                          calculateSecret.value1 <== value1;
       signal input value2;
                                                                                          calculateSecret.value2 <== value2;
       signal output out[256];
                                                                                          // Ensure the output of CalculateHash matches the input hash
       // Convert `value1` and `value2` to bit arrays (32 bits each for simplicity)
                                                                                          for (var i = 0; i < 256; i++) {
       component value1_bits = Num2Bits(32);
                                                                                              assert(calculateSecret.out[i] == hash[i]);
       component value2_bits = Num2Bits(32);
                                                                                          }
       value1_bits.in <== value1;
                                                                                      }
       value2_bits.in <== value2;
       // Concatenate bits of value1 and value2 (64 bits in total)
                                                                                      component main { public [hash] } = HashChecker();
       signal concatenated[64];
       for (var i = 0; i < 32; i++) {
    andrea.vitaletti@uniroma1.it
*[embedded images: img-023-073.png (500x151), img-023-074.png (500x151)]*

## Page 24 — Snark friendly effects
       Snark friendly effects
           Poseidon                SHA256
    andrea.vitaletti@uniroma1.it
*[embedded images: img-024-075.png (500x151), img-024-076.png (500x151), img-024-077.png (557x487), img-024-078.png (557x487)]*

## Page 25 — Compute SHA256 in python
    Compute SHA256 in python
    import hashlib
    def sha256_of_concatenation(a, b):                                      def print_sha256_in_binary(hash_hex):
                                                                                # Convert hex hash to binary
        binary_num1_big_endian = bin(a)[2:].zfill(32)                           hash_binary = bin(int(hash_hex, 16))[2:].zfill(256)   # Ensure
        binary_num1_little_endian = binary_num1_big_endian[::-1]            256 bits long
        binary_num2_big_endian = bin(b)[2:].zfill(32)
        binary_num2_little_endian = binary_num2_big_endian[::-1]                # Print each bit in the required format
                                                                                for i in range(len(hash_binary)):
        concatenated_binary = binary_num1_little_endian +                            print(f"hash_out[{i}] = {hash_binary[i]}")
    binary_num2_little_endian
                                                                            # Example inputs
        print(f"Concatenated 64-bit little-endian binary:                   a = 5
    {concatenated_binary}")                                                 b = 77
                                                                            hash_result = sha256_of_concatenation(a, b)
        # Convert the binary string to an integer
        binary_as_int = int(concatenated_binary, 2)                         # Print the hash in hexadecimal
        # Convert the integer to bytes (8 bytes, since 64 bits = 8 bytes)   print("SHA256 Hash (Hex):", hash_result)
        binary_as_bytes = binary_as_int.to_bytes(8, byteorder="big")
                                                                            # Print the hash in binary, logging each bit in the required format
        sha256_hash = hashlib.sha256(binary_as_bytes).hexdigest()           print("\nSHA256 Hash (Binary):")
        print(f"SHA-256 Hash: {sha256_hash}")                               print_sha256_in_binary(hash_result)
        return sha256_hash
    andrea.vitaletti@uniroma1.it
*[embedded images: img-025-079.png (500x151), img-025-080.png (500x151), img-025-081.png (300x168)]*

## Page 26 — We do not want to trust, we want a proof.
    We do not want to trust, we want a proof.
       statement: “I computed this result according to the agreed program, using this input source.”
                                                         ORACLE
    andrea.vitaletti@uniroma1.it
*[embedded images: img-026-082.png (500x151), img-026-083.png (500x151), img-026-084.png (2048x2048), img-026-085.png (2048x2048), img-026-086.png (871x581)]*

## Page 27 — From Web to Web3.0: TLS Notary
    From Web to Web3.0: TLS Notary
                                                                      A veriﬁer who trusts the notary
                                                                      veriﬁes:
                                                                       1. that the signature on the
                                                                            encrypted TLS packets is
                                                                            correct
                                                                                       and
                                                                       2. the ZK-proof received from the
                                                                            Prover that guarantees that
                                                                            data in the hidden plaintext
                                                                            satisfy some properties
                                   https://tlsnotary.org/docs/intro         https://blog.chain.link/deco-sandbox/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-027-087.png (500x151), img-027-088.png (500x151), img-027-089.png (1179x728), img-027-090.png (1179x728)]*

## Page 28 — ZKVM: prove the correct execution of code                  Anyone with a copy
         ZKVM: prove the correct execution of code                  Anyone with a copy
                                                                    of the receipt can
                                                                    verify the guest
                                                                    program's execution
                                                                    and read its publicly
                                                                    shared outputs.
                                                                    The verification
                                                                    algorithm receives
                                                                    an ImageID as a
                                                                    parameter; the
                                                                    ImageID serves as a
                                                                    cryptographic
                                                                    identifier for the
                                                                    expected ELF
                                                                    binary.
                                                     https://dev.risczero.com/api/zkvm/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-028-091.png (500x151), img-028-092.png (500x151), img-028-093.png (1778x892)]*

## Page 29 — Smart Contracts to verify the proof
         Smart Contracts to verify the proof
           ●     assuming Groth16
           ●     the size of a ETH smart contract is at most 24KB (EIP-170: Contract code
                 size limit)
           ●     the size of the proof is constant and small (~200 Bytes)
           ●     the size of the verification key Sv is linear in the size of the input !!! ← It might
                 exceed 24KB
    andrea.vitaletti@uniroma1.it
*[embedded images: img-029-094.png (500x151), img-029-095.png (500x151)]*

## Page 30 — Image Authenticity is important
       Image Authenticity is important
                                                                                             But online images are edited…
                                                                                                                                  It is not possible to verify
                                                                                                                                  the C2PA signature of an
                                                           AUTHENTICITY                                                           edited image without
                                                                                                                                  accessing the original one
                                   Della Monica, Visconti, Vitaletti, Zecchini Trust Nobody: Privacy-Preserving Proofs for Edited Photos with Your Laptop
    andrea.vitaletti@uniroma1.it
*[embedded images: img-030-096.png (500x151), img-030-097.png (500x151), img-030-098.png (512x512), img-030-099.png (512x512), img-030-100.png (512x512), img-030-101.png (512x512), img-030-102.png (380x133), img-030-103.png (1238x258), img-030-104.png (842x752)]*

## Page 31 — Proof of Provenance
       Proof of Provenance
       a ZK-Proof to link two images, an original (and secret) image and the corresponding edited (and public)
       image
         The verification of the image hash (used for the
         signature) represents by far the most demanding    public statement
         computation.
                                                               EImg                       Sign
                                                                        transformation
              witness                                                   (i.e. editing)
                                                              edited
                   OImg                                                                  signature
                                                              image
                                                                 - Sign is the signature of OImg
                 original
                  image                                          - EImg = transformation(OImg)
                                     Prover                                                          Veriﬁer
    andrea.vitaletti@uniroma1.it
*[embedded images: img-031-105.png (500x151), img-031-106.png (500x151), img-031-107.png (512x512), img-031-108.png (512x512), img-031-109.png (512x512), img-031-110.png (512x512), img-031-111.png (512x512), img-031-112.png (512x512), img-031-113.png (512x512), img-031-114.png (512x512), img-031-115.png (512x512), img-031-116.png (512x512), img-031-117.png (512x512), img-031-118.png (512x512), img-031-119.png (512x512), img-031-120.png (512x512), img-031-121.png (1013x160), img-031-122.png (1013x160)]*

## Page 32 — ZK-Snark for images
        ZK-Snark for images
      [NT S&P2016]                                                                   [DB RWC2023]
      Image authenticity through cryptography.                                       Image authenticity adopting Lattice Hash and Poseidon
      Extremely computational intensive                                              Hash for digital signatures.
      (e.g., tests on 128×128 images)
                                                                                     Test on 30 MP image but signiﬁcant requirements on the
                                                                                     computing platform.
                                 [KHSS 2022]                                                       [LHCLCC MIPR2023] [concurrent work]
                                 Image authenticity adopting digital signatures from cameras but   Image authenticity proves correctness of a transformation
                                 deviating from C2PA (2021) standard .                             considering only a small portion of an image.
                                 Tests on HD image either missing conﬁdentiality (computing on     Experimental results similar to [KHSS 2022] when the
                                 AWS) or relying on HPC.                                           entire image is involved.
      [NT S&P2016] A. Naveh and E. Tromer, “PhotoProof: Cryptographic Image Authentication for Any Set of Permissible Transformations         ” - S&P - 2016
      [KHSS 2022] D. Kang, T. Hashimoto, I. Stoica, and Y. Sun, “ZK-IMG: Attested Images via Zero-Knowledge Proofs to Fight Disinformation.   ” - arXiv.org - 2022
      [DB RWC2023] T. Datta and D. Boneh, “Using zk-proofs to ﬁght disinformation ” - RWC - 2023
      [LHCLCC MIPR2023] K. Li, C. Hsu, M. Chang, F. Liu, S. Chien, and W. Chen, “Region-aware photo assurance system for image authentication      ” - MIPR - 2023
    andrea.vitaletti@uniroma1.it
*[embedded images: img-032-123.png (500x151), img-032-124.png (500x151)]*

## Page 33 — Our Results
       Our Results
                                     We propose a system to prove image authenticity guaranteeing :
               1       Low memory consumption
                       for the prover                                           2      Succinct Fraud Proofs
                                                                                       fast veriﬁcation for usability
                       (no HPC, your laptop is just ﬁne)                               (e.g., browsers)
                                                                                       and compactness for blockchains
                     Conﬁdentiality of the
              3      original image (no TTP) and authenticity                  4       Compliancy with C2PA standard
                                                                                       (at an additional, still aﬀordable,
                     of the transformed image deﬁned and
                     proved                                                            cost for proof computation and size)
                     (starting with [NT S&P2016])
    andrea.vitaletti@uniroma1.it
*[embedded images: img-033-125.png (500x151), img-033-126.png (500x151)]*

## Page 34 — Key idea: image tiling
       Key idea: image tiling
                                                                                                       Split the image into several smaller tiles.
                                                                                                       For each tile, a ZKP can be defined,
                                                                       …                               enabling hashing for a shorter witness
                                                                                                       and producing multiple hashes that
                                                                                                       represent different subimages.
     For large images proving knowledge of   Each tile has a reduced dimension and it is possible to
       a pre-image of the hash is the real               split the computational eﬀort
                  bottleneck
                                                It is important that the transformation of the full image can be computed working locally tile by tile.
                                                                          Many natural transformations follow this approach.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-034-127.png (500x151), img-034-128.png (500x151), img-034-129.png (512x512), img-034-130.png (512x512), img-034-131.png (1181x505), img-034-132.png (2048x2048)]*

## Page 35 — SHAxxx
         SHAxxx
    andrea.vitaletti@uniroma1.it
*[embedded images: img-035-136.png (500x151), img-035-137.png (500x151), img-035-138.png (884x348), img-035-139.png (1202x305), img-035-140.png (380x133)]*

## Page 36 — Application: NFT for Confidential Assets
       Application: NFT for Confidential Assets
                                                                                                    Public                            NO SCARCITY
                       NFT smart contract
                               t.id,
                               t.data,
                               t.owner
                                                                      IPFS
                                                                                          Naive Solution:
                                                                                          Encrypt the artwork only to the owner
                                                                                          This can limit the transfer (and thus the value) of the
                                                                                          owned asset .
                                            Della Monica, Visconti, Vitaletti, Zecchini Public Channel-Based Fair Exchange Protocols with Advertising
    andrea.vitaletti@uniroma1.it
*[embedded images: img-036-141.png (500x151), img-036-142.png (500x151), img-036-143.png (512x512), img-036-144.png (512x512), img-036-145.png (225x225), img-036-146.png (225x225), img-036-147.png (512x512), img-036-148.png (512x512), img-036-149.png (225x225), img-036-150.png (512x512), img-036-151.png (512x512), img-036-152.png (512x512), img-036-153.png (512x512)]*

## Page 37 — Proof the ownership of encrypted asset
       Proof the ownership of encrypted asset
                                                                                       claim
                                                         EImg
                                                                  transformation   Hash_OImg
                                                        edited
                                                        image        C_OImg         Comm_Key
          secret witness
                                            𝛑 proof
            Key             OImg
                                            - Hash_OImg is the hash of OImg
                                   Prover   - EImg = transformation(OImg)                        Veriﬁer
                                            - C_OImg is the Enc of the OImg with Key
         encryption original
            key      image                  - Comm_key is the comm. of the key used in the Enc
    andrea.vitaletti@uniroma1.it
*[embedded images: img-037-154.png (500x151), img-037-155.png (500x151), img-037-156.png (512x512), img-037-157.png (512x512), img-037-158.png (512x512), img-037-159.png (512x512), img-037-160.png (512x512), img-037-161.png (512x512), img-037-162.png (512x512), img-037-163.png (512x512), img-037-164.png (512x512), img-037-165.png (512x512), img-037-166.png (512x512), img-037-167.png (512x512), img-037-168.png (512x512), img-037-169.png (512x512), img-037-170.png (512x512), img-037-171.png (512x512)]*

## Page 38 — Fair exchange of confidential assets over a
    Fair exchange of confidential assets over a
    Blockchain
           Smart Contract                                                                                              Buyer
                                                                                                     If key can decrypt the image:
                                                                                                            The protocol ends, the buyer becomes
                                                                                                            the new owner, and the seller receives
                                                                                                            the funds.
                                                                                                     else:
            I.   Compute Diffie-Hellman key.
           II.   Compute the shared key.
                                                             Complaining by sending his secret key
          III.   Decrypt the key.
                                                                    to the smart contract.
          IV.    Check .
                 if so, buyer becomes the new owner, and the seller receives the funds
                 otherwise, the NFT is burned and the bid is refunded to the buyer
    andrea.vitaletti@uniroma1.it
*[embedded images: img-038-172.png (500x151), img-038-173.png (500x151), img-038-174.png (512x512), img-038-175.png (512x512), img-038-176.png (512x512), img-038-177.png (512x512), img-038-178.png (512x512), img-038-179.png (512x512), img-038-180.png (140x97), img-038-181.png (140x97), img-038-182.png (485x109), img-038-183.png (485x109), img-038-184.png (725x113), img-038-185.png (725x113), img-038-186.png (1141x113), img-038-187.png (1141x113), img-038-188.png (1241x118), img-038-189.png (1241x118), img-038-190.png (512x512), img-038-191.png (512x512), img-038-192.png (512x512), img-038-193.png (512x512)]*

## Page 39 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-039-194.png (500x151), img-039-195.png (500x151), img-039-196.png (1107x600), img-039-197.png (1098x367)]*
