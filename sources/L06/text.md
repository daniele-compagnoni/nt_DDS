## Page 1 — Dependable Distributed Systems
    Dependable Distributed Systems
    Master of Science in Engineering in Computer
    Science
    AA 2025/2026
    LECTURE 6: DIST RIBUTED MUTUAL EXCLUSION

## Page 2 — Recap - The Mutual Exclusion
    Recap - The Mutual Exclusion
    Problem
    Let us consider
     ◦ a set of processes 𝛱 = {p1, p2, … pn}
     ◦ a set of resources R= {r1, r2, … rm}
                                      r1        r2             rm
                                 p1        pi        pi             p2
                        p1            p2                  pi             pn
    PROBLEM
     ◦ Processes need to access resources exclusively and we need to design a distributed
       abstraction that allows them to coordinate to get access to resources

## Page 3 — Recap - System Model
    Recap - System Model
    Let us consider
     ◦ a set of processes 𝛱 = {p1, p2, … pn}
     ◦ a set of resources R= {r1, r2, … rm}
       ◦ For the sake of simplicity let us assume |R| = 1
    The system is asynchronous
    Processes are not going to fail (they will be always correct)
    Processes communicate by exchanging messages on top of perfect point-to-point
    links

## Page 4 — Recap - The Mutual Exclusion
    Recap - The Mutual Exclusion
    abstraction
    EVENTS
    ◦ request(): it issues a request to enter into the critical section
    ◦ ok(): it notifies the process that it can now access the critical section
    ◦ release(): it is invoked to leave the critical section and to allow someone else to enter
    PROPERTIES
    ◦ Mutual Exclusion: at any time t, at most one process p is running the critical section
    ◦ No-Deadlock: there always exists a process p able to enter the critical section
    ◦ No-Starvation: every request() and release() operation eventually terminate
                      request()              ok()          release()
                                          ME

## Page 5 — Recap - Different Approaches to
    Recap - Different Approaches to
    Distributed Mutual Exclusion
        Coordinator-based
           Token-based (over logical ring topology)
           Quorum-based
        Logical Clock-based

## Page 6 — Coordinator-based Distributed
    Coordinator-based Distributed
    Mutual Exclusion
    BASIC IDEA
     ◦ There exist a special process (i.e., a coordinator) that collects requests and grant
       permission to enter into the critical section
                                                       Init
     Init                                              pending = 
    state = idle                                       current_in_CS=⊥
    coordinator = getCoordinatorId()
                                                       upon event pp2pDeliver(REQ, j) from pj
    upon event request()                                          pending = pending  {pj}
       state = waiting
       trigger pp2pSend(REQ, i) to coordinator         when pending   and current_in_CS=⊥
                                                                  candidate=select_process (pending)
    upon event pp2pDeliver(GRANT_CS)                              pending = pending \ candidate
      state = CS                                                  current_in_CS = candidate
      trigger ok()                                                trigger pp2pSend(GRANT_CS) to candidate
    upon event release()                               upon event pp2pDeliver(REL, j) from pj
       state = idle                                               if current_in_CS = j
       trigger pp2pSend(REL, i) to coordinator                                 current_in_CS = ⊥
                 PROCESS CODE                                       COORDINATOR CODE

## Page 7 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                              (REQ, 1)
            p2
    pending = 
    current_in_CS=⊥
            p3
      state = idle
      coordinator =p2

## Page 8 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
    pending = 
    current_in_CS=⊥                         (REQ, 3)
                                            request()
            p3
                                 state = waiting
      state = idle
      coordinator =p2

## Page 9 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
    pending =                                          pending = {p3}
    current_in_CS=⊥                         (REQ, 3)    current_in_CS=⊥
                                            request()
            p3
                                 state = waiting
      state = idle
      coordinator =p2

## Page 10 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
    pending =                                          pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)
                                            request()
            p3
                                 state = waiting
      state = idle
      coordinator =p2

