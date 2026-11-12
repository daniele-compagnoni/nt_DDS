## Page 1 — Dependable Distributed Systems
                            Dependable Distributed Systems
                 Master of Science in Engineering in Computer Science
                                       AA 2025/2026
    Ex 1: Let channel A and channel B be two different types of point-to-point channels
    satisfying the following properties:
        ● channel A: if a correct process pi sends a message m to a correct process pj at
            time t, then m is delivered by pj by time t+.
        ● channel B: if a correct process pi sends a message m to a correct process pj at
            time t, then m is delivered by pj with probability pcons (pcons <1).
    Let us consider the following systems composed by 4 processes p1, p2, p3 and p4
    connected through channels A and channels B.
    Assuming that each process pi is aware of the type of channel connecting it to any
    other process, answer to the following questions:
       1. is it possible to design an algorithm implementing a perfect failure detector
           in system 2 when only processes having an outgoing channel of type B can
           fail by crash?
       2. is it possible to design an algorithm implementing a perfect failure detector
           in system 2 if any process can fail by crash?
       3. is it possible to design an algorithm implementing a perfect failure detector
           in system 3?
    For each point, if an algorithm exists write its pseudo-code, otherwise show the
    impossibility.
    Ex 2: Consider a distributed system composed by n processes {p1,p2,…,pn} that
    communicate by exchanging messages on top of a line topology, where p1 and pn
    are respectively the first and the last process of the network.
    Initially, each process knows only its left neighborsand its right neighbor (if they
    exist) and stores the respective identifiers in two local variables LEFT and RIGHT.
    Processes may fail by crashing, but they are equipped with a perfect oracle that
    notifies at each process the new neighbor (when one of the two fails) through the
    following primitives:
        ● Left_neighbour(px): process px is the new left neighbor of pi
*[embedded images: img-001-000.png (558x247)]*

## Page 2 — ●   Right_neighbour(px): process px is the new right neighbor of pi
       ●   Right_neighbour(px): process px is the new right neighbor of pi
    Both the events may return a NULL value in case pi becomes the first or the last
    process of the line.
    Each process can communicate only with its neighbors.
    Write the pseudo-code of an algorithm implementing a Leader Election primitive
    assuming that channels connecting two neighbor processes are perfect.
    SOLUTION
    INIT
    left=get_left(my_id)
    right=get_lright(my_id)
    leader=null
    when leader == null or left ==null
          if left == null
                   leader=my_id
                   trigger Leader(leader)
                   trigger pp2pSend(NEW_LEADER, leader) to right
    upon event pp2pDeliver(NEW_LEADER, l)
          if l > leader
                   leader = l
                   trigger Leader(leader)
          pp2pSend(NEW_LEADER, leader) to right
    upon event new_right(pj)
          right=pj
          trigger pp2pSend(NEW_LEADER, leader) to right
    upon event new_left(pj)
          left=pj

## Page 3 — Ex 3: Consider the partial execution depicted in the Figure
    Ex 3: Consider the partial execution depicted in the Figure
    Answer to the following questions:
       1. Complete the execution in order to have a run satisfying Uniform Reliable
          Broadcast.
       2. Complete the execution in order to have a run satisfying Regular Reliable
          Broadcast but not Uniform Reliable Broadcast.
       3. Complete the execution in order to have a run satisfying Best Effort
          Broadcast but not Regular Reliable Broadcast.
    NOTE: In order to solve the exercise, you can add broadcast, deliver and crash
    events but you cannot remove anything from the run.
    Ex 4: Consider a distributed system composed by n processes {p1,p2,…,pn}
    identified through unique integer identifiers. Processes may communicate using
    perfect point-to-point links. Links are available between any pair of processes.
    Processes may fail by crash and each process has access to a perfect failure
    detector.
    Modify the algorithms implementing a distributed mutual exclusion abstraction
    discussed during the lectures to allow them to tolerate crash failures.
    SOLUTION for Leader based Algorithm
    PROCESS CODE
    Init
    state = idle
    coordinator = getCoordinatorId()
    correct = {p1, p2, … pn}
    transition = false
    upon event request()
       state = waiting
       trigger pp2pSend(REQ, i) to coordinator
*[embedded images: img-003-001.png (870x319), img-003-002.png (870x319)]*

## Page 4 — upon event pp2pDeliver(GRANT_CS)
    upon event pp2pDeliver(GRANT_CS)
      state = CS
      trigger ok()
    upon event release()
       state = idle
       trigger pp2pSend(REL, i) to coordinator
    upon event crash(pj)
          correct = correct \{pj}
          if coordinator == pj
                  coordinator = getCoordinatorId(correct)
                  if coordinator == self
                          % manage transition
                          transition = true
                          pending = 
                          current_in_CS=⊥
                          ACK=NACK=
                          for every pk  correct
                                   trigger pp2pSend(CHECK_CS) to pk
                  else
                          if state == waiting
                                   trigger pp2pSend(REQ, i) to coordinator
    upon event pp2pDeliver(CHECK_CS) from coordinator
          if state== CS
                   trigger pp2pSend(ACK, self) to coordinator
          else
                   trigger pp2pSend(NACK, self) to coordinator
    COORDINATOR CODE
    Init
    pending = 
    current_in_CS=⊥
    correct = {p1, p2, … pn}
    transition = false
    upon event pp2pDeliver(REQ, j) from pj
          pending = pending  {pj}
    when pending   and current_in_CS=⊥ and not transition
          candidate=select_process (pending)
          pending = pending \ candidate
          current_in_CS = candidate
          trigger pp2pSend(GRANT_CS) to candidate

## Page 5 — upon event pp2pDeliver(REL, j) from pj
    upon event pp2pDeliver(REL, j) from pj
          if current_in_CS == j
                  current_in_CS = ⊥
    upon event crash(pj)
          correct = correct \{pj}
          if pj  pending
                  pending = pending \{pj}
          if current_in_CS= pj
                  current_in_CS=⊥
    upon event pp2pDeliver (ACK, j)
          current_in_CS = j
          transition= false
    upon event pp2pDeliver (NACK, j)
          NACK= NACK  {j}
    when correct  NACK
          transition = false
