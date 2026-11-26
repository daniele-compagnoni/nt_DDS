## Page 1 — Consensus
                                   Consensus
                                    Andrea Vitaletti
    andrea.vitaletti@uniroma1.it
*[embedded images: img-001-000.png (500x151), img-001-001.png (500x151)]*

## Page 2 — What is blockchain?
     What is blockchain?
                                                                                  atomic events supported
             DIFFICULT: from trust to consensus (i.e. decentralized governance)   by the protocol
          A distributed ledger that can record transactions in an
          immutable, verifiable and permanent way
                         EASY                                  MORE COMPLEX
          What transactions are recorded and in which order (CONSENSUS)?
          ❏ permissioned
          ❏ permissionless
          Who can read the transaction written in chain or make new proposals?
          ❏ private
          ❏ public
    andrea.vitaletti@uniroma1.it
*[embedded images: img-002-002.png (500x151), img-002-003.png (500x151)]*

## Page 3 — INFORMATION
                                               INFORMATION
             DELAY
                                               ASYMMETRY
                                   CONSENSUS
    andrea.vitaletti@uniroma1.it
*[embedded images: img-003-004.png (500x151), img-003-005.png (500x151), img-003-006.png (300x168), img-003-007.png (317x159), img-003-008.png (317x159)]*

## Page 4 — How does a transaction get into the blockchain
    How does a transaction get into the blockchain
                                      CONSENSUS
    andrea.vitaletti@uniroma1.it
*[embedded images: img-004-009.png (500x151), img-004-010.png (500x151), img-004-011.png (850x424)]*

## Page 5 — How does a transaction get into the blockchain
    How does a transaction get into the blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-005-012.png (500x151), img-005-013.png (500x151), img-005-014.png (1024x532)]*

## Page 6 — Up to now … consensus is magically given
    Up to now … consensus is magically given
                           Hash Functions
                                                   P2P communication
                                                   protocols
                           Asymmetric Encryption
                                                   Consensus: Zeus solves all the
                            Merkle Trees
                                                   complexity due to the distributed
                                                   nature of the blockchain and let
                                                   everybody knows immediately what
                                                   pending transactions are included
                                                   into the next block, namely we have
                            Key-value Databases    a free solution to consensus
    andrea.vitaletti@uniroma1.it
*[embedded images: img-006-015.png (500x151), img-006-016.png (500x151), img-006-017.png (980x980), img-006-018.png (200x200), img-006-019.png (200x200), img-006-020.png (200x200), img-006-021.png (200x200), img-006-022.png (512x512), img-006-023.png (512x512), img-006-024.png (980x980), img-006-025.png (512x512), img-006-026.png (512x512), img-006-027.png (250x380)]*

## Page 7 — References
    References
         ●     [1]http://www.distributedsystemscourse.com/
         ●     [2]https://medium.com/s/story/lets-take-a-crack-at-understanding-distributed-consensus-dad23d0dc
               95
         ●     [3]https://www.youtube.com/watch?v=naNyQIIUTaE
         ●     [4] https://cnitarot.github.io/courses/ds_Fall_2020/consensus.pdf
         ●     [5] http://elaineshi.com/docs/blockchain-book.pdf
         ●     [6] https://decentralizedthoughts.github.io/start-here/
         ●     [7] http://www.cs.yale.edu/homes/aspnes/classes/465/notes.pdf
         ●     [8] https://d28rh4a8wq0iu5.cloudfront.net/bitcointech/readings/princeton_bitcoin_book.pdf
    andrea.vitaletti@uniroma1.it
*[embedded images: img-007-028.png (500x151), img-007-029.png (500x151)]*

## Page 8 — Distributed
    Distributed
        Both distributed, but quite diﬀerent … Why?
       Source: https://www.weetech.de/en/news-info/tester-abc/distributed-system-1/   inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-008-030.png (500x151), img-008-031.png (500x151), img-008-032.png (556x400), img-008-033.png (1000x667)]*

## Page 9 — Some relevant questions
     Some relevant questions
            ●     Are nodes known in advance?
            ●     Are nodes always active?
            ●     Can I guarantee messages arrive?
            ●     After how much time?
            ●     Can I guarantee message integrity?
            ●     Can I guarantee the origin of a message?
            ●     Can I order messages?
            ●     Can I expect malicious behaviors?
            ●     …
    andrea.vitaletti@uniroma1.it
*[embedded images: img-009-034.png (500x151), img-009-035.png (500x151), img-009-036.png (556x400), img-009-037.png (1000x667)]*

## Page 10 — A simple model: graph
     A simple model: graph
                              nodes process messages exchanged over links
    andrea.vitaletti@uniroma1.it
*[embedded images: img-010-038.png (500x151), img-010-039.png (500x151), img-010-040.png (556x400), img-010-041.png (1000x667)]*

## Page 11 — Concurrency and lack of a global clock
    Concurrency and lack of a global clock
                                                                                               time and order of
                                                                                               events are
                                                                                               fundamental
                                                                                               obstacles in a system
                                                                                               of distributed
                                                                                               computers that are
                                                                                               spatially separated.
              Lamport, L (1978). Time, Clocks and Ordering of Events in a Distributed System
                                                                                                                       inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-011-042.png (500x151), img-011-043.png (500x151), img-011-044.png (875x750)]*

## Page 12 — Failures
     Failures
            ●     links are reliable, otherwise there is no way to achieve consensus (e.g. TCP fairly reliable!)
            ●     Nodes are not:
                    a.    Crash-fail: The node stops working without warning (e.g., the computer crashes).
                    b.    Byzantine: The node behaves arbitrarily.
                             i.    Irrelevant in controlled environments (e.g., Google or Amazon data centers) where there is presumably no
                                   malicious behavior.
                             ii.   Adversarial Context. Basically, when a decentralized set of independent actors serve as nodes in the network,
                                   these actors may choose to act in a “Byzantine” manner: maliciously choose to alter, block, or not send
                                   messages at all
                                                                                                                                      inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-012-045.png (500x151), img-012-046.png (500x151)]*

## Page 13 — Consensus
    Consensus
                           Hash Functions
                                                   P2P communication
                                                   protocols
                           Asymmetric Encryption
                                                   Consensus
                            Merkle Trees
                            Key-value Databases
    andrea.vitaletti@uniroma1.it
*[embedded images: img-013-047.png (500x151), img-013-048.png (500x151), img-013-049.png (980x980), img-013-050.png (200x200), img-013-051.png (200x200), img-013-052.png (200x200), img-013-053.png (200x200), img-013-054.png (512x512), img-013-055.png (512x512), img-013-056.png (980x980), img-013-057.png (512x512), img-013-058.png (512x512)]*

## Page 14 — Message passing
     Message passing
          1) Synchronous
            ●     Messages will be delivered within some fixed, known amount of time
            ●     The protocol knows a fixed upper bound on how long a message will take to
                  reach its destination
            ●     Protocols can be organized in rounds
          In real-world, distributed system can crash or go offline and messages can be
          dropped, duplicated, delayed, or received out of order.
          2) Asynchronous
          There is no upper bound on the amount of time nodes may take to receive,
          process and respond to an incoming message
                                                                                       inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-014-059.png (500x151), img-014-060.png (500x151)]*

## Page 15 — Consensus
    Consensus
      In distributed systems and blockchain, a consensus algorithm allows a group of distributed
      nodes to agree on a common value or state, even when some nodes may fail or behave
      maliciously.
      1. Agreement
      All honest (non-faulty) nodes should eventually agree on the same value.
      2. Validity
      The value decided by the nodes must satisfy the rules of the protocol.
      (e.g. must have been proposed by some node)
      3. Termination
      Every honest node should eventually reach a decision
                                                                                             inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-015-061.png (500x151), img-015-062.png (500x151), img-015-063.png (972x972)]*

## Page 16 — A step back: no failures, synchronous
     A step back: no failures, synchronous
     communications
          Assumptions:
            ●     No failures                     In a single round, all nodes receive the values
                                                  proposed by the other nodes → they all have
            ●     Synchronous communications      the same picture
          Protocol: send your local view to all nodes
          Consensus: apply any deterministic function of the observed values to decide a value (e.g.
          the minimum value)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-016-064.png (500x151), img-016-065.png (500x151)]*

## Page 17 — Crash failures, synchronous communications
     Crash failures, synchronous communications
          Assumptions:
            ●     Any process can crash and once crashed does not recover
            ●     At most f processes can crash
            ●     Synchronous communications
          Protocol: send your local view to all nodes
          Consensus: After f+1 rounds, all non-faulty nodes have the same picture and can achieve
          consensus
    andrea.vitaletti@uniroma1.it
*[embedded images: img-017-066.png (500x151), img-017-067.png (500x151)]*

## Page 18 — Intuition
     Intuition
       ●     If a process p crashes in a round, then any subset of the messages sent by p in this
             round can be lost
       ●     Key: all processes must be sure that all processes that did not crashed have the same
             information (i.e. same picture)
       ●     Worst case: A process fail in each round, after sending its value to another process
               ○ f+1 rounds are sufficient if at most f failures occur.
                1           0         1,0,1,1        0             1,0,1,1   0
                    p1          p2        p1             p2            p1        p2
                    p4          p3        p4             p3            p4        p3
                1           1         1, ,1,1        1, ,1,1       1,0,1,1   1,0,1,1
                                     p2 crashes after sending
                                     its value to p1, but before
                                     sending it to p2 and p3
                                                                                                rounds
    andrea.vitaletti@uniroma1.it
*[embedded images: img-018-068.png (500x151), img-018-069.png (500x151)]*

## Page 19 — Consensus in Asynchronous systems: Fischer,
    Consensus in Asynchronous systems: Fischer,
    Lynch, and Paterson (aka FLP) impossibility
                                   Even a single faulty process makes it impossible to
                                   reach consensus among deterministic asynchronous
                                   processes.
                                                              Non termination
                                                                                                                         inspired by [1]
    andrea.vitaletti@uniroma1.it     https://www.the-paper-trail.org/post/2008-08-13-a-brief-tour-of-ﬂp-impossibility/
*[embedded images: img-019-070.png (500x151), img-019-071.png (500x151), img-019-072.png (519x827)]*

## Page 20 — FLP Main Result
     FLP Main Result
                                            UNBOUNDED
                                            MESSAGE
                 CASE 1            sender   DELAY
                                                                   The receiver cannot
                                                        receiver   discriminate between
                                                                   CASE 1 and CASE 2
                                            NODE
                                            FAILURE
                 CASE 2            sender
    andrea.vitaletti@uniroma1.it
*[embedded images: img-020-073.png (500x151), img-020-074.png (500x151), img-020-075.png (643x129), img-020-076.png (643x101)]*

## Page 21 — Circumvent FLP
     Circumvent FLP
                                                      Ben-Or’s protocol: Designed for a message-passing
                                                      system, it tolerates t < n/2 crash failures, and requires
                                                      exponential expected time to converge in the worst
                                                      case
            ●       Timeouts ← failure detector!
            ●       Non-determinism ←
            ●       Partial Synchronous
                     ○ There is a bound, but it is unknown
                     ○ Bound is known and holds after T
            ●       Strong Primitives
                     ○ shared-memory
                                                                                                           ← “.. Initial conﬁguration …”
             https://arxiv.org/pdf/cs/0209014.pdf
                                                                https://dl.acm.org/doi/10.1145/800221.806707
    andrea.vitaletti@uniroma1.it