## Page 11 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
                                                                                pending = {p1}
                                                        pending =              current_in_CS= p3
    pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)
                                            request()
            p3
                                 state = waiting
      state = idle
      coordinator =p2

## Page 12 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
                                                                                pending = {p1}
                                                        pending =              current_in_CS= p3
    pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)
                                                                                              ok()
                                            request()                                               CS
            p3
                                 state = waiting                                               state = CS
      state = idle
      coordinator =p2

## Page 13 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
                                                                                pending = {p1}
                                                        pending =              current_in_CS= p3
    pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)                        (REL, 3)
                                                                                              ok()
                                            request()                                                    release()
                                                                                                    CS
            p3
                                 state = waiting                                                         state = idle
      state = idle
      coordinator =p2

## Page 14 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
            p2
                                                                                pending = {p1}                      pending = {p1}
                                                                                current_in_CS= p3                   current_in_CS= ⊥
    pending =                                          pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)                          (REL, 3)
                                                                                              ok()
                                            request()                                                       release()
                                                                                                    CS
            p3
                                 state = waiting                                                     state = idle
      state = idle
      coordinator =p2

## Page 15 — Example
          Example
                                  request()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
                                                                                                                        (GRANT_CS)
            p2
                                                                                pending = {p1}                      pending = 
                                                                                current_in_CS= p3                   current_in_CS= p1
    pending =                                          pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)                          (REL, 3)
                                                                                              ok()
                                            request()                                                       release()
                                                                                                    CS
            p3
                                 state = waiting                                                     state = idle
      state = idle
      coordinator =p2

## Page 16 — Example                                                                                   
          Example                                                                                                          ok()
                                  request()                                                                                   CS        release()
            p1
                          state = waiting
        state = idle
        coordinator =p2
                                                        (REQ, 1)
                                                                                                                        (GRANT_CS)
            p2
                                                                                pending = {p1}                      pending = 
                                                                                current_in_CS= p3                   current_in_CS= p1
    pending =                                          pending = 
    current_in_CS=⊥                         (REQ, 3)    current_in_CS= p3
                                                                            (GRANT_CS)                          (REL, 3)
                                                                                              ok()
                                            request()                                                       release()
                                                                                                    CS
            p3
                                 state = waiting                                                     state = idle
      state = idle
      coordinator =p2

## Page 17 — Discussion
    Discussion
    PERFORMANCE
    ◦ entering the CS always requires 2 messages (i.e., REQ and GRANT) taking one RTT
    ◦ releasing the CS only requires 1 message
      ◦ such message represent the delay between two different accesses to the CS
                                    PRO            CONS

## Page 18 — Token-based Algorithm on Logical Ring
    Token-based Algorithm on Logical Ring
    BASIC IDEA
    ◦ a process interested to the CS can access it only when it receives a token
    ◦ The token is unique and it is exchanged between processes
    ◦ to guarantee fairness, we can exploit a structured logical topology (i.e., a ring) for
      exchanging messages related to the mutual exclusion protocol

## Page 19 — Token-based Algorithm on Logical Ring
    Token-based Algorithm on Logical Ring
    INTUITION OF THE ALGORITHM
    1. we construct an overlay (i.e., a logical network) as a ring exploiting existing point-to-
       point communication channels
    2. A token is created and inserted in the ring during the initialization phase (i.e., it is
       assigned to a process of the system)
    3. When a process requests the CS
      a.   it waits until it gets the token
      b.   enter the CS and upon release it sends the token to its next on the ring
    4. If a process receives the token and it is not interested in the CS, it simply passes it to
       the next in the ring

## Page 20 — Token-based Algorithm on Logical Ring
    Token-based Algorithm on Logical Ring
    INTUITION
     1. we construct an overlay (i.e., a logical network) as a ring exploiting existing point-to-
         point communication channels
       ◦ The ring is obtained by:
         ◦ storing in a local variable the name of the next process in the ring and
         ◦ allowing the communication only with the next
                                                                                           next1=p2
                    p1                                                                p1
                                                               next5=p1
    p5                             p2                             p5                                   p2
                                                                                                            next2=p3
            p4              p3                                  next4=p5   p4                p3       next3=p4

