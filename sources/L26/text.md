## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2026/2027
    LECTURE 27: RELIABLE COMMUNICATION IN PRESENCE
    OF BYZANTINE PROCESSES

## Page 2 — Byzantine Reliable Communication
    Byzantine Reliable Communication
    on Graph Networks
        Third-year PhD student
        Research Field: Byzantine Reliable Broadcast and
        Reliable Communication
        - Byzantine Reliable Broadcast on Partially Connected Networks Under Message
        Adversaries
        Silvia Bonomi, Lorenzo Di Filippo, Sebastien Tixeuil
        - Beyond Single-Threshold Security: A Multi-Threshold Characterization of Byzantine
        Reliable Broadcast Protocols
        Silvia Bonomi, Lorenzo Di Filippo, Yasmine Lezoul, Sebastien Tixeuil
        - Beyond the Syntax: Do Security Experts Trust LLMs for NIDS Rule Engineering?
        Lorenzo Di Filippo, Enkeleda Bardhi, Andrea Agiollo, Alessandro Palma, Silvia Bonomi, Fernando Kuipers
       difilippo@diag.uniroma1.it
*[embedded images: img-002-000.png (1638x1386), img-002-001.png (512x512), img-002-002.png (512x512)]*

## Page 3 — Byzantine Reliable Communication
    Byzantine Reliable Communication
    on Graph Networks
    • Recap on Byzantine Nodes and Graph Networks
    • Reliable Communication definition
    • Dolev Algorithm
    • CPA Algorithm

## Page 4 — Byzantine Node
    Byzantine Node
    “A Byzantine node is a malicious entity that has full control over its host and can
    behave arbitrarily.”
    Block Messages             Fake Messages                  Break Algorithms
*[embedded images: img-004-003.png (512x512), img-004-004.png (512x512), img-004-005.png (512x512), img-004-006.png (512x512), img-004-007.png (512x512), img-004-008.png (512x512), img-004-009.png (512x512), img-004-010.png (512x512), img-004-011.png (512x512), img-004-012.png (512x512)]*

## Page 5 — Byzantine Node
    Byzantine Node
    Globally bounded vs Locally bounded
    Globally Bounded: There can be at most f Byzantine nodes in the entire
    network.
    Locally Bounded: There can be at most f Byzantine nodes in the
    neighborhood of each correct node.

## Page 6 — Byzantine Node
    Byzantine Node
    Globally bounded vs Locally bounded
                          3-globally bounded network
                          1-locally bounded network
*[embedded images: img-006-013.png (512x512), img-006-014.png (512x512), img-006-015.png (512x512), img-006-016.png (512x512), img-006-017.png (512x512), img-006-018.png (512x512)]*

## Page 7 — Graph Network
    Graph Network
     Fully Connected   Ring

## Page 8 — Graph Network
    Graph Network
    We make no assumptions about the network structure.

## Page 9 — Conventions
    Conventions
       Correct Nodes   Byzantine Nodes
*[embedded images: img-009-019.png (512x512), img-009-020.png (512x512), img-009-021.png (512x512), img-009-022.png (512x512), img-009-023.png (512x512), img-009-024.png (512x512)]*

## Page 10 — Reliable Communication
    Reliable Communication
*[embedded images: img-010-025.png (1406x372), img-010-026.png (1406x372)]*

## Page 11 — Reliable Communication
    Reliable Communication
*[embedded images: img-011-027.png (1406x372), img-011-028.png (1406x372)]*

## Page 12 — Example 1
    Example 1
*[embedded images: img-012-029.png (72x77), img-012-030.png (72x77), img-012-031.png (512x512), img-012-032.png (512x512), img-012-033.png (1000x214), img-012-034.png (1000x214), img-012-035.png (1293x251), img-012-036.png (512x512), img-012-037.png (512x512), img-012-038.png (512x512), img-012-039.png (512x512)]*

## Page 13 — Example 1
    Example 1
                after some time