*[embedded images: img-021-077.png (500x151), img-021-078.png (500x151), img-021-079.png (653x637)]*

## Page 22 — Circumvent FLP: Timeouts
      Circumvent FLP: Timeouts
          If no progress is being made on deciding the next value, wait a timeout, then start the steps
          all over again.
            ●     Paxos and Raft protocol approach
            ●     Simple majority
          Remember: Processes can not act maliciously and lie (i.e Byzantine) → ok in
          permissioned blockchain
                                                                                               inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-022-080.png (500x151), img-022-081.png (500x151)]*

## Page 23 — So far …
     So far …
            ●     Only crash failures
                    ○     Processes can not act maliciously and lie (i.e Byzantine)
                    ○     Ok in permissioned blockchain
            ●     In synchronous systems we have a f+1 rounds consensus algorithm that can tolerate f
                  failures, f < n
            ●     In asynchronous systems
                    ○     we can not solve consensus
                    ○     … unless we change some assumptions
    andrea.vitaletti@uniroma1.it
*[embedded images: img-023-082.png (500x151), img-023-083.png (500x151)]*

## Page 24 — oral messages: content is defined by the sender, point-to-point
        oral messages: content is defined by the sender, point-to-point
                                          inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-024-084.png (500x151), img-024-085.png (500x151), img-024-086.png (726x376), img-024-088.png (725x131), img-024-089.png (735x698), img-024-090.png (571x600), img-024-091.png (571x600), img-024-092.png (571x600), img-024-093.png (571x600), img-024-094.png (86x86), img-024-095.png (86x86), img-024-096.png (86x86), img-024-097.png (86x86)]*

## Page 25 — agreement
                                                                        agreement
                                                                                    validity
                Termination is guaranteed by the synchronous round-based structure of
                the Byzantine protocol
    andrea.vitaletti@uniroma1.it
*[embedded images: img-025-098.png (500x151), img-025-099.png (500x151), img-025-100.png (725x131)]*

## Page 26 — How many traitors are tolerable?
                             How many traitors are tolerable?
          LEMMA: there is no solution with fewer than 3m+1 generals
          to cope with m traitors.
           https://youtu.be/_e4wNoTV3Gw
                                                                inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-026-101.png (500x151), img-026-102.png (500x151)]*

## Page 27 — Proof Intuition
                                           Proof Intuition
                                                         ●   Assume a solution exists →
                                                             There is a correct Byzantine
                                                             agreement protocol that works
                                                             for 3m generals (i.e. <3m+1)
                                                             with m traitors
                                                         ●   Group Generals
                                       m                 ●   Simulate each group as a single
                                   SIMULATION                general → messages from
                                                             members of a group appears as
                        m                        m
                                                             delivered from the simulated
                                                             general
                                                         ●   This will bring to a
                                                             contradiction of the base case 3
                                                             generals 1 traitor
    andrea.vitaletti@uniroma1.it
*[embedded images: img-027-103.png (500x151), img-027-104.png (500x151), img-027-105.png (571x600), img-027-106.png (571x600), img-027-107.png (571x600), img-027-108.png (571x600), img-027-109.png (571x600), img-027-110.png (571x600), img-027-111.png (571x600), img-027-112.png (571x600), img-027-113.png (571x600), img-027-114.png (571x600), img-027-115.png (86x86), img-027-116.png (86x86), img-027-117.png (86x86), img-027-118.png (86x86), img-027-119.png (86x86), img-027-120.png (86x86), img-027-121.png (86x86), img-027-122.png (86x86), img-027-123.png (86x86), img-027-124.png (86x86)]*

## Page 28 — A solution exists if there are at least 3m+1 generals to
            A solution exists if there are at least 3m+1 generals to
            cope with m traitors
          “the problem is solvable if and only if more than two thirds of the
          generals are loyal”
                                                                       inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-028-125.png (500x151), img-028-126.png (500x151)]*

## Page 29 — Solution (by induction)
                     Solution (by induction)
           ■     Oral Messages OM(m): solution to BGP if ≤m traitors
           ■     No traitors OM(0)    m traitors
                                                            ● OM(0)
                                                            ● C sends the command
                                                            ● L execute
                                                   attack
                                          attack
                                                                              inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-029-127.png (500x151), img-029-128.png (500x151), img-029-129.png (571x600), img-029-130.png (571x600), img-029-131.png (571x600), img-029-132.png (571x600), img-029-134.png (492x79)]*

## Page 30 — Solution (by induction)
                                            Solution (by induction)
                                   attack
                                                                       attack
                                                        attack
                                                                                                    ● OM(m), m>0
                                                                                                    ● C sends the command
                                                                                                    ● L
                                                                                                      ●  Record the command
                        attack                      attack                        attack              ●  Use OM(m-1) to inform
                                                                                                         the others
                        attack                      attack                        attack              ●  vote by majority
                        attack                      attack                        attack
                        attack                      attack                        attack
                     all loyal obey the same order, which is the one given by the loyal commander
                                                                                                                       inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-030-135.png (500x151), img-030-136.png (500x151), img-030-137.png (571x600), img-030-138.png (571x600), img-030-139.png (571x600), img-030-140.png (571x600)]*

## Page 31 — Solution (by induction)
                                            Solution (by induction)
                                   attack
                                                                       retreat
                                                         attack                            ● OM(m), m>0
                                                                                           ● C sends the command
                                                                                           ● L
                                                                                             ●  Record the command
                                                                                             ●  Use OM(m-1) to inform
                        attack                       attack                      attack         the others
                        attack                       attack                      attack      ●  vote by majority
                        retreat                      retreat                     retreat
                        attack                      attack                       attack
                                            all loyal obey the same order                                     inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-031-141.png (500x151), img-031-142.png (500x151), img-031-143.png (571x600), img-031-144.png (571x600), img-031-145.png (571x600), img-031-146.png (86x86), img-031-147.png (86x86)]*

## Page 32 — Soluzione (by induction)
                                         Soluzione (by induction)
                                   attack
                                                                       attack
                                                         attack                                        ● OM(m), m>0
                                                                                                       ● C sends the command
                                                                                                       ● L
                                                                                                         ●  Record the command
                                                                                                         ●  Use OM(m-1) to inform
                        attack                       attack                       ???                       the others
                        attack                       attack                       ???                    ●  vote by majority
                        ???                          ???                          ???
                        attack                       attack                       ???
                        all loyal obey the same order, which is the one given by the loyal commander
                                                                                                                          inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-032-148.png (500x151), img-032-149.png (500x151), img-032-150.png (571x600), img-032-151.png (571x600), img-032-152.png (571x600), img-032-153.png (86x86), img-032-154.png (86x86)]*

## Page 33 — Why not deterministic function of the
     Why not deterministic function of the
     observed values to decide a value (e.g. the
     minimum value)
                                   The malicious can
                                      always win!
    andrea.vitaletti@uniroma1.it
*[embedded images: img-033-155.png (500x151), img-033-156.png (500x151)]*

## Page 34 — UNPRACTICAL
    UNPRACTICAL
     Slow: # of messages → Keep n,m small
                       m          # messages
                       (traitors)
                       0           n (one for each lieutenants)
                       1           n^2
                       2           n^3
                       3           n^4
                       ...         ...
     O(n^m)<-- (n-1)(n-2)..(n-m)
     Player ﬁx and known in advance → acceptable in permissioned blockchain
     Synchronous
                                            https://homepage.cs.uiowa.edu/~ghosh/11-11-04.pdf   inspired by [2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-034-157.png (500x151), img-034-158.png (500x151), img-034-159.png (650x408)]*

## Page 35 — Oral messages + signature
     Oral messages + signature
     Point-to-point message, such that :
     A4. (a) A loyal general's signature cannot be forged, and any alteration of the contents of
               his signed messages can be detected.
         (b) Anyone can verify the authenticity of a general's signature.
       Note that we make no assumptions about a traitorous general's signature. In particular, we
       allow his signature to be forged by another traitor, there by permitting collusion among the
       traitors
    andrea.vitaletti@uniroma1.it
*[embedded images: img-035-160.png (500x151), img-035-161.png (500x151), img-035-162.png (492x79)]*

## Page 36 — Oral messages + signature
     Oral messages + signature
     A three-general solution does exist.
     Signature list:                                     m:1         m:1:2              m:1:2:3
     m:1 → m signed by 1
     m:1:2 → m:1 signed by 2                         1          2               3
                                   1                                                1
              retreat:1                   attack:1             attack:1                     attack:1
                           retreat:1:2                                        attack:1:2
                     2                      3                        2                        3
                             attack:1:3                                      retreat:1:3
          The loyal lieutenants achieve consensus                            DISCARD!
          applying some choice function on the set of
          values
    andrea.vitaletti@uniroma1.it
*[embedded images: img-036-163.png (500x151), img-036-164.png (500x151)]*

## Page 37 — PBFT Practical (i.e. asynchronous) BFT … still
    PBFT Practical (i.e. asynchronous) BFT … still
    scalability issues!
                                                                                                                                                   ●   all messages are cryptographically
                                                                                                                                                       signed by the sender and these
                                                                                                                                                       signatures cannot be subverted by the
                                                                                                                                                       adversary
                                                                                                                                                   ●   the sender keeps transmitting the
                                                                                                                                                       message until it is received by the
                                                                                                                                                       destination
                                                                                                                                                   ●   O(N^2)
    https://coredevs.medium.com/an-introduction-to-pbft-consensus-algorithm-11cbd90aaec#:~:text=Overview,(such%20as%20falsifying%20information).                                inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-037-165.png (500x151), img-037-166.png (500x151), img-037-167.png (1240x570)]*

## Page 38 — A long story
     A long story
                                                                           https://salemal.medium.com/a-paper-review-the-bedrock-of-bft-a-uniﬁed-platform-for-bft-protocol-design-and-implementa
             https://www.usenix.org/conference/nsdi24/presentation/amiri
    andrea.vitaletti@uniroma1.it                                           tion-4a9fc7854866
*[embedded images: img-038-168.png (500x151), img-038-169.png (500x151), img-038-170.png (850x511)]*

## Page 39 — …. if we can limit consensus to a set of nodes with a bound on the number of malicious nod
          …. if we can limit consensus to a set of nodes with a bound on the number of malicious nodes
    andrea.vitaletti@uniroma1.it
*[embedded images: img-039-171.png (500x151), img-039-172.png (500x151)]*

## Page 40 — So far …
    So far …
         Protocol complexity is mostly due to:
           ●      knowledge of every node in the network … they cannot join and leave at any time
           ●      ont-to-one communication (not in PBFT-like) … every node communicating with every
                  other node (i.e., quadratic communication overhead).
           ●      one-machine one vote → does not deal with virtualization → unlimited machines for
                  an attacker
         It doesn’t scale well and doesn’t work in open, permissionless systems where anyone can
         join and leave the network at any time.
                                                                                            inspired by [1,2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-040-173.png (500x151), img-040-174.png (500x151)]*