## Page 21 — Token-based Algorithm on Logical Ring
    Token-based Algorithm on Logical Ring
    INTUITION
    1. we construct an overlay (i.e., a logical network) as a ring exploiting existing point-to-
        point communication channels
      ◦ The ring is obtained by:
         ◦ storing in a local variable the name of the next process in the ring and
         ◦ allowing the communication only with the next
                                                                                           next1=p2
                                                                                      p1
                                                               next5=p1
     Init
     state = idle                                                 p5                                   p2
     next = p(i+1)mod N                                                                                     next2=p3
     …
                                                                next4=p5   p4                p3       next3=p4

## Page 22 — Token-based Algorithm on Logical Ring
    Token-based Algorithm on Logical Ring
    INTUITION OF THE ALGORITHM
    2. A token is created and propagated in the ring during the initialization phase (i.e., it is
       assigned to a process of the system)
                         WARNING: The token must be unique to guarantee mutual exclusion
          Only one process (selected trough a deterministic function) can create the token
                                          during the init
                    p1
                                                         Init
                                                         state = idle
    p5                              p2                   next = p(i+1)mod N
                                                         if self = p0
                                                                     trigger pp2pSend(TOKEN) to next
                                                         …
             p4              p3
*[embedded images: img-022-000.png (122x127), img-022-001.png (122x127)]*

## Page 23 — Token-based Algorithm on Logical Ring
    Token-based Algorithm on Logical Ring
    INTUITION OF THE ALGORITHM
    3. When a process requests the CS
      a.   it waits until it gets the token
      b.   enter the CS and upon release it sends the token to its next on the ring
    4. If a process receives the token and it is not interested in the CS, it simply passes it to
       the next in the ring
                                                            upon event request()
                                                                        state = waiting
      p1
                                                            upon event pp2pDeliver(TOKEN)
                                                                        if state == waiting
                                                                                     state = CS
                      p2                                                             trigger ok()
                             request()   release()                      else
                                                                                     trigger pp2pSend(TOKEN) to next
                                                            upon event release()
                                                                        state = idle
              p3
                                                                        trigger pp2pSend(TOKEN) to next
*[embedded images: img-023-002.png (112x112), img-023-003.png (122x127), img-023-004.png (122x127), img-023-005.png (122x122)]*

## Page 24 — Token-based Algorithm on Logical
    Token-based Algorithm on Logical
    Ring
          Init
          state = idle
          next = p(i+1)mod N
          if self = p0
                        trigger pp2pSend(TOKEN) to next
          upon event request()
                      state = waiting
          upon event pp2pDeliver(TOKEN)
                     if state == waiting
                                  state = CS
                                  trigger ok()
                     else
                                  trigger pp2pSend(TOKEN) to next
          upon event release()
                      state = idle
                      trigger pp2pSend(TOKEN) to next

## Page 25 — Discussion
    Discussion
    The algorithm continuously consume communication resources (even if no one is
    interested to the CS)
    The delay experienced by every process between the request and the grant
    varies between 0 (it just receives the token) and N messages (it just forwarded
    the token)

## Page 26 — Quorum-based Algorithm –
    Quorum-based Algorithm –
    Maekawa’s voting algorithm
    BASIC IDEA
     ◦ to enter the CS every process waits to get the acknowledgement only by a subset of
       processes large enough to guarantee conflicts
    Each process pi has associated a voting set Vi
     ◦ Voting sets must satisfy the following properties
       ◦ pi ∈ V i
       ◦ ∀ i, j, Vi ∩ Vj ≠ ∅ (i.e., there is at least one common member for each pair of voting sets)
       ◦ |Vi| = K (voting sets have all the same size for fairness – same load principle)
       ◦ each pj is contained in M voting sets (same responsibility principle)