*[embedded images: img-013-040.png (72x77), img-013-041.png (72x77), img-013-042.png (512x512), img-013-043.png (512x512), img-013-044.png (512x512), img-013-045.png (512x512), img-013-046.png (512x512), img-013-047.png (512x512), img-013-048.png (512x512), img-013-049.png (512x512), img-013-050.png (512x512), img-013-051.png (512x512), img-013-052.png (512x512), img-013-053.png (512x512), img-013-054.png (512x512), img-013-055.png (512x512), img-013-056.png (1000x214), img-013-057.png (1000x214), img-013-058.png (1293x251), img-013-059.png (512x512), img-013-060.png (512x512), img-013-061.png (512x512), img-013-062.png (512x512), img-013-063.png (512x512), img-013-064.png (512x512)]*

## Page 14 — Example 1
    Example 1
                after some time
                                  Safety
*[embedded images: img-014-065.png (72x77), img-014-066.png (72x77), img-014-067.png (512x512), img-014-068.png (512x512), img-014-069.png (512x512), img-014-070.png (512x512), img-014-071.png (512x512), img-014-072.png (512x512), img-014-073.png (512x512), img-014-074.png (512x512), img-014-075.png (512x512), img-014-076.png (512x512), img-014-077.png (512x512), img-014-078.png (512x512), img-014-079.png (512x512), img-014-080.png (512x512), img-014-081.png (512x512), img-014-082.png (512x512), img-014-083.png (512x512), img-014-084.png (512x512), img-014-085.png (512x512), img-014-086.png (512x512), img-014-087.png (332x100), img-014-088.png (332x100), img-014-089.png (512x512), img-014-090.png (512x512), img-014-091.png (512x512), img-014-092.png (512x512), img-014-093.png (512x512), img-014-094.png (512x512), img-014-095.png (1000x214), img-014-096.png (1000x214), img-014-097.png (1293x251), img-014-098.png (512x512), img-014-099.png (512x512)]*

## Page 15 — Example 2
    Example 2
*[embedded images: img-015-100.png (72x77), img-015-101.png (72x77), img-015-102.png (512x512), img-015-103.png (512x512), img-015-104.png (1000x214), img-015-105.png (1000x214), img-015-106.png (1293x251), img-015-107.png (512x512), img-015-108.png (512x512), img-015-109.png (512x512), img-015-110.png (512x512)]*

## Page 16 — Example 2
    Example 2
                after some time
*[embedded images: img-016-111.png (72x77), img-016-112.png (72x77), img-016-113.png (512x512), img-016-114.png (512x512), img-016-115.png (512x512), img-016-116.png (512x512), img-016-117.png (512x512), img-016-118.png (512x512), img-016-119.png (512x512), img-016-120.png (512x512), img-016-121.png (512x512), img-016-122.png (512x512), img-016-123.png (1000x214), img-016-124.png (1000x214), img-016-125.png (1293x251), img-016-126.png (512x512), img-016-127.png (512x512), img-016-128.png (512x512), img-016-129.png (512x512), img-016-130.png (512x512), img-016-131.png (512x512), img-016-132.png (512x512), img-016-133.png (512x512)]*

## Page 17 — Example 2
    Example 2
                after some time
                                  Liveness
*[embedded images: img-017-134.png (72x77), img-017-135.png (72x77), img-017-136.png (512x512), img-017-137.png (512x512), img-017-138.png (512x512), img-017-139.png (512x512), img-017-140.png (512x512), img-017-141.png (512x512), img-017-142.png (512x512), img-017-143.png (512x512), img-017-144.png (512x512), img-017-145.png (512x512), img-017-146.png (512x512), img-017-147.png (512x512), img-017-148.png (512x512), img-017-149.png (512x512), img-017-150.png (512x512), img-017-151.png (512x512), img-017-152.png (512x512), img-017-153.png (512x512), img-017-154.png (512x512), img-017-155.png (512x512), img-017-156.png (332x100), img-017-157.png (332x100), img-017-158.png (1000x214), img-017-159.png (1000x214), img-017-160.png (1293x251)]*

## Page 18 — Example 3
    Example 3
