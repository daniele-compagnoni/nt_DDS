## Page 1 — Dependable Distributed Systems
                                        Dependable Distributed Systems
                                                  Exercises
                                             October 16th, 2025
    Exercise 1
    With reference to the synchronization of physical clocks, provide the definition of internal and
    external clock synchronization. In addition, consider a system composed of two processes p1 and p2
    and one UTC server pS. Let us assume that:
        ● p1 and p2 communicate with pS by using perfect point-to-point links;
        ● the maximum latency of the channel between pS and p1 is 1 ms;
        ● the maximum latency of the channel between ps and p2 is 2 ms.
    In addition, let us assume that p1 and p2 start a clocks synchronization procedure at a certain time t
    by running the Christian algorithm. Answer to the following questions:
        1. How much is the accuracy bound Dext of the external synchronization obtained by p1 and p2
            at the end of the synchronization?
        2. Is the current system internally synchronized? If yes, determine the internal synchronization
            bound Dint obtained at the end of the procedure.
    Exercise 2
    Let us consider the execution history depicted in the figure
     Given the run depicted in the figure state the truthfulness of the following sentences:
     a   According to the happened-before relation, e5 → e7                                                          T   F
     b   According to the happened-before relation, e4 || e5                                                         T   F
         Let CKi be the variable storing the scalar logical clock of process pi. Let us assume that at time t, CKi
     c   = 0 for each process pi. The logical clock CK2 associated to e6 is strictly larger than the logical clock   T   F
         CK1 associated to e1
         Let CKi be the variable storing the scalar logical clock of process pi. If at time t CK3 = 0 then the
     d                                                                                                               T   F
         logical clock associated to e8 is CK3=3
         Let CKi be the variable storing the vector logical clock of process pi. If at time t CK3 = [0, 0, 0] then
     e                                                                                                               T   F
         the logical clock associated to e8 is CK3=[3, 0, 3]
    For each point, provide a justification for your answer
*[embedded images: img-001-000.png (1284x455)]*

## Page 2 — Exercise 3 (NOTA: assegnare e per una più facile correzione)
    Exercise 3 (NOTA: assegnare e per una più facile correzione)
    Describe timestamping techniques based on scalar logical clocks and vector logical clocks. In
    addition, considering the execution reported in Figure, answer to the following questions:
       1. Apply the scalar clock timestamping technique to the execution assigning a timestamp to
          each event
       2. Apply the vector clock timestamping technique to the execution assigning a timestamp to
          each event
       3. List all pairs of concurrent events in the proposed execution
    Exercise 4
    Consider an asynchronous message passing system that uses vectors clock to implement some causal
    consistency check. The message passing system is composed by 4 processes with IDs 1 to 4, and, as
    usual, the ID is used as displacement in the vector clock (i.e., the locations are (p1, p2, p3, p4) ).
    Vector clocks are updated increasing before send. Processes communicate by point2point links. You
    start debugging process p1 (the process with id 1) in the middle of the algorithm execution. You see
    the following stream of messages exiting and entering the ethernet card of process p1:
       ●   Time 00:00 – EXITING: Send Message [MSG CONTENT] Vector Clock: (1, 0, 0, 0)
       ●   Time 00:05 – ENTERING: Rcvd Message [MSG CONTENT] Vector Clock: (1, 2, 3, 1)
       1. Draw an execution that justifies the vectors clocks you are seeing. Is such an execution
          unique?
       2. There exists an execution that justifies the vector clocks and where there exists at least a
          process that does not send any message? Justify your answer.
*[embedded images: img-002-001.png (896x390)]*

## Page 3 — Exercise 5
    Exercise 5
    Let us consider a distributed system composed of N processes p1, p2, … pn, each one having a unique
    integer identifier. Processes are arranged in line topology as in the following figure, with consecutive
    identifiers.
    Let us assume that there are no failures in the system (i.e., processes are always correct) and that
    topology links are implemented through perfect point-to-point links.
    Write the pseudo-code of a distributed algorithm that builds the abstraction of a perfect point-to-point
    link between any pair of processes (i.e., also between those that are not directly connected, such as
    p1 and p3).
*[embedded images: img-003-002.png (1155x170)]*