## Page 41 — From BFT to Blockchain
    From BFT to Blockchain
                https://andreavitaletti.github.io/serve/slides/from_BFT_to_Blockchain.html
    andrea.vitaletti@uniroma1.it
*[embedded images: img-041-175.png (500x151), img-041-176.png (500x151)]*

## Page 42 — Finality
    Finality
           ●      Finality is the guarantee that, once consensus has been reached on a fact (e.g., a
                  transaction), that decision cannot be reverted or replaced by a conflicting one.
           ●      So far, we have considered deterministic finality: once a transaction is finalized, it
                  cannot later be reverted, assuming the protocol's safety assumptions hold.
                                                                                                    inspired by [1,2]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-042-177.png (500x151), img-042-178.png (500x151)]*

## Page 43 — What is consensus in blockchain?
     What is consensus in blockchain?
       An agreement among the peers on the order of the blocks and consequently of
       the transactions
       Goal: same exact copy of the blockchain in each node
       How to add a block:
        1. A node leader (i.e. commander) proposes a block as a candidate to be the
           next block in the blockchain
        2. The other peers ( i.e. lieutenant) reach consensus on the proposed block
        https://medium.com/cryptronics/proof-of-work-is-not-a-consensus-protocol-understanding-the-basics-of-blockchain-consensus-30aac7e845c8
    andrea.vitaletti@uniroma1.it
*[embedded images: img-043-179.png (500x151), img-043-180.png (500x151)]*

## Page 44 — Remember: a block proposal is made of valid transactions otherwise will be
                Remember: a block proposal is made of valid transactions otherwise will be
                                       immediately discarded
    andrea.vitaletti@uniroma1.it
*[embedded images: img-044-181.png (500x151), img-044-182.png (500x151), img-044-183.png (1024x532)]*

## Page 45 — Why not a random election of the leader
     Why not a random election of the leader
          ● Impersonate more nodes is easy and cheap → sybil attack
          ● Increase probability of winning → unfair
    andrea.vitaletti@uniroma1.it
*[embedded images: img-045-184.png (500x151), img-045-185.png (500x151), img-045-186.png (937x472), img-045-187.png (1200x769), img-045-188.png (1200x769)]*

## Page 46 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-046-189.png (500x151), img-046-190.png (500x151), img-046-191.png (554x554), img-046-192.png (1000x1000)]*

## Page 47 — Simplest consensus algorithm
    Simplest consensus algorithm
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-047-193.png (500x151), img-047-194.png (500x151)]*

## Page 48 — Simplest
    Simplest
                                   node1   node2                  node3
                                             NOVELTY: Gossiping
                                                                          inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-048-195.png (500x151), img-048-196.png (500x151)]*

## Page 49 — Simplest
    Simplest
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-049-197.png (500x151), img-049-198.png (500x151)]*

## Page 50 — Simplest
    Simplest
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-050-199.png (500x151), img-050-200.png (500x151)]*

## Page 51 — Works if a single node makes the proposal
       Works if a single node makes the proposal
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-051-201.png (500x151), img-051-202.png (500x151)]*

## Page 52 — If “simultaneous” proposals → fork!
       If “simultaneous” proposals → fork!
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-052-203.png (500x151), img-052-204.png (500x151)]*

## Page 53 — If “simultaneous” proposals → fork!
       If “simultaneous” proposals → fork!
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-053-205.png (500x151), img-053-206.png (500x151)]*

## Page 54 — fork resolution                     Fork resolution
       fork resolution                     Fork resolution
                                           pick the longest
                                           branch
                                   node1       node2          node3
    andrea.vitaletti@uniroma1.it
*[embedded images: img-054-207.png (500x151), img-054-208.png (500x151)]*

## Page 55 — fork resolution
       fork resolution
                                                           Only the
                                                           longest branch
                                                           keep growing,
                                                           the shortest is
                                                           abandoned
                                   node1   node2   node3
                                                                  inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-055-209.png (500x151), img-055-210.png (500x151)]*

## Page 56 — Only the
                                                           Only the
                                                           longest branch
                                                           keep growing,
                                                           the shortest is
                                                           abandoned
                                   node1   node2   node3
                                                                  inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-056-211.png (500x151), img-056-212.png (500x151)]*

## Page 57 — Instead of every node agreeing on a value, all the nodes agree on the probability of the
            Instead of every node agreeing on a value, all the nodes agree on the probability of the
            value being correct.
            We’re growing the longest chain, and each new block lowers the probability of a
            malicious nodes trying to build another valid chain.
            The consensus can “change” over time
                                                 Probabilistic Finality
                                                                                              inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-057-213.png (500x151), img-057-214.png (500x151)]*

## Page 58 — We need time ;-)
    We need time ;-)
         To reach consensus on the longest branch we need to be
         informed before the situation will possibly change
         If the network is slow a node can become aware of the
         longest branch when it is no longer the longest (at least
         locally from its point of view) and consequently I will not
         agree and reach the consensus
         A node can add blocks much faster than learning from
         other blocks → new forks
                                                                       inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-058-215.png (500x151), img-058-216.png (500x151), img-058-217.png (515x388)]*

## Page 59 — Solution
    Solution
         Slow down adding blocks
         Sleep a random amount of time before adding a block → random timer
         i.e. give time to the network to propagate the information
                                                                              inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-059-218.png (500x151), img-059-219.png (500x151), img-059-220.png (800x450)]*

## Page 60 — fork resolution: longest chain
       fork resolution: longest chain
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-060-221.png (500x151), img-060-222.png (500x151), img-060-223.png (800x450), img-060-224.png (1280x720), img-060-225.png (475x273)]*

## Page 61 — fork
       fork
       resolution:
       longest
       chain
                                                           Node 3 timer is
                                                           elapsed, it can
                                                           make the
                                                           proposal
                                   node1   node2   node3
                                   24        4      0             inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-061-226.png (500x151), img-061-227.png (500x151)]*

## Page 62 — fork
       fork
       resolution:
       longest
       chain
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-062-228.png (500x151), img-062-229.png (500x151)]*

## Page 63 — How much time ? Choosing a timeout
    How much time ? Choosing a timeout
         time until
         consensus                                 Choose timeout
         on                                        empirically
         block
                                                   in Bitcoin every 2
                                                   weeks
                                     time until
                                     first timer
                                     expires
                                                              inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-063-230.png (500x151), img-063-231.png (500x151)]*

## Page 64 — What if a node cheats
    What if a node cheats
        Cheats on what? … the content of the transaction
        no way, validator avoid broadcasting!
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-064-232.png (500x151), img-064-233.png (500x151), img-064-234.png (1024x532)]*

## Page 65 — What if a node cheats
    What if a node cheats
        Cheats on what? … the expiration of the timer!
        We need a cheat resistant timer.
        Time to solve a math problem that is
         ● Impossible to solve quickly
         ● Easy and fast to be verified
        Proof of Work is the proof that the required computational effort has been performed to
        solve the puzzle. Solving the puzzle is analogous to letting a timer run until it expires; once
        the puzzle is solved, the solver is entitled to propose the next block, and everyone can verify
        this entitlement by checking the proof.
                                                                                               inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-065-235.png (500x151), img-065-236.png (500x151)]*

## Page 66 — Proof of Work
    Proof of Work
       ●     computational power is a scarce resource
       ●     Anti-economic (hard) acquire more computational power →
             difficult sybil attack
       ●     Computational power to solve a math puzzle
              ○ Impossible to solve quickly (timer)
              ○ Easy and fast to be verified (proof)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-066-237.png (500x151), img-066-238.png (500x151), img-066-239.png (512x512), img-066-240.png (512x512)]*

## Page 67 — The puzzle
     The puzzle
        ●     No strategies to invert an hash    HASH
              function (i.e. Hard problem) →
              brute force
        ●     Verify (by peers) is easy if you
              know proof and challenge
                                                 HASH
    andrea.vitaletti@uniroma1.it
*[embedded images: img-067-241.png (500x151), img-067-242.png (500x151), img-067-243.png (512x512), img-067-244.png (512x512), img-067-245.png (1209x770), img-067-246.png (1196x766)]*

## Page 68 — Leader election
     Leader election
         Who solves the puzzle becomes leader: it proposes the block and it
         communicates it to peers
    andrea.vitaletti@uniroma1.it                 https://medium.com/loom-network/understanding-blockchain-fundamentals-part-2-proof-of-work-proof-of-stake-b6ae907c7edb
*[embedded images: img-068-247.png (500x151), img-068-248.png (500x151), img-068-249.png (1122x408), img-068-250.png (1122x408), img-068-251.png (489x512), img-068-252.png (489x512), img-068-253.png (512x512), img-068-254.png (512x512)]*

## Page 69 — How much time ? Choosing a timeout
    How much time ? Choosing a timeout
         time until
         consensus                                 Probabilistic:
         on                                        eventually we will
         block                                     reach consensus
                                                   choose timeout
                                                   empirically
                                                   in Bitcoin every 2016
                                                   blocks (~2 weeks)
                                     time until
                                     first timer
                                     expires
                                                              inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-069-255.png (500x151), img-069-256.png (500x151)]*

## Page 70 — How much time ? Choosing a timeout
    How much time ? Choosing a timeout
         time until
         consensus                                     Probabilistic:
         on                                            eventually we will
         block                                         reach consensus
                                                       choose timeout
                                                       empirically
                                                       in Bitcoin every 2016
                                                       blocks (~2 weeks)
                                     complexity of a
                                     mathematical
                                     puzzle
                                                                  inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-070-257.png (500x151), img-070-258.png (500x151)]*

## Page 71 — How to increase the complexity?
    How to increase the complexity?
         ●     brute force needs time to find a “matching
               solution”, i.e. hash(data | nounce) =
               0000xcv …
         ●     + zeros → - matching solutions →more
               time to find a matching one
                 ○ hash of size k
                 ○ prefix length 1 0 || 2^(k-1)
                 ○ p.l. 2 00||2^(k-2)
                 ○ p.l. j 0^j || 2^(k-j)
                                   Solution
                                   Space
    andrea.vitaletti@uniroma1.it
*[embedded images: img-071-259.png (500x151), img-071-260.png (500x151), img-071-261.png (1196x766)]*

## Page 72 — How to adjust difficulty
     How to adjust difficulty
     Bitcoin adjusts mining difficulty so that one new block is found every 10 minutes on average - It
     ensures that new blocks are created at a consistent rate - regardless of how many miners (or
     how much computational power) are active.
     SAMPLING:
     The difficulty is adjusted every 2016 blocks (~2 weeks) :
       ●     If the blocks were mined faster → increase difficulty
                                                                          https://mempool.space/graphs/mining/hashrate-diﬃculty
       ●     If they were mined slower → decrease difficulty
     factors:
       ●     The total hash rate of the network is a key factor, miners typically lead to higher difficulty.
             Advancements in mining technology can change difficulty levels. Market conditions can
             attract more miners.
     https://www.blockchain.com/explorer/blocks/btc/925987
    andrea.vitaletti@uniroma1.it
                                                                                https://en.bitcoin.it/wiki/Diﬃculty