*[embedded images: img-018-161.png (72x77), img-018-162.png (72x77), img-018-163.png (512x512), img-018-164.png (512x512), img-018-165.png (1000x214), img-018-166.png (1000x214), img-018-167.png (1293x251), img-018-168.png (512x512), img-018-169.png (512x512), img-018-170.png (512x512), img-018-171.png (512x512)]*

## Page 19 — Example 3
    Example 3
                after some time
*[embedded images: img-019-172.png (72x77), img-019-173.png (72x77), img-019-174.png (512x512), img-019-175.png (512x512), img-019-176.png (512x512), img-019-177.png (512x512), img-019-178.png (512x512), img-019-179.png (512x512), img-019-180.png (512x512), img-019-181.png (512x512), img-019-182.png (512x512), img-019-183.png (512x512), img-019-184.png (512x512), img-019-185.png (512x512), img-019-186.png (512x512), img-019-187.png (512x512), img-019-188.png (1000x214), img-019-189.png (1000x214), img-019-190.png (1293x251), img-019-191.png (512x512), img-019-192.png (512x512), img-019-193.png (512x512), img-019-194.png (512x512), img-019-195.png (512x512), img-019-196.png (512x512), img-019-197.png (512x512), img-019-198.png (512x512)]*

## Page 20 — Example 3
    Example 3
                after some time
                                  Safety
                                  Liveness
*[embedded images: img-020-199.png (72x77), img-020-200.png (72x77), img-020-201.png (512x512), img-020-202.png (512x512), img-020-203.png (512x512), img-020-204.png (512x512), img-020-205.png (512x512), img-020-206.png (512x512), img-020-207.png (512x512), img-020-208.png (512x512), img-020-209.png (512x512), img-020-210.png (512x512), img-020-211.png (512x512), img-020-212.png (512x512), img-020-213.png (512x512), img-020-214.png (512x512), img-020-215.png (512x512), img-020-216.png (512x512), img-020-217.png (512x512), img-020-218.png (512x512), img-020-219.png (1000x214), img-020-220.png (1000x214), img-020-221.png (1293x251), img-020-222.png (512x512), img-020-223.png (512x512), img-020-224.png (512x512), img-020-225.png (512x512), img-020-226.png (512x512), img-020-227.png (512x512), img-020-228.png (512x512), img-020-229.png (512x512)]*

## Page 21 — Example 4
         Example 4
    ps
*[embedded images: img-021-230.png (512x512), img-021-231.png (512x512), img-021-232.png (1000x214), img-021-233.png (1000x214), img-021-234.png (1293x251), img-021-235.png (512x512), img-021-236.png (512x512)]*

## Page 22 — Example 4
         Example 4
    ps               We don’t care, the sender
                     is not a correct node but is
                     a Byzantine node
*[embedded images: img-022-237.png (512x512), img-022-238.png (512x512), img-022-239.png (1000x214), img-022-240.png (1000x214), img-022-241.png (1293x251), img-022-242.png (512x512), img-022-243.png (512x512)]*

## Page 23 — Reliable Communication
    Reliable Communication
*[embedded images: img-023-244.png (1406x372), img-023-245.png (1406x372)]*

## Page 24 — Dolev Algorithm
     Dolev Algorithm
    System Model:
     - Asynchronous model (no assumptions about message delays)
     - n nodes in the network
     - At most f byzantine nodes in the network (global bound)
     - Authenticated perfect point-to-point links (pl)
     - No prior knowledge of the network topology

## Page 25 — Flooding mechanism to propagate
    Flooding mechanism to propagate
    messages

## Page 26 — Flooding mechanism to propagate
    Flooding mechanism to propagate
    messages
*[embedded images: img-026-246.png (480x480)]*

## Page 27 — Flooding mechanism to propagate
    Flooding mechanism to propagate
    messages
*[embedded images: img-027-247.png (512x512), img-027-248.png (512x512), img-027-249.png (512x512), img-027-250.png (512x512), img-027-251.png (512x512), img-027-252.png (512x512)]*