## Page 27 — Quorum-based Algorithm –
           Quorum-based Algorithm –
           Maekawa’s voting algorithm
                                                              upon event pp2pDeliver(ACK, j)
    Init
                                                                         replies = replies  {j}
    state = released
    voted = false
                                                              when |replies| == |Vi|-1
    Vi = get_voting_set(i)
                                                                          state = held
    replies = 
    pending = 
                                                              upon event release()
                                                                          state = released
    upon event request()
                                                                          replies = 
                state = wanted
                                                                          for each pj (Vi \pi) do
                for each pj (Vi \pi) do
                                                                                       trigger pp2pSend(REL, i) to pj
                             trigger pp2pSend(REQ, i) to pj
                                                              upon event pp2pDeliver(REL, j)
    upon event pp2pDeliver(REQ, j)
                                                                         if |pending| > 0
               if state == held OR voted == true
                                                                                      candidate=select_next(pending)
                             pending = pending  {j}
                                                                                      pending = pending \candidate
               else
                                                                                      trigger pp2pSend(ACK, i) to candidate
                             trigger pp2pSend(ACK, i) to pj
                                                                                      voted = true
                             voted = true
                                                                         else
                                                                                      voted = false

## Page 28 — Quorum-based Algorithm –
    Quorum-based Algorithm –
    Maekawa’s voting algorithm
    CHALLENGE: How to compute the values K and M to balance load and
    responsibilities?
    ◦ Maekawa showed that the optimal solution which minimize k and allows to get ME is
      having
            2
      ◦ K~ 𝑁
      ◦ M=K
                                                                              2
    ◦ An approximation to define Vi is having sets such that |Vi| ~ 2 𝑁 defined as follows
                                           2      2
      ◦ Place processes in a matrix of size 𝑁 x 𝑁
      ◦ for each pi, let Vi be the union of the rows and columns containing p i

## Page 29 — Example
    Example
    Let us consider a system composed by N = 4 processes
              2              2
     ◦ (M = K ~ 4 and |Vi|~ 2 4)
    Let’s place processes in the matrix and compute Vi
                                                                     V3
                           Process id           V                1            V1
      p1     p2                  1         p 1, p 2 , p 3
                                 2         p 1, p 2 , p 4   2             3
      p3     p4
                                 3         p 1, p 3 , p 4                          V4
                                                                 4
                                 4         p 2, p 3 , p 4
                                                            V2

## Page 30 — Example
    Example
    Let us consider a system composed by N = 9 processes
               2              2
     ◦ (M = K ~ 9 and |Vi|~ 2 9 = 6)
                                                Process id             V
    Let’s place processes in the matrix             1        p 1, p 2, p 3 , p 4, p 7
                                                    2        p 1, p 2, p 3 , p 5, p 8
       p1      p2      p3                           3        p 1, p 2, p 3 , p 6, p 9
       p4      p5      p6                           4        p 4, p 5, p 6 , p 1, p 7
                                                    5        p 4, p 5, p 6 , p 2, p 8
       p7      p8      p9
                                                    6        p 4, p 5, p 6 , p 3, p 9
                                                    7        p 7, p 8, p 9 , p 1, p 4
                                                    8        p 7, p 8, p 9 , p 2, p 5
                                                    9        p 7, p 8, p 9 , p 3, p 6

## Page 31 — WARNING!
                                               WARNING!
         Example                          Maekawa’s Algorithm is
           request()                       not deadlock-free!
    p1
    p2
                                        pending = {p4}
    p3                 pending = {p1}
          request()
    p4
*[embedded images: img-031-006.png (297x55), img-031-007.png (297x55), img-031-008.png (638x66), img-031-009.png (638x66), img-031-010.png (352x55), img-031-011.png (352x55), img-031-014.png (133x55), img-031-015.png (133x55)]*

## Page 32 — Reference
    Reference
    George Coulouris, Jean Dollimore and Tim Kindberg, Gordon Blair "Distributed
    Systems: Concepts and Design (5th Edition)". Addison - Wesley, 2012.
     ◦ Chapter 11 – section 11.2