*[embedded images: img-072-262.png (500x151), img-072-263.png (500x151), img-072-264.png (1883x650)]*

## Page 73 — Network
       Network
       Partitions
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-073-265.png (500x151), img-073-266.png (500x151)]*

## Page 74 — Network
       Network
       Partitions
                                                           Larger partitions
                                                           grow faster
                                                           (W.H.P)
                                                           More
                                                           computational
                                                           power
                                   node1   node2   node3
                                                                inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-074-267.png (500x151), img-074-268.png (500x151)]*

## Page 75 — Network
       Network
       Partitions
                                   node1   node2   node3
                                                           inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-075-269.png (500x151), img-075-270.png (500x151)]*

## Page 76 — A nice resource
     A nice resource
                                   https://andersbrownworth.com/blockchain/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-076-271.png (500x151), img-076-272.png (500x151), img-076-273.png (1591x818), img-076-274.png (1200x630)]*

## Page 77 — Do we trust in something?
     Do we trust in something?
          In cryptography we trust …. there are rational arguments to be convinced
          There is no backdoor for hashing … nobody can invert hash faster than others
                                          https://crypto.stackexchange.com/questions/45377/why-cant-we-reverse-hashes
    andrea.vitaletti@uniroma1.it
*[embedded images: img-077-275.png (500x151), img-077-276.png (500x151)]*

## Page 78 — Can we reverse
    Can we reverse
    hashes?
                                   https://crypto.stackexchange.com/questions/45377/why-cant-we-reverse-hashes
    andrea.vitaletti@uniroma1.it
*[embedded images: img-078-277.png (500x151), img-078-278.png (500x151), img-078-279.png (979x213), img-078-280.png (921x734)]*

## Page 79 — Ipse dixit
     Ipse dixit
        https://images.prismic.io/algorandcom/5e93c30105
        076be6c3439f67cc74064ac13765a1_founder-silvio.jp
        g?auto=compress%2Cformat
    andrea.vitaletti@uniroma1.it
*[embedded images: img-079-281.png (500x151), img-079-282.png (500x151), img-079-283.png (791x203), img-079-284.png (500x369)]*

## Page 80 — Discussion
         Discussion
          ❏      Brute force
                 ❏ + computational power → + probability to solve math puzzle
                 ❏ more than 50% (concentration) → win “W.h.p.”
          ❏      Computational power is a scarce resource
                 ❏ concentration is difficult (easier in the RND toy example)
                 ❏ “fairness” in probability of solving the puzzle
    andrea.vitaletti@uniroma1.it
*[embedded images: img-080-285.png (500x151), img-080-286.png (500x151)]*

## Page 81 — Reach an agreement (i.e. consensus) on the
    Reach an agreement (i.e. consensus) on the
    candidate block (i.e. the proposal made by the
    leader who won the puzzle)
         Now that a candidate block has been proposed by who won the math puzzle shall
         we record it in chain?
         Simple rules:
          ● The proposed block is valid (check by peers)
          ● The longest chain win → the chain supported by the majority of the
            computational power of the whole network of peers
    andrea.vitaletti@uniroma1.it
*[embedded images: img-081-287.png (500x151), img-081-288.png (500x151)]*

## Page 82 — How does a transaction get into the blockchain
    How does a transaction get into the blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-082-289.png (500x151), img-082-290.png (500x151), img-082-291.png (1024x532)]*

## Page 83 — BITCOIN transaction validation rules
     BITCOIN transaction validation rules
            ●     The transaction’s syntax and data structure must be
                                                                              ●   For each input, look in the main branch and the
                  correct.
           ●      Neither lists of inputs or outputs are empty.
                                                                                  transaction pool to find the referenced output
           ●      The transaction size in bytes is less than                      transaction. If the output transaction is missing for any
                  MAX_BLOCK_SIZE.                                                 input, this will be an orphan transaction. Add to the
           ●      Each output value, as well as the total, must be within         orphan transactions pool, if a matching transaction is
                  the allowed range of values (less than 21m coins, more          not already in the pool.
                  than 0).                                                    ●   For each input, if the referenced output transaction is a
           ●      None of the inputs have hash=0, N=–1 (coinbase                  coinbase      output,    it   must    have     at   least
                  transactions should not be re‐layed).                           COINBASE_MATURITY (100) confirmations.
           ●      nLockTime is less than or equal to INT_MAX.                 ●   For each input, the referenced output must exist and
           ●      The transaction size in bytes is greater than or equal to       cannot already be spent.
                  100.
                                                                              ●   Using the referenced output transactions to get input
           ●      The number of signature operations contained in the
                                                                                  values, check that each input value, as well as the
                  transaction is less than the signature operation limit.
                                                                                  sum, are in the allowed range of values (less than 21m
           ●      The unlocking script (scriptSig) can only push numbers
                  on the stack, and the locking script (scriptPubkey) must
                                                                                  coins, more than 0).
                  match isStandard forms (this rejects “non‐standard”         ●   Reject if the sum of input values is less than sum
                  transactions).                                                  of output values.
           ●      A matching transaction in the pool, or in a block in the    ●   Reject if transaction fee would be too low to get into an
                  main branch, must exist.                                        empty block.
           ●      For each input, if the referenced output exists in any      ●   The unlocking scripts for each input must validate
                  other transaction in the pool, the transaction must             against the corresponding output locking scripts.
                  be rejected.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-083-292.png (500x151), img-083-293.png (500x151)]*

## Page 84 — The longest chain win
    The longest chain win
         longest chain → The chain supported by the majority of the computational power
         of the whole network of peers
         Temporary Fork are possible and “quite” commons
                                           https://www.mangoresearch.co/blockchain-forks-explained/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-084-294.png (500x151), img-084-295.png (500x151), img-084-296.png (1398x312)]*

## Page 85 — 51% attack
    51% attack
                                                                              100 BTC
                          time                                                                try to reverse this
                                                                                              Bitcoin transfer.
      https://blog.goodaudience.com/what-is-a-51-attack-or-double-spend-attack-aa108db63474
    andrea.vitaletti@uniroma1.it
*[embedded images: img-085-297.png (500x151), img-085-298.png (500x151), img-085-299.png (301x167)]*

## Page 86 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-086-300.png (500x151), img-086-301.png (500x151), img-086-302.png (1400x290), img-086-303.png (1400x304), img-086-304.png (301x167)]*

## Page 87 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-087-305.png (500x151), img-087-306.png (500x151), img-087-307.png (1400x263), img-087-308.png (1400x333), img-087-309.png (301x167)]*

## Page 88 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-088-310.png (500x151), img-088-311.png (500x151), img-088-312.png (1400x322)]*

## Page 89 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-089-313.png (500x151), img-089-314.png (500x151), img-089-315.png (620x713)]*

## Page 90 — It is worth waiting, but how long?
    It is worth waiting, but how long?
                                         https://arxiv.org/pdf/2203.06357
    andrea.vitaletti@uniroma1.it
*[embedded images: img-090-316.png (500x151), img-090-317.png (500x151), img-090-318.png (761x389)]*

## Page 91 — https://www.investopedia.com/thmb/TTvPuc5LoAsj-BHAdAV5KyRcvwA=/660x0/filters:no_upscale():
                                                                                          https://www.investopedia.com/thmb/TTvPuc5LoAsj-BHAdAV5KyRcvwA=/660x0/filters:no_upscale():max_byte
    Why should miners participate?
           Bitcoin Rewards:
            ● All transaction fees in the block that the miner validated
            ● Specific mining block reward of newly minted coins in the process
         Bitcoins are created each time a new block
         is mined. The rate of block creation is
         adjusted every 2016 blocks to aim for a
         constant two week adjustment period.
         The number of bitcoins generated per block
                                                                                          s(150000):strip_icc():format(webp)/BlockReward-5c1bf7cf46e0fb0001dad7cc.png
         is set to decrease geometrically, with a 50%
         reduction every 210,000 blocks, or
         approximately four years. The result is that
         the number of bitcoins in existence will not
         exceed slightly less than 21 million
                                                          17K$     129M$     3B$   26B$
    andrea.vitaletti@uniroma1.it
*[embedded images: img-091-319.png (500x151), img-091-320.png (500x151), img-091-321.png (660x495)]*

## Page 92 — A lot of work by the community, most of
                                   A lot of work by the community, most of
                                   which apparently lost!
                                   Only “one” solves the puzzle!
    andrea.vitaletti@uniroma1.it
*[embedded images: img-092-322.png (500x151), img-092-323.png (500x151), img-092-324.png (797x576), img-092-325.png (797x576), img-092-326.png (307x130)]*

## Page 93 — Sustainability
          Sustainability
              ●    https://www.agendadigitale.eu/smart-city/bitcoin-allarme-inquinamento-un-mito-ecco-perche/
              ●    https://www-agendadigitale-eu.translate.goog/infrastrutture/sostenibilita-ambientale-del-bitcoin-e-un-vero-problema-i-nodi-aperti/
                   ?_x_tr_sl=it&_x_tr_tl=en&_x_tr_hl=en&_x_tr_pto=sc
    andrea.vitaletti@uniroma1.it
*[embedded images: img-093-327.png (500x151), img-093-328.png (500x151), img-093-329.png (796x412), img-093-330.png (800x566)]*

## Page 94 — https://ccaf.io/cbeci/index
                                   https://ccaf.io/cbeci/index
    andrea.vitaletti@uniroma1.it
*[embedded images: img-094-331.png (500x151), img-094-332.png (500x151), img-094-333.png (1600x758)]*

## Page 95 — Concentration of mining pools
                                   Concentration of mining pools
           https://www.statista.com/statistics/1200477/bitcoin-mining-by-country/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-095-334.png (500x151), img-095-335.png (500x151), img-095-336.png (702x420)]*

## Page 96 — https://ccaf.io/cbnsi/cbeci/mining_map
    https://ccaf.io/cbnsi/cbeci/mining_map
    andrea.vitaletti@uniroma1.it
*[embedded images: img-096-337.png (500x151), img-096-338.png (500x151), img-096-339.png (1246x718)]*

## Page 97 — https://mempool.space/graphs/mining/pools#1y
             https://mempool.space/graphs/mining/pools#1y
    andrea.vitaletti@uniroma1.it
*[embedded images: img-097-340.png (500x151), img-097-341.png (500x151), img-097-342.png (703x390)]*

## Page 98 — Decentralization of the
    Decentralization of the
    infrastructure does not
    necessarily imply
    decentralization of
    software development or
    governance
    andrea.vitaletti@uniroma1.it
*[embedded images: img-098-343.png (500x151), img-098-344.png (500x151), img-098-345.png (1080x771), img-098-346.png (1141x1200)]*

## Page 99 — Scalability
                                   Scalability
    andrea.vitaletti@uniroma1.it