## Page 28 — Flooding mechanism to propagate
    Flooding mechanism to propagate
    messages
*[embedded images: img-028-253.png (532x145), img-028-254.png (822x830)]*

## Page 29 — How do I decide which message is
    How do I decide which message is
    the correct one?

## Page 30 — How do I decide which message is
    How do I decide which message is
    the correct one?
               Msg Received:
           (                   )
*[embedded images: img-030-255.png (512x512), img-030-256.png (512x512), img-030-257.png (512x512), img-030-258.png (512x512), img-030-259.png (512x512), img-030-260.png (512x512), img-030-261.png (512x512), img-030-262.png (512x512), img-030-263.png (512x512), img-030-264.png (512x512), img-030-265.png (512x512), img-030-266.png (512x512), img-030-267.png (512x512), img-030-268.png (512x512)]*

## Page 31 — Approach 1. Deliver the first message that we receive.
    Approach 1. Deliver the first message that we receive.

## Page 32 — Approach 1. Deliver the first message that we receive.
    Approach 1. Deliver the first message that we receive.
                                    Violating Safety !!!!
*[embedded images: img-032-269.png (1235x610)]*

## Page 33 — Approach 1. Deliver the first message that we receive.
    Approach 1. Deliver the first message that we receive.
                                    Violating Safety !!!!
*[embedded images: img-033-270.png (1235x610), img-033-271.png (512x512), img-033-272.png (512x512)]*

## Page 34 — Approach 1. Deliver the first message that we receive.
    Approach 1. Deliver the first message that we receive.
    Approach 2. Deliver the message we received the most
                         Msg Received:
                     (                             )
*[embedded images: img-034-273.png (512x512), img-034-274.png (512x512), img-034-275.png (512x512), img-034-276.png (512x512), img-034-277.png (512x512), img-034-278.png (512x512), img-034-279.png (512x512), img-034-280.png (512x512)]*

## Page 35 — Approach 1. Deliver the first message that we receive.
    Approach 1. Deliver the first message that we receive.
    Approach 2. Deliver the message we received the most
                         Msg Received:
                     (                             )
       How do I know when I can stop waiting for new messages?
       Who can guarantee that I have received every possible
       message?
                                         Violating Safety !!!!
*[embedded images: img-035-281.png (512x512), img-035-282.png (512x512), img-035-283.png (512x512), img-035-284.png (512x512), img-035-285.png (512x512), img-035-286.png (512x512), img-035-287.png (512x512), img-035-288.png (512x512)]*

## Page 36 — Approach 1. Deliver the first message that we receive.
    Approach 1. Deliver the first message that we receive.
    Approach 2. Deliver the message we received the most
                         Msg Received:
                     (                             )
       How do I know when I can stop waiting for new messages?
       Who can guarantee that I have received every possible
       message?
                                         Violating Safety !!!!
*[embedded images: img-036-289.png (512x512), img-036-290.png (512x512), img-036-291.png (512x512), img-036-292.png (512x512), img-036-293.png (512x512), img-036-294.png (512x512), img-036-295.png (512x512), img-036-296.png (512x512), img-036-297.png (512x512), img-036-298.png (512x512)]*

## Page 37 — Two paths are node-disjoint if they don't have any node in common
    Two paths are node-disjoint if they don't have any node in common
    except for the source (p) and destination (q).
*[embedded images: img-037-299.png (1511x97)]*

## Page 38 — Two paths are node-disjoint if they don't have any node in common
    Two paths are node-disjoint if they don't have any node in common
    except for the source (p) and destination (q).
*[embedded images: img-038-300.png (499x521), img-038-301.png (1511x97)]*

## Page 39 — Two paths are node-disjoint if they don't have any node in common
    Two paths are node-disjoint if they don't have any node in common
    except for the source (p) and destination (q).
*[embedded images: img-039-302.png (499x521), img-039-303.png (225x122), img-039-304.png (225x122), img-039-305.png (1511x97)]*

## Page 40 — Two paths are node-disjoint if they don't have any node in common
    Two paths are node-disjoint if they don't have any node in common
    except for the source (p) and destination (q).
