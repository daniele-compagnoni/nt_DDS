## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in
    Computer Science
    AA 2025/2026
    LECTURE 20: REGIST ERS IN PRESE NCE OF BYZAN TINE
    PROCESSES

## Page 2 — Safe Register Specification
    Safe Register Specification
*[embedded images: img-002-000.png (1259x900)]*

## Page 3 — Safe Register
             Safe Register
    Writer         Write (1)               Write (2)
    Reader                     Read()->1
    Reader                                        Read()->5

## Page 4 — Byzantine Tolerant Safe Register (1,n)
               Byzantine Tolerant Safe Register (1,n)
         1 Writer                       n Readers
                                                              •   Client-Server paradigm
                          Clients
               W                                              •   Asynchronous System
                                                              •   autheticated perfect point-to-point link
                    write_return()          read_return(v’)
                                                              •   f servers may be Byzantine
    write(v)                   read()
                                                              •   any client may crash but they cannot be Byzantine
                                                                                                   Do not confuse
                               Servers/Replicas                                                       n with N

## Page 5 — Safe Register Intuition
    Safe Register Intuition
    We have to assure that once writer returns from a write operation, then any following
    read operation returns the last written value.
     ◦ Write operation: sends <v,wts> to servers and waits for ACK messages.
                               How many ACK messages?
       Enough to be sure that enough correct servers deliver <v,wts>
     ◦ Read operation: sends a read request and waits for reply messages.
                              How many reply messages?
     Enough to be able to read newest value, not an old value or never written

## Page 6 — How large should the quorum be?
        How large should the quorum be?
                                                                                                                                Correct servers
    1           Writer                                                  2            Writer       write() returns           f
                                                                                                                                with the last
                                                                                                                                written value
                                                                                                                                Byzantine
                                                                                                                            f
                                                                                                                                servers
                             Very slow
                             msg
            f            f                          1                           f             f                         1
                                         f                                                                    f
                                             If we consider: N>3f
                                             Quorum: (N+f)/2        4               Reader           Reader could return an
    3           Reader                                                                               old value or nothing.
                                                                            f            f                          1
        f                                          1                                                      f
                     f               f

## Page 7 — Masking Quorum
    Masking Quorum
    The kind of quorum working for Byzantine Broadcast here is not enough.
    Safe Register has a stronger semantic with respect to broadcast. We require that
    a write operation is visible to all once it terminates.
    To implement safe registers we use Masking Quorums:
                                      N>4f
                                      Quorum: (N+2f)/2 (i.e., 3f+1)

## Page 8 — N>4f
    N>4f
    Quorum: (N+2f)/2
                                                                    Read return
                                         Write return   Read()->v
         Reader
                              Write(v)
          Writer
                1
                f
             f
                       Very
                       slow
                       msg
            f
            f

## Page 9 — Assumption
                                                                   Assumption
                                                                      N>4f
                                                               1
    byzhighestval (·): selects the value from the pair that
    occurs more than f time and with the highest timestamp.
    If no pair exists, the reader selects a default value v0
    from the domain of the register.                           2
*[embedded images: img-009-001.png (1331x840), img-009-002.png (1192x745)]*

## Page 10 — N>4f
    N>4f
    Quorum: (N+2f)/2
                                                                    Read return
                                         Write return   Read()->v
         Reader
                              Write(v)                                     2
          Writer
                                               1
                1
                f
             f
                       Very
                       slow
                       msg
            f
            f

## Page 11 — Regular Registers
    Regular Registers
    The specification does not change
    We will discuss two implementations:
    1.   Using cryptography
    2.   Without cryptography

## Page 12 — Regular Register
    Regular Register
    Implementation with cryptographic assumptions
    BASIC IDEA -> evolution of Majority voting Algorithm
     ◦ the writer signs the timestamp/value pair
     ◦ Processes store it together with the signature
     ◦ The reader verifies the signature on each timestamp/value pair received in a VALUE
       message and ignores those with invalid signatures
          A Byzantine process is prevented from returning an arbitrary timestamp
      and value in the VALUE message, although it may include a signed value with
          an outdated timestamp
*[embedded images: img-012-003.png (77x58)]*

## Page 13 — Regular Register
    Regular Register
    Implementation with cryptographic assumptions
                                 Assumption
                                    N>3f
                                               i.e. > 2f
                i.e. > 2f