*[embedded images: img-099-347.png (500x151), img-099-348.png (500x151), img-099-349.png (1600x1043)]*

## Page 100 — Source: Seibold and Samman 2016, ﬁg. 2
    Source: Seibold and Samman 2016, ﬁg. 2
     andrea.vitaletti@uniroma1.it
*[embedded images: img-100-350.png (500x151), img-100-351.png (500x151), img-100-352.png (1599x974)]*

## Page 101 — What happens if no transactions are proposed for a long time?
                                   What happens if no transactions are proposed for a long time?
                                   … namely, what if no blocks are added to the blockchain?
                                          Safety and
                                          Liveness of
                                            Bitcoin
    andrea.vitaletti@uniroma1.it
*[embedded images: img-101-353.png (500x151), img-101-354.png (500x151)]*

## Page 102 — https://bitcoin.org/bitcoin.pdf
                                   https://bitcoin.org/bitcoin.pdf
    andrea.vitaletti@uniroma1.it
*[embedded images: img-102-355.png (500x151), img-102-356.png (500x151), img-102-357.png (616x783), img-102-358.png (256x256), img-102-359.png (256x256)]*

## Page 103 — Blockchain Trilemma
    Blockchain Trilemma
    andrea.vitaletti@uniroma1.it
*[embedded images: img-103-360.png (500x151), img-103-361.png (500x151), img-103-362.png (1400x866), img-103-363.png (960x686)]*

## Page 104 — Blockchain Trilemma
    Blockchain Trilemma
                                   POW
    andrea.vitaletti@uniroma1.it
*[embedded images: img-104-364.png (500x151), img-104-365.png (500x151), img-104-366.png (1400x866), img-104-367.png (449x445)]*

## Page 105 — A cryptographic proof
                                                         A cryptographic proof
                                                         of the ownership of
                                                         an asset (i.e. token)
    https://www.stakeholdermap.com/what-is-a-stake.jpg
    andrea.vitaletti@uniroma1.it
*[embedded images: img-105-368.png (500x151), img-105-369.png (500x151), img-105-370.png (560x315)]*

## Page 106 — PoS Key concepts
     PoS Key concepts
            ●     Accumulation of stake if difficult (similarly to accumulation of computational
                  power)
            ●     Owning a majority of the stake is very difficult
            ●     If you invest in a system your rationale interest is that the system works
                  properly
    andrea.vitaletti@uniroma1.it
*[embedded images: img-106-371.png (500x151), img-106-372.png (500x151)]*

## Page 107 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-107-373.png (500x151), img-107-374.png (500x151), img-107-375.png (2048x1639)]*

## Page 108 — POW
                                         POW
                                   POS
                                    https://www.slickcharts.com/currency
    andrea.vitaletti@uniroma1.it
*[embedded images: img-108-376.png (500x151), img-108-377.png (500x151), img-108-378.png (634x609)]*

## Page 109 — andrea.vitaletti@uniroma1.it
    andrea.vitaletti@uniroma1.it
*[embedded images: img-109-379.png (500x151), img-109-380.png (500x151), img-109-381.png (2048x1159)]*

## Page 110 — Beacon Chain: Slots and Epochs
    Beacon Chain: Slots and Epochs
                                                     6.4min
                                                                                12sec
         At regime a block every 12s … slots can be empty.
         Why 12s? Enough time to propagate information in each stage of the protocol
    https://medium.a41.io/an-introduction-to-the-pos-ethereum-architecture-3f676cfe69a1
    https://ethos.dev/beacon-chain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-110-382.png (500x151), img-110-383.png (500x151), img-110-384.png (679x190)]*

## Page 111 — Roles: POW Miners → PoS Validators
    Roles: POW Miners → PoS Validators
                                             Each validator has a maximum
                                             balance of 32 ETH, but stakers can
                                             stake all their ETH. For every 32 ETH
                                             staked, one validator is activated.
                                         An attestation is a validator vote, weighted by the
                                                         validator balance.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-111-385.png (500x151), img-111-386.png (500x151), img-111-387.png (680x400)]*

## Page 112 — Committees
    Committees
                                   Pseudo Random process to select the
                                          committee members.
    https://ethos.dev/beacon-chain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-112-388.png (500x151), img-112-389.png (500x151), img-112-390.png (520x479), img-112-391.png (679x190)]*

## Page 113 — FORK
    FORK
                                    Δ > time slot
                          The branch accumulating the most stake-weighted votes wins
    andrea.vitaletti@uniroma1.it
*[embedded images: img-113-392.png (500x151), img-113-393.png (500x151)]*

## Page 114 — Finality
    Finality
      12 seconds are ok for proposing and gossiping individual blocks, but it is far too
      short a window to achieve irreversible cryptographic consensus (finality) across
      nearly a million active validators.
      The transaction can be considered "finalized" if it has become part of a chain with
      a "supermajority link" between two checkpoints.
      Checkpoints occur at the start of each epoch (~6.4 minutes) and they exist to
      account for the fact that only a subset of active validators attest in each slot, but all
      active validators attest across each epoch.
      Therefore, it is only between epochs that a 'supermajority' can be demonstrated:
      66% of the total staked ETH on the network agrees on two checkpoints.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-114-394.png (500x151), img-114-395.png (500x151)]*

## Page 115 — Randomness
     Randomness
          RANDAO is a mechanism for                                                  RND1          RN
                                                                                                        n)
                                                                                                      D
          generating "reasonably random"                                                          ..,
                                                                                                  1,
          numbers in a decentralized way.                                                    ND
                                                                                            x(R
                                                                                            mi
          The core idea behind RANDAO is to
          have a large group of people come                                   RND4                 RND2
          together to generate a random number,
          instead of simply trusting one person to                                   RND3
          do it on everyone's behalf.
    https://eth2.incessant.ink/book/06__building-blocks/02__randomness.html
    A Review Of Random Number Generators (RNG) On Blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-115-396.png (500x151), img-115-397.png (500x151), img-115-398.png (622x742)]*

## Page 116 — DISCUSSION
     DISCUSSION
                                   32 ETH are “a lot”
                                   of money
                                   Limit to participation
    andrea.vitaletti@uniroma1.it
*[embedded images: img-116-399.png (500x151), img-116-400.png (500x151), img-116-401.png (851x620)]*

## Page 117 — Liquid Staking
    Liquid Staking
         RISK of
         ACCUMULATION in
         LIDO
    andrea.vitaletti@uniroma1.it
*[embedded images: img-117-402.png (500x151), img-117-403.png (500x151), img-117-404.png (813x595), img-117-405.png (1170x743)]*

## Page 118 — POS
                                   POS
                                         POW
    andrea.vitaletti@uniroma1.it
*[embedded images: img-118-406.png (500x151), img-118-407.png (500x151), img-118-408.png (1400x866), img-118-409.png (449x445)]*

## Page 119 — From Pow to PoS
     From Pow to PoS
          https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_
          notes12_v3.pdf
            Notes: up to Dynamic Stake Using s-truncation. From there on is bonus material
    andrea.vitaletti@uniroma1.it
*[embedded images: img-119-410.png (500x151), img-119-411.png (500x151), img-119-412.png (256x256), img-119-413.png (256x256), img-119-414.png (554x554)]*

## Page 120 — The “essence” of PoW
     The “essence” of PoW
                                        H(prev hash, merkle root, nonce) < T
    andrea.vitaletti@uniroma1.it   source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-120-415.png (500x151), img-120-416.png (500x151), img-120-417.png (600x400)]*

## Page 121 — From Pow to PoS: eliminate the nonce
     From Pow to PoS: eliminate the nonce
                                      H(prev hash, merkle root, nonce) < T
                     Each node n is initialized with a coin possessing stake stake_n, and a
                     public/secret key pair (pk_n, sk_n) for signatures.
                                   H(prev hash, merkle root, pk_n) < T · stake_n
                grinding attack: insert transactions in different position of the block such that the
                merkle root allow you to win the lottery … a validator tries multiple Merkle roots to
                improve its chance of winning
                who has more computational power wins!
    andrea.vitaletti@uniroma1.it   source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-121-418.png (500x151), img-121-419.png (500x151)]*

## Page 122 — From Pow to PoS: eliminate the merkle root
     From Pow to PoS: eliminate the merkle root
                                            H(prev hash, pk_n) < T · stake_n
                There is always a non-zero probability that no one can satisfy this equation for a given T and the
                protocol simply stalls forever. A way out is to allow everyone a second chance if
                no one wins the first round of the lottery. We can add one more variable in the hash function: the
                timestamp ts. We can discretize the time, for example, each node makes one attempt every
                second
    andrea.vitaletti@uniroma1.it    source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-122-420.png (500x151), img-122-421.png (500x151)]*

## Page 123 — From Pow to PoS: add a timestamp ts to avoid stalls
     From Pow to PoS: add a timestamp ts to avoid stalls
                                          H(prev hash, ts, pk_n) < T · stake_n
                Since time keeps progressing (at least for honest nodes), this attempt prevents the stalling issue
                                                                REMEMBER:
    andrea.vitaletti@uniroma1.it    source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-123-422.png (500x151), img-123-423.png (500x151), img-123-424.png (679x190)]*

## Page 124 — Wait a moment … no Merkle root?
     Wait a moment … no Merkle root?
                                                 What are the implications?
             Since the block header no longer contains the Merkle root of all the transactions,
              the transactions can be added (or altered) into the block content after the node
                                             wins the lottery!
    andrea.vitaletti@uniroma1.it   source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-124-425.png (500x151), img-124-426.png (500x151)]*

## Page 125 — How to ensure that the blockchain is tamper-resistant?
     How to ensure that the blockchain is tamper-resistant?
                                          H(prev hash, ts, pk_n) < T · stake_n
      1.     First, the header wins the lottery. No
             merkle root to prevent grinding attacks
      2.     Only after winning, the validator can add
             transactions to the block content and
             sign them.
               a.    To prevent tampering, the content is linked
                     back to the header and previous block content
                     using hash pointers.
               b.    With this structure, the adversary cannot
                     modify the entire chain as long as some of the
                     blocks are owned by honest nodes
    andrea.vitaletti@uniroma1.it      source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-125-427.png (500x151), img-125-428.png (500x151), img-125-429.png (499x314)]*

## Page 126 — What if the adversary corrupt all honest nodes?
     What if the adversary corrupt all honest nodes?
       A Key-Evolving Signature (KES) scheme is a cryptographic primitive in which private
       keys that are used for signing blocks are rotated in regular intervals. Old keys are
       deleted so they cannot be used for forging blocks produced in the past.
        1.     ✅ A signer has a private key that evolves over time into new versions.
        2.     ✅ Each key version can sign messages for a specific time period (or block
               height).
        3.     ✅ Old keys are deleted/erased after use.
       This makes it cryptographically impossible for even the original validator to modify the
       block content later: they don’t have the key anymore to re-sign a modified block.
    andrea.vitaletti@uniroma1.it    source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-126-430.png (500x151), img-126-431.png (500x151), img-126-432.png (136x128), img-126-433.png (136x128), img-126-434.png (136x128), img-126-435.png (136x128), img-126-436.png (136x128), img-126-437.png (136x128)]*