*[embedded images: img-040-306.png (499x521), img-040-307.png (225x122), img-040-308.png (225x122), img-040-309.png (225x122), img-040-310.png (225x122), img-040-311.png (1511x97)]*

## Page 41 — Two paths are node-disjoint if they don't have any node in common
    Two paths are node-disjoint if they don't have any node in common
    except for the source (p) and destination (q).
*[embedded images: img-041-312.png (1511x97), img-041-313.png (499x521), img-041-314.png (225x122), img-041-315.png (225x122)]*

## Page 42 — Why do node-disjoint paths
    Why do node-disjoint paths
    matter?

## Page 43 — Why do node-disjoint paths
    Why do node-disjoint paths
    matter?
    Correct nodes behave correctly. Therefore, if we receive a message along a
    path composed entirely of correct nodes, we can be sure that the message
    is correct.
    If we receive a message m from f+1 node-disjoint paths then we can deliver it.
    Why:
      - at most f of these paths can contain Byzantine nodes
      - 1 must contain only correct nodes → the message is correct

## Page 44 — Why do node-disjoint paths
    Why do node-disjoint paths
    matter?
                  a       b
                                           c
       p                                             ( p, e, f, g, c, q)
                              ( p, b, q)
                      d                        q
                                     ( p, a, d, q)
              e           g
                      f
*[embedded images: img-044-316.png (512x512), img-044-317.png (512x512), img-044-318.png (512x512), img-044-319.png (512x512), img-044-320.png (512x512), img-044-321.png (512x512)]*

## Page 45 — How do we make sure that the network
       How do we make sure that the network
       contains enough node-disjoint paths?
    k = minimum number of nodes that if removed disconnect the network
*[embedded images: img-045-322.png (1477x99)]*

## Page 46 — What is the minimum number of nodes that
    What is the minimum number of nodes that
    disconnects p and q?
                       a       b
                                     c
          p
                           d             q
                   e           g
                           f

## Page 47 — What is the minimum number of nodes that
    What is the minimum number of nodes that
    disconnects p and q? → 3
    → 3-connected network
                      a      b
                                     c
          p
                         d              q
                   e           g
                         f

## Page 48 — What is the minimum number of nodes that
    What is the minimum number of nodes that
    disconnects p and q? → 3
    → 3-connected network
                      a
                                     c
          p
                                        q
                   e
                         f

## Page 49 — Why do node-disjoint paths and
    Why do node-disjoint paths and
    network connectivity matter?
    connectivity k of a network = maxim number of disjoint paths we can have
    between two nodes p and q
    To solve Reliable Communication with Dolev we need a 2f+1 connected
    network
     - f path may contain byzantine nodes, and if the byzantine remain silent
        we will never receive anything from such paths
     - f+1 are the ones we need in order to deliver
    → f + (f+1) = 2f+1

## Page 50 — message complexity: O(n!)
    message complexity: O(n!)
    delivery complexity: NP
    Complete problem!
*[embedded images: img-050-323.png (640x547)]*

## Page 51 — What Type of Network do we need for
    What Type of Network do we need for
    the Dolev Algorithm to work?
    NECESSARY CONDITION: f+1 connected network
    SUFFICIENT CONDITION: 2f+1 connected network
    STRICT CONDITION: f+1 connected network when removing any possible
    placement of byzantine nodes in the network (NP-Complete Problem)

## Page 52 — CPA Algorithm
     CPA Algorithm
    System Model:
     - Asynchronous model (no assumptions about message delays)
     - n nodes in the network
     - At most f nodes can be faulty in the neighborhood of each node (local bound)
     - Authenticated perfect point-to-point links (pl)
     - No knowledge of the network

## Page 53 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-053-324.png (880x626)]*

## Page 54 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-054-325.png (880x626), img-054-326.png (353x105), img-054-327.png (353x105), img-054-328.png (512x512), img-054-329.png (512x512), img-054-330.png (512x512), img-054-331.png (512x512), img-054-332.png (512x512), img-054-333.png (512x512)]*