## Page 14 — N>3f                                                                                  Very
    N>3f                                                                                  Very
    Quorum: (N+2f)/2                                                                      slow
                                                                                          msg
                                                                Read return
                                  Write return   Read()->v
         Reader
                       Write(v)                                         2
          Writer
                                        1
                1
                f
            f
                                                             #1 <v, 1, 𝞼(v, 1)>
                                                             #f < 0, 0, 𝞼(0, 0)> correct but slow
                                                             #f < 0, 0, 𝞼(0, 0)> Byzantine
            f

## Page 15 — N>3f                                                                   Very
    N>3f                                                                   Very
    Quorum: (N+2f)/2                                                       slow
                                                                           msg
                                                 Read return
                                  Read()->v
         Reader
                       Write(v)
          Writer
                1
                f
            f
                                              #1 <0, 0, 𝞼(0, 0)>
                                              #f < 0, 0, 𝞼(0, 0)> correct but slow
                                              #f < 0, 0, 𝞼(0, 0)> Byzantine
            f

## Page 16 — Regular Register
    Regular Register
    Implementation without cryptographic assumptions
    the writer process p uses two phases to write a new                         Assumption
     ◦ a pre-write phase and                                                       N>3f
     ◦ a write phase
    Why one phase is not enough?             In order to terminate, the
                                              write cannot wait more
                                                than N-f ack (i.e., 3)
                                                                   The reader is not able to choose a
                                                                   value:
                                                                   1. Value ⊥could be old given that
                                                                       process s provided value x with ts 1
                                                                   2. Value x could be a fake value
                                                                       generated by a Byzantine process
*[embedded images: img-016-004.png (77x58)]*

## Page 17 — Regular Register
    Regular Register
    Implementation without cryptographic assumptions
    the writer process p uses two phases to write a new
     ◦ a pre-write phase: the writer sends PREWRITE messages with the current timestamp/value pair.
       Then it waits until it receives PREACK messages from N − f processes
     ◦ a write phase: the writer sends ordinary WRITE messages, again containing the current time-
       stamp/value pair, and then waits until it receives ACK messages from N −f processes
    Every process stores two timestamp/value pairs, one from the pre-write phase and one
    from the write phase

## Page 18 — Intuition
        Intuition
                                                r can infer that one of the three processes is faulty
                                                (the writer received N − f ack for the pre-write
        (0, ⊥)                                  phase for (1, x) hence, either s sent the wrong
        (0, ⊥)             write (x)            written pair or q sent the wrong pre-written pair, as
    p                                           r itself is obviously correct).
                  (1, x)               (1, x)
                  (0, ⊥)               (1, x)
    q
                                                                 (0, ⊥)
                                                                 (0, ⊥)
        (0, ⊥)
    r   (0, ⊥)
        (0, ⊥)                                              (0, ⊥)        (1, x)
        (0, ⊥)                                              (0, ⊥)        (1, x)
    s
                 (1, x)                (1, x)
                 (0, ⊥)                (1, x)
*[embedded images: img-018-005.png (77x58)]*

## Page 19 — Regular Register
    Regular Register
    write Implementation without cryptographic
    assumptions

## Page 20 — Regular Register
    Regular Register
    read Implementation without cryptographic
    assumptions
                                      TRUE if readlist contains a pair
                                     (ts,v) that is found in the entries
                                         of more than f processes
                                             readlist contains a pair (ts,v) such
                                             there is a Byzantine quorum (Q)
                                             of entries in readlist whose
                                             highest timestamp/value pair,
                                             selected among the pre-written
                                             or written pair of the entries, is
                                             (ts, v)

## Page 21 — Example
    Example
*[embedded images: img-021-016.png (77x58)]*

## Page 22 — Regular Register
    Regular Register
    without cryptographic assumptions:
    Observations
    Termination property must be relaxed in to finite-write termination
     ◦ Instead of requiring that every operation of a correct process eventually terminates, a
       read operation that is concurrent with infinitely many write operations may not
       terminate
                       It has been shown that such a relaxation is necessary

## Page 23 — Exercise
    Exercise
    Does the Regular Register implementation without cryptographic assumption
    satisfy also the atomic specification?

## Page 24 — References
    References
    C. Cachin, R. Guerraoui and L. Rodrigues. Introduction to Reliable and Secure
    Distributed Programming, Springer, 2011
     ◦ Chapter 4 – Sections 4.6 and 4.7