## Page 127 — Winners are known in advance!
     Winners are known in advance!
                                       H(prev hash, ts, pk_n) < T · stake_n
                                                        All known information
     The winner of a lottery is actually known to the public ahead of time, so an adaptive
     adversary may still corrupt/bribe an honest node who is going to win the lottery at a
     known time in the future.
    andrea.vitaletti@uniroma1.it   source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
*[embedded images: img-127-438.png (500x151), img-127-439.png (500x151)]*

## Page 128 — Verifiable Random Functions (VRFs)
     Verifiable Random Functions (VRFs)
                 A Veriﬁable Random Function (VRF) is a cryptographic function that generates a pseudorandom
                 output along with a proof that can be publicly veriﬁed. This veriﬁcation conﬁrms that the output
                 was generated using the correct secret key
      ●     https://algorand-school.github.io/algorand-school/slides/ViscontiConsensus.pdf
      ●     https://www.youtube.com/watch?v=PJPJsMkTjec&t=17s
      ●     https://livebook.manning.com/book/real-world-cryptography/chapter-8#91
    andrea.vitaletti@uniroma1.it
*[embedded images: img-128-440.png (500x151), img-128-441.png (500x151), img-128-442.png (794x345)]*

## Page 129 — VRF
       VRF
       A Verifiable Random Function (VRF) is a cryptographic primitive which enables the
       nodes to run the lottery with their secret keys as opposed to the public keys; the
       output of the VRF is verified using the corresponding public key
                                               VRF(prev hash, ts, sk_n) < T · stake_n
    source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
     andrea.vitaletti@uniroma1.it
*[embedded images: img-129-443.png (500x151), img-129-444.png (500x151)]*

## Page 130 — Nothing at Stake (NaS)
       Nothing at Stake (NaS)
                                            VRF(prev hash, ts, sk_n) < T · stake_n
      ●     Honest nodes mine on the tip of the longest chain
      ●     Adversary can mine everywhere and tries to
            surpass the longest honest chain. This is possible
            because the adversary can use the same stake to
            mine blocks at many nodes in the blocktree
            without much computational cost (only sign)
      ●     While the number of adversarial blocks grows
            exponentially under the NaS attack, fortunately
            the depth of the adversarial tree grows only
            linearly.
      ●     adversarial mining rate is βλ
          NaS attack succeed if eβλ > (1 − β)λ → β ≥ 1/(1 + e) = 26.89%
    source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
     andrea.vitaletti@uniroma1.it
*[embedded images: img-130-445.png (500x151), img-130-446.png (500x151), img-130-447.png (499x314)]*

## Page 131 — Could a different attack succeed with even smaller
     Could a different attack succeed with even smaller
     adversarial hash power?
          Private attack is the worst case attack even in the PoS setting
          It is possible to prove that the protocol is secure (safe and live) against all attacks as
          long as β < 1/(1 + e).
          Therefore, we conclude that the security threshold for adversarial hash power for this
          protocol is exactly 1/(1 + e). This is roughly half the threshold of 50% of adversarial
          mining power for the security of the corresponding PoW longest chain protocol
    source: https://courses.grainger.illinois.edu/ece598pv/sp2022/lectureslides2021/ECE_598_PV_course_notes12_v3.pdf
    andrea.vitaletti@uniroma1.it
*[embedded images: img-131-448.png (500x151), img-131-449.png (500x151)]*

## Page 132 — Remember
     Remember
              ●     BFT protocol provides deterministic safety guarantees (i.e consensus with finality)
              ●     Fixed number of participants known in advance
                  We can use BFT-like
                  algorithms if we select
                  a fixed “small”
                  committee
    andrea.vitaletti@uniroma1.it
*[embedded images: img-132-450.png (500x151), img-132-451.png (500x151), img-132-452.png (850x511)]*

## Page 133 — Key Idea: convert permissioned BFT
     Key Idea: convert permissioned BFT
     to permissionless
           “A simple way to convert a permissioned BFT protocol to a permissionless one is to simply
           select a committee of fixed size (N) and run a BFT protocol to reach consensus on a new
           block.”
           As long as a supermajority of this random committee is online and honest, the BFT
           protocol is safe and live.
           … “However, it is difficult to elect a fixed committee size in a distributed verifiable manner. ”
                                     https://courses.grainger.illinois.edu/ece598pv/sp2021/lectureslides2021/ECE_598_PV_course_notes15_v2.pdf
    andrea.vitaletti@uniroma1.it
*[embedded images: img-133-453.png (500x151), img-133-454.png (500x151)]*

## Page 134 — Randomly select
     Randomly select
        ●    randomly select a committee of fixed size N ???                                         Prob. of a
        ●    randomness implies, random size!                                                      supermajority
     Assume for a moment a committee of fixed size N, we need a ⅔ supermajority of honest in the
     committee to guarantee he BFT protocol is safe and live
     Under the assumption that the fraction of honest in the whole population is 0.7
     How many of the N nodes in the committee are honest?
     The random variable of honest committee member
     X = Binomial(N,0.7)
                                                                                                             Fixed Size
    andrea.vitaletti@uniroma1.it
*[embedded images: img-134-455.png (500x151), img-134-456.png (500x151), img-134-457.png (480x300), img-134-458.png (267x80)]*

## Page 135 — However, it is difficult to elect a fixed committee size in a distributed verifiable manne
         However, it is difficult to elect a fixed committee size in a distributed verifiable manner.
         But it is easy to do a random committee size → Verifiable Random Function (VRF)
                                                                                   honest in the whole
                                                                                   population is 0.7
                   Security
                                                                                   Total players
                                                                                   n=1000000
                  Liveness
                                                 Expected
                                                Random Size
    andrea.vitaletti@uniroma1.it
*[embedded images: img-135-459.png (500x151), img-135-460.png (500x151), img-135-461.png (480x300)]*

## Page 136 — Simple Committee Selection
     Simple Committee Selection
                                     ●   Each round r begins with the previous block Br-1
                                     ●   You extract randomness from that block.
                                     ●   Use that randomness (e.g., a hash lottery) to elect one committee.
                                     ●   That committee runs a BFT protocol to agree on the next block Br
                                     ●   After consensus, that block is added to the chain.
                                   PROBLEMS: The committee is
                                     ●   Known in advance (because the randomness is public)
                                     ●   Fixed for the entire protocol round (BFT multiple steps)
                                            Corruption (Adaptive Adversary)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-136-462.png (500x151), img-136-463.png (500x151), img-136-464.png (437x286)]*

## Page 137 — Algorand Committee Selection                  A new committee for
     Algorand Committee Selection                  A new committee for
                                                    each phase of BFT
                                  VRF             to avoid the adversary
                          not known in advance,    knows the members
                            due to private Sk
    andrea.vitaletti@uniroma1.it
*[embedded images: img-137-465.png (500x151), img-137-466.png (500x151), img-137-467.png (437x286)]*

## Page 138 — Algorand Protocol: concept
     Algorand Protocol: concept
     For each round round:
     Step 1
        ●    Members of Committee 1 make a proposals for a new block
     Step 2
        ●    Multiple proposals are possible. The proposal of the smallest
             hash of credentials is the leader
        ●    Members of Committee 2 certify block proposed by the                     round
             leader by voting:ok, ¬ok
     Binary Consensus (either 0 or 1) on these votes:
        ●    ok (0) → Bock proposal is finalized
        ●    ¬ok (1) → Empty Block is finalized
                                          https://developer.algorand.org/docs/get-details/algorand_consensus/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-138-468.png (500x151), img-138-469.png (500x151), img-138-470.png (437x286)]*

## Page 139 — Assume a common coin c
     Assume a common coin c
            ●     CONSISTENCY: all honest players
                  compute the same bit c (either 0 or 1)
            ●     UNPREDICTABILITY: c cannot be
                  known before the step begins
            ●     UNBIASEDNESS: Pr[c = 0] ≥ ε and
                  Pr[c = 1] ≥ ε for some constant ε > 0
                    ○     if honest 50/50
                    ○     if byzantine (see later)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-139-471.png (500x151), img-139-472.png (500x151), img-139-473.png (500x500), img-139-474.png (500x500)]*

## Page 140 — Efficient Byzantine agreement on a bit (0,1)
     Efficient Byzantine agreement on a bit (0,1)
     SETUP: n = 3t+1 nodes, t Byzantine. 2t+1 honest nodes = BFT supermajority (> ⅔).
     Core Step (repeat until termination)
     1. Every player i broadcasts bit bᵢ.
     2. Player i updates bᵢ by the first rule that fires:
       ●     STRONG_0: #ᵢ(0) ≥ 2t+1 → set bᵢ = 0       ← supermajority saw 0
       ●     STRONG_1: #ᵢ(1) ≥ 2t+1 → set bᵢ = 1       ← supermajority saw 1
       ●     FALLBACK: otherwise → set bᵢ = c          ← shared random coin
     WHY 2t+1?
     At most t Byzantine votes can be injected, they can vote both 0 and 1. Seeing 2t+1 votes for 0
     guarantees ≥ t+1 honest voters chose 0, they vote only once.
     2t+1 you see - t byzantine -> t+1 of honest, i.e. a real majority signal.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-140-475.png (500x151), img-140-476.png (500x151)]*

## Page 141 — Key Insight
     Key Insight
          STRONG_0 and STRONG_1 are mutually exclusive: a player can never see
          2t+1 zeros AND 2t+1 ones simultaneously.
          The adversary controls t votes and STRONG_0 (i.e. 2t+1 zeros) → 2t+1-t=t+1
          are honest nodes voting 0.
          Honest nodes send only one vote → the nodes that voted 0 cannot vote 1.
          So the honest nodes voting 1 are 2t+1-(t+1) = t. The adversary can add other t
          votes (it can vote twice, it is Byzantine) for a total of 2t < 2t + 1 (so STRONG_1
          does not hold)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-141-477.png (500x151), img-141-478.png (500x151)]*

## Page 142 — Property (A): Agreement is preserved
     Property (A): Agreement is preserved
          If all honest nodes start a step with the same bit b:
            ●     They all broadcast b
            ●     All honest nodes see ≥ 2t+1 copies of b (since there are 2t+1 honest nodes)
            ●     STRONG_1 or STRONG_2 → they all keep b
    andrea.vitaletti@uniroma1.it
*[embedded images: img-142-479.png (500x151), img-142-480.png (500x151)]*

## Page 143 — Property (B):Disagreement resolves with
     Property (B):Disagreement resolves with
     prob. 1/2 per step
          If honest nodes disagree, the only possibilities are:
          Case 1
            ●     Some nodes satisfy STRONG_0 (bᵢ = 0)
            ●     Others fall to FALLBACK (bᵢ = c) → If coin c = 0, everyone agrees on 0
          Case 2
            ●     Some nodes satisfy STRONG_1 (bᵢ = 1)
            ●     Others fall to FALLBACK (bᵢ = c) → If coin c = 1, everyone agrees on1
          Cases 1 and 2 are the ONLY possibilities (STRONG_0 and STRONG_1 are
          mutually exclusive).
          In both cases, the coin matches the "winning" value with probability 1/2.
          After m steps: Pr[still disagreeing] = (1/2)^m
    andrea.vitaletti@uniroma1.it