## Page 55 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-055-334.png (880x626), img-055-335.png (353x105), img-055-336.png (353x105), img-055-337.png (512x512), img-055-338.png (512x512), img-055-339.png (512x512), img-055-340.png (512x512), img-055-341.png (512x512), img-055-342.png (512x512), img-055-343.png (353x105), img-055-344.png (353x105)]*

## Page 56 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-056-345.png (880x626), img-056-346.png (353x105), img-056-347.png (353x105), img-056-348.png (512x512), img-056-349.png (512x512), img-056-350.png (512x512), img-056-351.png (512x512), img-056-352.png (512x512), img-056-353.png (512x512), img-056-354.png (512x512), img-056-355.png (512x512), img-056-356.png (512x512), img-056-357.png (512x512), img-056-358.png (512x512), img-056-359.png (512x512), img-056-360.png (512x512), img-056-361.png (512x512), img-056-362.png (512x512), img-056-363.png (512x512), img-056-364.png (512x512), img-056-365.png (512x512)]*

## Page 57 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-057-366.png (880x626), img-057-367.png (353x105), img-057-368.png (353x105), img-057-369.png (512x512), img-057-370.png (512x512), img-057-371.png (512x512), img-057-372.png (512x512), img-057-373.png (512x512), img-057-374.png (512x512), img-057-375.png (512x512), img-057-376.png (512x512), img-057-377.png (512x512), img-057-378.png (512x512), img-057-379.png (512x512), img-057-380.png (512x512), img-057-381.png (512x512), img-057-382.png (512x512), img-057-383.png (512x512), img-057-384.png (512x512), img-057-385.png (512x512), img-057-386.png (512x512)]*

## Page 58 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-058-387.png (880x626), img-058-388.png (353x105), img-058-389.png (353x105), img-058-390.png (512x512), img-058-391.png (512x512), img-058-392.png (512x512), img-058-393.png (512x512), img-058-394.png (512x512), img-058-395.png (512x512)]*

## Page 59 — CPA Algorithm
    CPA Algorithm
        1   4
    s   2   5   7
        3   6
*[embedded images: img-059-396.png (880x626), img-059-397.png (353x105), img-059-398.png (353x105), img-059-399.png (512x512), img-059-400.png (512x512), img-059-401.png (512x512), img-059-402.png (512x512), img-059-403.png (512x512), img-059-404.png (512x512)]*

## Page 60 — What Type of Network do we need for
    What Type of Network do we need for
    CPA to work?
    CPA Correctness (from a specific source) – Minimum k-level ordering (MKLO)
*[embedded images: img-060-405.png (1519x1036)]*

## Page 61 — What Type of Network do we need for
    What Type of Network do we need for
    CPA to work?
    CPA Correctness (from a specific source) – Minimum k-level ordering (MKLO)
*[embedded images: img-061-406.png (1627x1018)]*

## Page 62 — What Type of Network do we need for
    What Type of Network do we need for
    CPA to work?
    CPA Correctness (from a specific source) – Minimum k-level ordering (MKLO)
*[embedded images: img-062-407.png (1620x1000)]*

## Page 63 — What Type of Network do we need for
              What Type of Network do we need for
              CPA to work?
              CPA Correctness (from a specific source) – Minimum k-level ordering (MKLO)
    NOTE: you must include all nodes in MKLO
*[embedded images: img-063-408.png (1303x865)]*

## Page 64 — What Type of Network do we need for
    What Type of Network do we need for
    CPA to work?
    CPA Correctness (from a specific source) – Minimum k-level ordering (MKLO)
*[embedded images: img-064-409.png (1351x526)]*

## Page 65 — MKLO Example
    MKLO Example
*[embedded images: img-065-410.png (1048x928)]*

## Page 66 — MKLO Example
    MKLO Example
*[embedded images: img-066-411.png (1174x898)]*

## Page 67 — MKLO Example
    MKLO Example
*[embedded images: img-067-412.png (1099x844)]*

## Page 68