*[embedded images: img-143-481.png (500x151), img-143-482.png (500x151)]*

## Page 144 — Implementing the common coin c
    Implementing the common coin c
    andrea.vitaletti@uniroma1.it
*[embedded images: img-144-483.png (500x151), img-144-484.png (500x151), img-144-485.png (671x279), img-144-486.png (554x554)]*

## Page 145 — Implementing the common coin c
    Implementing the common coin c
      1.     Player j computes:
             σⱼ = VRF_sign(skⱼ, round ∥ step)
             This is j's credential: a pseudorandom value unique to j, this round, and this step.
      2.     Player j broadcasts σⱼ (with a proof of validity).
      3.     Each player i collects credentials from a set SV (all players from whom it received
             a valid message).
      4.     Player i finds the minimum-hash credential:
             ℒ = argmin_{j ∈ SV} H(σⱼ)
      5.     Player i computes the coin:
             c = lsb( H(σℒ, s) ) ← least significant bit
    andrea.vitaletti@uniroma1.it
*[embedded images: img-145-487.png (500x151), img-145-488.png (500x151), img-145-489.png (554x554)]*

## Page 146 — Why it works?
    Why it works?
      ℒ is HONEST (prob. 2/3, since 2t+1 of 3t+1 players are honest)
       ●      σℒ was committed via VRF before the step
       ●      the adversary cannot see it before broadcasting.
       ●      lsb( H(σℒ, s) ) is uniformly random.
       ●      c is a fair unbiased coin
      ℒ is BYZANTINE (prob. 1/3)
       ●      Adversary controls σℒ and can choose c freely.
       ●      Property B still holds but with prob. 1/3 instead of 1/2
    andrea.vitaletti@uniroma1.it
*[embedded images: img-146-490.png (500x151), img-146-491.png (500x151), img-146-492.png (554x554)]*

## Page 147 — DISCUSSION
    DISCUSSION
         All honest players receive overlapping sets SV.      The player ℒ with the globally smallest H(σℒ)
                                                              will appear in EVERY honest player's SV,
         The minimum-hash player ℒ is honest with
                                                              because ℒ is honest and sends to everyone.
         probability proportional to the fraction of honest
         nodes = (2t+1)/(3t+1) > 2/3.                         Any Byzantine player with a smaller hash would
                                                              have had to commit σⱼ before knowing whose
         No one knows who ℒ is until they broadcast σℒ
                                                              hash would be smallest → impossible.
         and by then it is too late for the adversary to
         corrupt them and change σℒ retroactively.            All honest players compute the same ℒ and the
                                                              same c
    andrea.vitaletti@uniroma1.it
*[embedded images: img-147-493.png (500x151), img-147-494.png (500x151), img-147-495.png (554x554)]*

## Page 148 — Looks beautiful, but…
    Looks beautiful, but…
      Requires minimal delay to guarantee instant finality and no forks
      Solution by Algorand: a 2-layer architecture
       ●      Relay nodes to guarantee fast connectivity: high performance and assigned
              by a foundation
       ●      Participation nodes: the stakeholders running relatively cheap nodes
       ●      DNS ran by the foundation
      Voting power tied to $ALGO holdings. Early token allocation (founders, VCs and
      relays) led to concentration
    andrea.vitaletti@uniroma1.it
*[embedded images: img-148-496.png (500x151), img-148-497.png (500x151)]*

## Page 149 — https://algorand.foundation/faq
    https://algorand.foundation/faq
    andrea.vitaletti@uniroma1.it
*[embedded images: img-149-498.png (500x151), img-149-499.png (500x151), img-149-500.png (834x646)]*

## Page 150 — Algorand Specifications
     Algorand Specifications
    https://specs.algorand.co/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-150-501.png (500x151), img-150-502.png (500x151), img-150-503.png (753x211)]*

## Page 151 — https://people.csail.mit.edu/nickolai/papers/gilad-algorand-eprint.pdf
    https://people.csail.mit.edu/nickolai/papers/gilad-algorand-eprint.pdf
                                                                             andrea.vitaletti@uniroma1.it
*[embedded images: img-151-504.png (500x151), img-151-505.png (500x151), img-151-506.png (751x720)]*

## Page 152 — Algorand vs BITCOIN
     Algorand vs BITCOIN
          Algorand chose speed and scalability at the cost of requiring “specialized” routing
          infrastructure and “questionable” decentralization at least in the early stages
          Bitcoin chose extreme simplicity and decentralization (validators are cheap) at
          the cost of transaction throughout
    andrea.vitaletti@uniroma1.it
*[embedded images: img-152-507.png (500x151), img-152-508.png (500x151)]*

## Page 153 — Algorand
                                   Algorand
                                        POS
                                              POW
    andrea.vitaletti@uniroma1.it
*[embedded images: img-153-509.png (500x151), img-153-510.png (500x151), img-153-511.png (1400x866), img-153-512.png (449x445)]*

## Page 154 — DISTRIBUTED
                                           DISTRIBUTED
                                           LEDGER
                                           TECHNOLOGIES
                                   Blockchain
    andrea.vitaletti@uniroma1.it
*[embedded images: img-154-513.png (500x151), img-154-514.png (500x151)]*

## Page 155 — Project          DAG Architecture       Consensus               Primary Strength
                    Project          DAG Architecture       Consensus               Primary Strength
                                                            Mechanism
                    Hedera           Event DAG              Virtual Voting (aBFT)   Enterprise
                                     (Hashgraph)                                    governance,
                                                                                    deterministic finality
                    Sui              Mempool/Consensus      Delegated               Parallel execution,
                                     DAG (Mysticeti)        Proof-of-Stake          sub-second DeFi &
                                                                                    gaming
                    Kaspa            BlockDAG               Proof-of-Work           High-speed PoW
                                     (GHOSTDAG)                                     without orphan block
                                                                                    waste
                    IOTA             Transaction DAG (The   Delegated PoS / DAG     Feeless
                                     Tangle)                validation              microtransactions, IoT
                                                                                    & trade logistics
                    Sonic (Fantom)   Event DAG (Lachesis)   aBFT Proof-of-Stake     High-speed EVM
                                                                                    smart contract
                                                                                    execution
    andrea.vitaletti@uniroma1.it
*[embedded images: img-155-515.png (500x151), img-155-516.png (500x151)]*

## Page 156 — https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=9907014
                                   https://ieeexplore.ieee.org/stamp/stamp.jsp?arnumber=9907014
                                               https://dl.acm.org/doi/10.1145/3485188
                  MAIN GOAL: use IOTA to illustrate the use od DAG instead of Blockchain as the data structure
                                                         beyond a DLT
                                   IOTA evolved from the concepts illustrated in the following slides
    andrea.vitaletti@uniroma1.it
*[embedded images: img-156-517.png (500x151), img-156-518.png (500x151)]*

## Page 157 — IOTA
                                          IOTA
           ■     The tangle a DAG
           ■     The beneﬁt is twofold: It allows for greater scalability and
                 it eliminates the need to pay transaction fees to miners.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-157-519.png (500x151), img-157-520.png (500x151), img-157-521.png (867x500), img-157-522.png (867x500)]*

## Page 158 — https://blog.iota.org/the-tangle-an-illustrated-introduction-4d5eae6fe8d4/
                              https://blog.iota.org/the-tangle-an-illustrated-introduction-4d5eae6fe8d4/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-158-523.png (500x151), img-158-524.png (500x151), img-158-525.png (512x318)]*

## Page 159 — TANGLE: a DAG    transaction
                          TANGLE: a DAG    transaction
                                          Key Rule: A newly issued
                                          transaction (6) is obligated
                                          to approve TWO old
                                          unapproved transactions
                                          (tips 4 and 5).
    andrea.vitaletti@uniroma1.it
*[embedded images: img-159-526.png (500x151), img-159-527.png (500x151), img-159-528.png (1139x352)]*

## Page 160 — 2 WAYS of APPROVAL
     2 WAYS of APPROVAL
      DIRECT APPROVAL
       INDIRECT APPROVAL
    andrea.vitaletti@uniroma1.it
*[embedded images: img-160-529.png (500x151), img-160-530.png (500x151), img-160-531.png (720x79), img-160-532.png (720x78)]*

## Page 161 — Tip Selection
          Tip Selection
                                   Tips : unapproved transactions
                                   The strategy for selecting
                                   which two tips to approve is
                                   very important
                                   e.g random selection: choose 2
                                   random tips
    andrea.vitaletti@uniroma1.it
*[embedded images: img-161-533.png (500x151), img-161-534.png (500x151), img-161-535.png (1139x352)]*

## Page 162 — Avoid lazy tips
     Avoid lazy tips
          A lazy tip is one that approves old transactions rather than recent ones → This does not help the
          network, since no new transactions are confirmed.
            ●    Random selection does not help
            ●    Force participants to only approve recent transactions → clash with the idea of
                 decentralization.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-162-536.png (500x151), img-162-537.png (500x151), img-162-538.png (1190x539)]*

## Page 163 — Selection Algorithm
     Selection Algorithm
          GOAL: Allowing a newly issued transaction to select which two tips to approve
            1.    Start at the Genesis.
            2.    Select a Children.
            3.    Reach a Tip: The walk continues stepping forward until it reaches a node with no children, namely
                  a tip.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-163-539.png (500x151), img-163-540.png (500x151)]*

## Page 164 — Unweighted Random Walk
     Unweighted Random Walk
         Note . number of
         transaction = 100, λ=2 →
         time about 50
         Note. λ very small →
         chain
         Note. λ very big → tree
         depth 1                    Random walk. A walker on the genesis walks towards the tips to select them.
                                    Very recent transactions, which are “invisible” to the current random walk, are shown as transparent.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-164-541.png (500x151), img-164-542.png (500x151), img-164-543.png (1162x597), img-164-544.png (161x40), img-164-545.png (161x40), img-164-546.png (256x197)]*

## Page 165 — Bias our random walk, so we are less
     Bias our random walk, so we are less
     likely to choose lazy tips
                 We will use the term cumulative weight to denote how important a transaction is.
                 We are more likely to walk towards a heavy transaction than a light one.
                 Definition cumulative weight: we count how many approvers a transaction has, and add one. We count
                 both direct and indirect approvers. In the example below, transaction 3 has a cumulative weight of five,
                 because it has four transactions which approve it (5 directly; 7, 8, and 10 indirectly).
    andrea.vitaletti@uniroma1.it
*[embedded images: img-165-547.png (500x151), img-165-548.png (500x151), img-165-549.png (1115x446)]*

## Page 166 — Discouraging lazy behaviors?
     Discouraging lazy behaviors?
                                                             selects 16 or 9?
                                                                                                                                   cumulative
                                                                                                                                   weight 1
                                                                cumulative
                                                                weight 7
            ●     16 is a lazy tip (it approve old transaction 7)
            ●     In order for 16 to get selected by someone and thus approved, the random walker must reach transaction 7, and then choose
                  transaction 16 over transaction 9.
            ●     But this is unlikely to happen, because transaction 16 has a cumulative weight of 1, and transaction 9 has a cumulative weight
                  of 7.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-166-550.png (500x151), img-166-551.png (500x151), img-166-552.png (1157x514)]*

## Page 167 — Why it works?
     Why it works?
                                   Unlikely
                                   option
                                              Only
                                              option
    andrea.vitaletti@uniroma1.it
*[embedded images: img-167-553.png (500x151), img-167-554.png (500x151), img-167-555.png (1157x514)]*

## Page 168 — Do we need randomness?
     Do we need randomness?
          Super-weighted random walk: we choose the heaviest transaction,
          with no probabilities involved.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-168-556.png (500x151), img-168-557.png (500x151), img-168-558.png (1174x455)]*

## Page 169 — Risk
     Risk
                 The gray squares are tips, with zero approvers. While it is normal to have some tips on the right end of the diagram, it is a
                 problem to see so many of them spread out across the timeline. These tips are transactions that are left behind, and will
                 never be approved. This is the down-side to biasing our walk too much: if we insist on choosing only the heaviest transaction at
                 any given point, a large percentage of the tips will never get approved. We are left with only a central corridor of approved
                 transactions, and forgotten tips on the sidelines.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-169-559.png (500x151), img-169-560.png (500x151), img-169-561.png (1174x455)]*

## Page 170 — A bias α
     A bias α
             We need a method to define how likely we are to walk towards any particular approver at a given junction.
             The exact formula we choose is not important, as long as we give some bias to heavier transactions, and
             have a parameter to control how strong this bias is. This introduces our new parameter α, which sets how
             important a transaction’s cumulative weight is.
         ●     α=0 → unweighted walk.
         ●     α very high →
               super-weighted walk.
         ●     In between, we can find a
               good balance between
               punishing lazy behavior and
               not leaving too many tips
               behind.
               Determining an ideal value
               for α is an important
               research topic in IOTA.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-170-562.png (500x151), img-170-563.png (500x151), img-170-564.png (1162x594)]*

## Page 171 — Confirmation confidence
     Confirmation confidence
            1.    Run the tip selection algorithm 100 times.
            2.    Count how many of those 100 tips approve (directly or indirectly) transaction T, and call it A.
            3.    The confirmation confidence of transaction T is “A percent”.
                                                                                                    Transaction 9 is approved by
                                                                                                    two out of the four tips.
                                                                                                    If we were using uniform
                                                                                                    random tip selection, it would
                                                                                                    have a confidence of exactly
                                                                                                    50%.
                                                                                                    However, the tips that
                                                                                                    approve it are apparently
                                                                                                    more likely than the tips that
                                                                                                    do not, which raises the
                                                                                                    confidence a bit.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-171-565.png (500x151), img-171-566.png (500x151), img-171-567.png (1283x625)]*

## Page 172 — Double spending
     Double spending
                                   Alice creates two branches in the tangle that cannot be reconciled.
                                   This creates a problem for honest users of IOTA: which branch should they
                                   approve?
                                   The solution to this problem is once again the weighted walk
                                   Eventually one of the branches will grow heavier than the other, and
                                   the lighter one will be abandoned. This also implies that a transaction
                                   cannot be considered to be confirmed immediately after it is issued, even if it
                                   has some approvers, since it might be part of a branch that will be
                                   abandoned eventually.
                  Remember the     In order to be sure your transaction is confirmed, you have to wait for its
                                   confirmation confidence to be high enough.
                  longest chain?
    andrea.vitaletti@uniroma1.it
*[embedded images: img-172-568.png (500x151), img-172-569.png (500x151), img-172-570.png (739x391)]*

## Page 173 — Transaction Approval
     Transaction Approval
    andrea.vitaletti@uniroma1.it
*[embedded images: img-173-571.png (500x151), img-173-572.png (500x151), img-173-573.png (1024x572)]*

## Page 174 — Once Alice’s transaction reaches some very
                                   Once Alice’s transaction reaches some very
                                   high confidence threshold, say 95%, it is very
                                   unlikely that it will be pushed out of the
                                   consensus.
                                   We should be careful and say very unlikely,
                                   rather than impossible; if Alice wants to cheat,
                                   and has enough computational power, she
                                   can try to double-spend.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-174-574.png (500x151), img-174-575.png (500x151), img-174-576.png (739x391)]*

## Page 175 — Attack
    Attack
     1.     Alice will issue a transaction paying Charlie,
            instead of Bob.
     2.     She will have to approve two old transactions
            with it, which do not reference her payment to
            Charlie.
     3.     She will then start issuing as many transactions
            as she can, trying to raise the cumulative weight
            of her new branch.
     4.     If she has enough computational power, she
            can cause the entire IOTA network to believe her
            and follow her new branch, thus re-writing history
            and successfully double-spending.
     5.     If we look at the confidence level of her
            transaction with Bob, we will see it declining from
            95% to eventually zero.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-175-577.png (500x151), img-175-578.png (500x151), img-175-579.png (739x391), img-175-580.png (819x1024)]*

## Page 176 — PoW as Antispam
      PoW as Antispam
                  The minWeightMagnitude (MWM) is the
                  minimum number of zeroes that a
                  proof-of-work output/transaction hash
                  must end with to be considered valid by
                  full nodes.
    https://iota.stackexchange.com/questions/1705/how-is-the-pow-in-iota-better-than-in-
    bitcoin#:~:text=In%20IOTA%2C%20the%20POW%20is,decide%20what%20the%20t
    ruth%20is.
    andrea.vitaletti@uniroma1.it
*[embedded images: img-176-581.png (500x151), img-176-582.png (500x151), img-176-583.png (680x767)]*

## Page 177 — The Coordinator
    The Coordinator
                                                                                                                        https://www.reddit.com/r/Iota/comments/8iz7ts/iota_and_when_to_expect_the_coo_to_be_removed/
        This attack is a risk if Alice can send more transactions than
        everyone else combined, or close to it.
        While not a major risk in a mature and active network, it is a real
        problem in the meanwhile. There are not enough transactions going
        through the system for it to be safe from a concentrated
        double-spend attack.
        Every two minutes, a milestone transaction is issued by the IOTA
        Foundation, and all transactions approved by it are considered to
        have a confirmation confidence of 100%, immediately.
        This acts as a protective mechanism while the IOTA network keeps
        growing toward the necessary activity from adoption needed to keep
        the network secure in a 100% decentralized manner, where the full
        Tangle distributed consensus algorithm kicks in. At that point, the
        IOTA Foundation will shut down the Coordinator and let the Tangle
        evolve entirely on its own.
                                                                              https://wiki.iota.org/learn/about-iota/
         https://en.wikipedia.org/wiki/IOTA_(technology)
    andrea.vitaletti@uniroma1.it
*[embedded images: img-177-584.png (500x151), img-177-585.png (500x151), img-177-586.png (743x500), img-177-587.png (902x478)]*

## Page 178 — Replacing the Coordinator with a Validator Committee
    Replacing the Coordinator with a Validator Committee
                 We are not currently planning to expand the committee through additional members, as the
                 Validator Committee is only a temporary measure. It will be replaced by IOTA 2.0, where
                 committee formation will be permissionless and based on token stake. Additionally, the BFT
                 consensus algorithm in the Validator Committee will be replaced by IOTA 2.0's unique On-Tangle
                 voting mechanism, which also eliminates the need for milestones
    https://blog.iota.org/replacing-coordinator-with-validator-committee/
    andrea.vitaletti@uniroma1.it
*[embedded images: img-178-588.png (500x151), img-178-589.png (500x151), img-178-590.png (698x278)]*

## Page 179 — Blockchain technologies
    Blockchain technologies
                                            Transactability / visibility
                                          Private                 Public
                                    Selected nodes can
                                                             Every node can
                                     transact and view,
                                                            transact and view,
                   Permissionless       all nodes can
                                                               participate in
                                        participate in
       Consensus
                                                                consensus
                                         consensus
                                                             Every node can
                                    Selected nodes can
                                                            transact and view,
                                    transact and view, or
                   Permissioned                               selected nodes
                                        participate in
                                                               participate in
                                         consensus
                                                                consensus
                                                                                 179
    andrea.vitaletti@uniroma1.it
*[embedded images: img-179-591.png (500x151), img-179-592.png (500x151), img-179-593.png (583x378)]*

## Page 180 — To what extent permissioned/private blockchain are
     To what extent permissioned/private blockchain are
     different from distributed databases
          Permissioned blockchains and distributed databases are essentially two different
          ways of storing and managing data in a distributed system
            ●     Model of Trust
                    ○     Distributed databases can entail a C/S architecture
                    ○     Level of decentralization → a single organization no conflict of interest (see privacy)
                    ○     Do you need consensus ?
                    ○     Under what assumptions ?
            ●     Properties
                    ○     Immutability → CRUD vs CRAB
                    ○     Permissioned Solutions can relay on Distributed Ledger Technologies, not necessarily a
                          Blockchain
                    ○     Privacy and Data Utility
                    ○     Programming in an adversarial setting
    andrea.vitaletti@uniroma1.it
*[embedded images: img-180-594.png (500x151), img-180-595.png (500x151)]*

## Page 181 — Do you need consensus
     Do you need consensus
          Only selected and well known nodes participate to consensus
          Consensus:
            ●     in a “protected” environment → crash failures might be sufficient → raft,
                  paxos
            ●     in a “public” environment → byzantine failure required → attacker might
                  impersonate or corrupt a legitimate node → PBFT, Hyperledger Fabric
       Source: https://www.weetech.de/en/news-info/tester-abc/distributed-system-1/      inspired by [1]
    andrea.vitaletti@uniroma1.it
*[embedded images: img-181-596.png (500x151), img-181-597.png (500x151)]*

## Page 182 — Blockchain Trilemma
    Blockchain Trilemma
    andrea.vitaletti@uniroma1.it
*[embedded images: img-182-598.png (500x151), img-182-599.png (500x151), img-182-600.png (583x378)]*

## Page 183 — The need of a strategic plan
                                   The need of a strategic plan
           Why blockchain: Provide highest security guarantees to end-users
            ● What guarantees: integrity, immutability, confidentiality, non-repudiation, authentication, authorization,
               availability
            ● All of them are already guaranteed more effectively and efficiently in centralised architectures
              Key elements of a Blockchain                          Strategic Challenges
              Decentralized governance                              Among which autonomous entities? What governance?
                                                                    Accountability?
              Shift from privacy to transparency                    Law and regulations (GDPR), protection of assets, ZK
              From trust (to individuals) to consensus (from the    Identity and pseudonymity, Self-Sovereign-Identity
              society)
              Algorithmic governance                                Accountability, Smart Contracts, Tokenization of Physical
                                                                    assets
              Trilemma                                              Security vs Decentralization vs Scalability
    andrea.vitaletti@uniroma1.it                                                                                                – 183 –
*[embedded images: img-183-601.png (500x151), img-183-602.png (500x151)]*
