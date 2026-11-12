## Page 1 — Information Dissemination
    Information Dissemination
    in large scale systems:
    Publish/Subscribe
     Credits: slides provided by Prof. Leonardo Querzoni and Prof. Roberto Baldoni

## Page 2 — ■The publish/subscribe communication paradigm:
    ■The publish/subscribe communication paradigm:
        ■Publishers: produce data in the form of events.
        ■Subscribers: declare interests on published data with subscriptions.
        ■Each subscription is a filter on the set of published events.
        ■An Event Notification Service (ENS) notifies to each subscriber every published
          event that matches at least one of its subscriptions.
                                                                                             3
                         publish
                                                                   subscribe
                                                                    notify
                                                                  unsubscribe
                                                                                           Basic building blocks
*[embedded images: img-002-000.png (1024x768), img-002-001.png (1024x768), img-002-002.png (800x600), img-002-003.png (800x600), img-002-004.png (759x378), img-002-005.png (759x378)]*

## Page 3 — ■Publish/subscribe was thought as a comprehensive solution for those problems:
    ■Publish/subscribe was thought as a comprehensive solution for those problems:
      ■Many-to-many communication model - Interactions take place in an environment
        where various information producers and consumers can communicate, all at the same
                                                                                                   2
        time. Each piece of information can be delivered at the same time to various
        consumers. Each consumer receives information from various producers.
      ■Space decoupling - Interacting parties do not need to know each other. Message
        addressing is based on their content.
      ■Time decoupling - Interacting parties do not need to be actively participating in the
        interaction at the same time. Information delivery is mediated through a third party.
      ■Synchronization decoupling - Information flow from producers to consumers is also
        mediated, thus synchronization among interacting parties is not needed.
                                                                                                The pub/sub interaction model
      ■Push/Pull interactions - both methods are allowed.
    ■These characteristics make pub/sub perfectly suited for distributed applications
    relying on document-centric communication.
*[embedded images: img-003-006.png (1024x768), img-003-007.png (1024x768), img-003-008.png (800x600), img-003-009.png (800x600)]*

## Page 4 — ■Events represent information structured following an event schema.
    ■Events represent information structured following an event schema.
    ■The event schema is fixed, defined a-priori, and known to all the
      participants.
    ■It defines a set of fields or attributes, each constituted by a name
      and a type. The types allowed depend on the specific
                                                                               4
      implementation, but basic types (like integers, floats, booleans,
      strings) are usually available.
                                                                            Event schema and subscription models
    ■Given an event schema, an event is a collection of values, one for
      each attribute defined in the schema.
*[embedded images: img-004-010.png (1024x768), img-004-011.png (1024x768), img-004-012.png (800x600), img-004-013.png (800x600)]*

## Page 5 — ■Example: suppose we are dealing with an application whose
    ■Example: suppose we are dealing with an application whose
    purpose is to distribute updates about computer-related blogs.
         name
     blog_name
     address
                      type
                   string
                   URL
                               ANY
                               ANY
                                              allowed values
                   enumeratio [hardware, software, peripherals,                  Event
                                                                                                            5
     genre
     author
                   n
                   string
                              development]
                               ANY
                                                                                Schema
                                                                                                         Event schema and subscription models
     abstract      string      ANY
     rating        integer     [1-5]
     update_date   date        >1-1-1970 00:00
                                                          name                      value
                                                 blog_name        Prad.de
                                                 address          http://www.prad.de/en/index.html
                              Event              genre            peripherals
                                                 author           Mark Hansen
                                                 abstract         “The review of the new TFT panel...”
                                                 rating           4
                                                 update_date      26-4-2006 17:58
*[embedded images: img-005-014.png (1024x768), img-005-015.png (1024x768), img-005-016.png (800x600), img-005-017.png (800x600)]*

## Page 6 — ■Subscribers express their interests in specific events issuing
    ■Subscribers express their interests in specific events issuing
      subscriptions.
    ■A subscription is, generally speaking, a constraint expressed on the
      event schema.
    ■The Event Notification Service will notify an event e to a
                                                                                 6
      subscriber x only if the values that define the event satisfy the
      constraint defined by one of the subscriptions s issued by x. In this
                                                                              Event schema and subscription models
      case we say that e matches s.
    ■Subscriptions can take various forms, depending on the
      subscription language and model employed by each specific
      implementation.
    ■Example: a subscription can be a conjunction of constraints each
      expressed on a single attribute. Each constraint in this case can be
      as simple as a >=< operator applied on an integer attribute, or
      complex as a regular expression applied to a string.
*[embedded images: img-006-018.png (1024x768), img-006-019.png (1024x768), img-006-020.png (800x600), img-006-021.png (800x600)]*

## Page 7 — ■From an abstract point of view the event schema defines an n-
    ■From an abstract point of view the event schema defines an n-
      dimensional event space (where n is the number of attributes).
    ■In this space each event e represents a point.
    ■Each subscription s identifies a subspace.
    ■An event e matches the subscription s if, and only if, the
                                                                             7
      corresponding point is included in the portion of the event space
      delimited by s.
                                                                          Event schema and subscription models
*[embedded images: img-007-022.png (1024x768), img-007-023.png (1024x768), img-007-024.png (800x600), img-007-025.png (800x600), img-007-026.png (638x256), img-007-027.png (638x256)]*

## Page 8 — ■Depending on the subscription model used we distinguish various
    ■Depending on the subscription model used we distinguish various
      flavors of publish/subscribe:
        ■Topic-based
        ■Hierarchy-based
        ■Content-based
                                                                          8
        ■Type-based
        ■Concept-based
                                                                       Event schema and subscription models
        ■XML-based
        ■.........
*[embedded images: img-008-028.png (1024x768), img-008-029.png (1024x768), img-008-030.png (800x600), img-008-031.png (800x600)]*

## Page 9 — ■Topic-based selection: data published in the system is mostly
    ■Topic-based selection: data published in the system is mostly
    unstructured, but each event is “tagged” with the identifier of a topic
    it is published in. Subscribers issue subscriptions containing the topics
    they are interested in.
    ■A topic can be thus represented as a “virtual channel” connecting
    producers to consumers. For this reason the problem of data
                                                                                            9
    distribution in topic-based publish/subscribe systems is considered
    quite close to group communications.
                                                                                Event schema and subscription models
*[embedded images: img-009-032.png (1024x768), img-009-033.png (1024x768), img-009-034.png (800x600), img-009-035.png (800x600), img-009-036.png (590x174), img-009-037.png (590x174)]*

## Page 10 — ■Hierarchy-based selection: even in this case each event is
    ■Hierarchy-based selection: even in this case each event is
    “tagged” with the topic it is published in, and Subscribers issue
    subscriptions containing the topics they are interested in.
                                                                              1
    ■Contrarily to the previous model, here topics are organized in a
    hierarchical structure which express a notion of containment
    between topics. When a subscriber subscribe a topic, it will receive
                                                                              0
    all the events published in that topic and in all the topics present in
    the corresponding sub-tree.
                                                                              Event schema and subscription models
*[embedded images: img-010-038.png (1024x768), img-010-039.png (1024x768), img-010-040.png (800x600), img-010-041.png (800x600), img-010-042.png (619x205), img-010-043.png (619x205)]*

## Page 11 — ■Content-based selection: all the data published in the system is
    ■Content-based selection: all the data published in the system is
    mostly structured. Each subscription can be expressed as a
    conjunction of constrains expressed on attributes. The Event
                                                                         1
    Notification Service filters out useless events before notifying a
    subscriber.
                      event1:
                                                                         1
                      name= Acme cables
                      value=23$
                                                                         Event schema and subscription models
                       e1                     e1
                      e2                      e1
                     event2:
                     name= Acme RE
                     value=18$
*[embedded images: img-011-054.png (1024x768), img-011-055.png (1024x768), img-011-056.png (800x600), img-011-057.png (800x600), img-011-058.png (590x265), img-011-059.png (590x265)]*

## Page 12 — ■ Where Publish subscribe is used
    ■ Where Publish subscribe is used
       ■Transport component of EDA architectures
       ■ Data Distribution Services
                                                                         1
       ■ Transport component of context aware distributed applications   1
*[embedded images: img-012-060.png (1024x768), img-012-061.png (1024x768), img-012-062.png (800x600), img-012-063.png (800x600)]*

## Page 13 — ■ EDA characteristics: three principal building blocks
    ■ EDA characteristics: three principal building blocks
       ■Sense: The sensing block gathers data from within and outside the
         controlled system                                                          1
       ■Analyse: Data are analyzed
       ■Respond: Analysis used to determine whether appropriate actions are to
         be timely undertaken in response to what has been sensed (respond block)
                                                                                    1
                                      ■A control loop is enabled
                                           ■The sensing part obtains data that
                                             defines the “real” state
                Controlled
                 System                    ■The analysis part correlates data in
                                             order to determine the current state
                                           ■When reality deviates from that
                                             expected then the respond part acts
                                             on the system (e.g, sends alerts)
*[embedded images: img-013-064.png (1024x768), img-013-065.png (1024x768), img-013-066.png (800x600), img-013-067.png (800x600), img-013-068.png (210x131), img-013-069.png (210x131)]*

## Page 14 — ■ EDA Architecture
    ■ EDA Architecture
      ■ Event Correlation and Processing             1
      ■ Event Distribution
       ■ Publish subscribe help in doing some pre-
                                                     1
              processing of the events as well as
              reducing the network load
                           Complex Event
                            Processing
                         Event Dissemination
                         (Publish-Subscribe)
*[embedded images: img-014-070.png (1024x768), img-014-071.png (1024x768), img-014-072.png (800x600), img-014-073.png (800x600), img-014-074.png (442x133), img-014-075.png (442x133), img-014-090.png (442x118), img-014-091.png (442x118), img-014-092.png (158x47), img-014-093.png (158x47), img-014-096.png (191x46), img-014-097.png (191x46)]*

## Page 15 — ■The Event Notification Service is usually implemented as a:
    ■The Event Notification Service is usually implemented as a:
        ■Centralized service: the ENS is implemented on a single server.
        ■Distributed service: the ENS is constituted by a set of nodes, event brokers,
                                                                                         1
          which cooperate to implement the service.
    ■The latter is usually preferred for large settings where scalability is
                                                                                         2
      a fundamental issue.
                                                                                         General architecture
*[embedded images: img-015-098.png (1024x768), img-015-099.png (1024x768), img-015-100.png (800x600), img-015-101.png (800x600), img-015-102.png (461x308), img-015-103.png (461x308)]*

## Page 16 — • Modern ENSs are implemented through a set of processes, called event brokers,
    • Modern ENSs are implemented through a set of processes, called event brokers,
      forming an overlay network.
    • Each client (publisher or subscriber) accesses the service through a broker that   1
      masks the system complexity.
                                                                                         3
                                                                                         Event routing
    • An event routing mechanism routes each event inside the ENS from the broker
      where it is published to the broker(s) where it must be notified.
*[embedded images: img-016-104.png (1024x768), img-016-105.png (1024x768), img-016-106.png (800x600), img-016-107.png (800x600), img-016-108.png (448x308), img-016-109.png (448x308)]*

## Page 17 — ■Event flooding: each event is broadcast from the publisher in the whole
    ■Event flooding: each event is broadcast from the publisher in the whole
    system.
    ■The implementation is straightforward but very expensive.
                                                                                   1
    ■This solution has the highest message overhead with no memory overhead.
                                                                                   4
                                                              x>30
                   x=22
                                                                x=167
                                                               x<18 AND x>10
                                                                x=30 OR x>200
                x>40
                                                                            x=30
                                                                                   Event routing
         x>10
                                                                        x<>30
                                       x<5
*[embedded images: img-017-110.png (1024x768), img-017-111.png (1024x768), img-017-112.png (800x600), img-017-113.png (800x600), img-017-114.png (493x319), img-017-115.png (493x319), img-017-116.png (440x282), img-017-117.png (440x282)]*

## Page 18 — ■Subscription flooding: each subscription is copied on every broker, in order to build
    ■Subscription flooding: each subscription is copied on every broker, in order to build
    locally complete subscription tables. These tables are then used to locally match events and
    directly notify interested subscribers. This approach suffers from a large memory overhead,
    but event diffusion is optimal. It is impractical in applications where subscriptions change
                                                                                                   1
    frequently.
                           x>30
                           x<>30
                                    IP x
                                    IP y
                                                                                                   5
                            x<5     IP z
                           x>40    IP w                                   x>30
                           x>10    IP xyz
                    x=22
                                                                             x=167
                                                                           x<18 AND x>10
                                                                            x=30 OR x>200
                 x>40
                                                                                         x=30
                                                                                                   Event routing
          x>10
                                                                                     x<>30
                                              x<5
*[embedded images: img-018-118.png (1024x768), img-018-119.png (1024x768), img-018-120.png (800x600), img-018-121.png (800x600), img-018-122.png (493x319), img-018-123.png (493x319), img-018-124.png (454x256), img-018-125.png (454x256)]*

## Page 19 — 1
                                                                                             1
    Filter-based routing: subscriptions are partially diffused in the system and used to
    build routing tables. These tables, are then exploited during event diffusion to
    dynamically build a multicast tree that (hopefully) connects the publisher to all, and
    only, the interested subscribers.
                                                                                             6
                                                                     x>30
                   x=22
                                                                        x=167
                                                                      x<18 AND x>10
                                                                       x=30 OR x>200
                x>40
                                                                                    x=30
                                                                                             Event routing
         x>10
                                                                                x<>30
                                           x<5
*[embedded images: img-019-126.png (1024x768), img-019-127.png (1024x768), img-019-128.png (800x600), img-019-129.png (800x600), img-019-130.png (493x319), img-019-131.png (493x319)]*

## Page 20 — 1
                                                                                                                              1
    Filter-based routing: subscriptions are partially diffused in the system and used to
    build routing tables. These tables, are then exploited during event diffusion to
    dynamically build a multicast tree that (hopefully) connects the publisher to all, and
    only, the interested subscribers.
                     3
                           ANY
                                       a
                                       5
                                       1
                                       2
                                              x>=30 OR (x<18 AND x>10)
                                                       ANY
                                                         -
                                                         -
                                                                         b
                                                                         3
                                                                             x>=30 OR (x<18 AND x>10)
                                                                                       ANY
                                                                                                                              6
                                                                                             x>30       e          ANY
                                                                                                        5       x>10 OR x<5
                    x=22
                                                                                               x=167
                                                                                             x<18 AND x>10
                                                                                                        d          ANY
    6            x>10
                                                                                                        9       x>10 OR x<5
    8             x<5
                                                                                                        f            -
    9            ANY                                                                           x=30 OR x>200
    3   x>=30 OR (x<18 AND x>10)
                x>40
                                                                                                            x=30
                                                                                                                              Event routing
         x>10
                                   7       x>10
                                                                                                        x<>30
                                   5       ANY
                                                             x<5
*[embedded images: img-020-132.png (1024x768), img-020-133.png (1024x768), img-020-134.png (800x600), img-020-135.png (800x600), img-020-136.png (493x319), img-020-137.png (493x319)]*

## Page 21 — 1
                                                                                                                              1
    Filter-based routing: subscriptions are partially diffused in the system and used to
    build routing tables. These tables, are then exploited during event diffusion to
    dynamically build a multicast tree that (hopefully) connects the publisher to all, and
    only, the interested subscribers.
                     3
                           ANY
                                       a
                                       5
                                       1
                                       2
                                              x>=30 OR (x<18 AND x>10)
                                                       ANY
                                                         -
                                                         -
                                                                         b
                                                                         3
                                                                             x>=30 OR (x<18 AND x>10)
                                                                                       ANY
                                                                                                                              6
                                                                                             x>30       e          ANY
                                                                                                        5       x>10 OR x<5
                    x=22
                                                                                               x=167
                                                                                             x<18 AND x>10
                                                                                                        d          ANY
    6            x>10
                                                                                                        9       x>10 OR x<5
    8             x<5
                                                                                                        f            -
    9            ANY                                                                           x=30 OR x>200
    3   x>=30 OR (x<18 AND x>10)
                x>40
                                                                                                            x=30
                                                                                                                              Event routing
         x>10
                                   7       x>10
                                                                                                        x<>30
                                   5       ANY
                                                             x<5
*[embedded images: img-021-138.png (1024x768), img-021-139.png (1024x768), img-021-140.png (800x600), img-021-141.png (800x600), img-021-142.png (493x319), img-021-143.png (493x319), img-021-144.png (440x254), img-021-145.png (440x254)]*

## Page 22 — 1
                                                                                                                              1
                     3
                           ANY
                                       a
                                       5
                                       1
                                       2
                                              x>=30 OR (x<18 AND x>10)
                                                       ANY
                                                         -
                                                         -
                                                                         b
                                                                         3
                                                                             x>=30 OR (x<18 AND x>10)
                                                                                       ANY
                                                                                                                              6
                                                                                             x>30       e          ANY
                                                                                                        5       x>10 OR x<5
                    x=22
                                                                                               x=167
                                                                                             x<18 AND x>10
                                                                                                        d          ANY
    6            x>10
                                                                                                        9       x>10 OR x<5
    8             x<5
                                                                                                        f            -
    9            ANY                                                                           x=30 OR x>200
    3   x>=30 OR (x<18 AND x>10)
                x>40
                                                                                                            x=30
                                                                                                                              Event routing
         x>10
                                   7       x>10
                                                                                                        x<>30
                                   5       ANY
                                                             x<5
*[embedded images: img-022-146.png (1024x768), img-022-147.png (1024x768), img-022-148.png (800x600), img-022-149.png (800x600), img-022-150.png (493x319), img-022-151.png (493x319), img-022-152.png (493x319), img-022-153.png (493x319), img-022-154.png (440x254), img-022-155.png (440x254)]*

## Page 23 — ■Rendez-Vous routing: it is based on two functions, namely SN and EN, used to
    ■Rendez-Vous routing: it is based on two functions, namely SN and EN, used to
    associate respectively subscriptions and events to brokers in the system.
    ■Given a subscription s, SN(s) returns a set of nodes which are responsible for
                                                                                          1
    storing s and forwarding received events matching s to all those subscribers that
    subscribed it.
    ■Given an event e, EN(e) returns a set of nodes which must receive e to match it
                                                                                          7
    against the subscriptions they store.
    ■Event routing is a two-phases process: first an event e is sent to all brokers
    returned by EN(e), then those brokers match it against the subscriptions they store
    and notify the corresponding subscribers.
    ■This approach works only if for each subscription s and event e, such that e
    matches s, the intersection between EN(e) and SN(s) is not empty (mapping
    intersection rule).
                                                                                          Event routing
*[embedded images: img-023-156.png (1024x768), img-023-157.png (1024x768), img-023-158.png (800x600), img-023-159.png (800x600)]*

## Page 24 — ■Rendez-Vous routing: example.
    ■Rendez-Vous routing: example.
    ■Phase 1: two nodes issue the same subscription S.   1
                                                         8
                                                         Event routing
    ■SN(S) = {4,a}
*[embedded images: img-024-160.png (1024x768), img-024-161.png (1024x768), img-024-162.png (800x600), img-024-163.png (800x600), img-024-164.png (493x319), img-024-165.png (493x319)]*

## Page 25 — ■Rendez-Vous routing: example.
    ■Rendez-Vous routing: example.
    ■Phase 1I: an event e matching S is routed toward the rendez-vous node where
    it is matched against S.
                                                                                   1
                                                                                   9
    ■EN(e) = {5,6,a}
                                                                                   Event routing
    ■Broker a is the rendez-vous point between event e and subscription S.
*[embedded images: img-025-166.png (1024x768), img-025-167.png (1024x768), img-025-168.png (800x600), img-025-169.png (800x600), img-025-170.png (493x319), img-025-171.png (493x319)]*

## Page 26 — ■A generic architecture of a publish/subscribe system:
    ■A generic architecture of a publish/subscribe system:
                                                                                                          2
                                                                                                          0
                                                                                                          Event routing
    From “Distributed Event Routing in Publish/Subscribe Communication Systems: a survey” R.Baldoni, L.
    Querzoni, S. Takoma, A. Virgillito midlab tech.rep. 2007, to appear (springer)
*[embedded images: img-026-172.png (1024x768), img-026-173.png (1024x768), img-026-174.png (800x600), img-026-175.png (800x600), img-026-176.png (619x455), img-026-177.png (619x455)]*

## Page 27 — Siena
    Siena
       Antonio Carzaniga, Matthew J. Rutherford, Alexander J. Wolf “A Routing Scheme for
                      Content-Based Networking” INFOCOM 2004

## Page 28 — SIENA   2
    SIENA   2
            2
*[embedded images: img-028-178.png (1024x768), img-028-179.png (1024x768), img-028-180.png (800x600), img-028-181.png (800x600), img-028-182.png (619x455), img-028-183.png (619x455)]*

## Page 29 — ■Each node has a service interface consisting of two operations:
    ■Each node has a service interface consisting of two operations:
        ■send_message(m)
        ■set_predicate(p)
                                                                         2
    ■A predicate is a disjunction of conjunctions of constraints of
      individual attributes.
                                                                         3
    ■A content-based network can be seen as a dynamically-
      configurable broadcast network, where each message is treated as
      a broadcast message whose broadcast tree is dynamically pruned
      using content-based addresses.
                                                                         SIENA
*[embedded images: img-029-184.png (1024x768), img-029-185.png (1024x768), img-029-186.png (800x600), img-029-187.png (800x600)]*

## Page 30 — ■Combined Broadcast and Content-Based (CBCB) routing scheme.
    ■Combined Broadcast and Content-Based (CBCB) routing scheme.
       ■Content-based layer: “prunes” broadcast forwarding paths
       ■Broadcast layer: diffuses messages in the network
                                                                                        2
       ■Overlay point-to-point network: manages connections                             4
                                                                   x>30
                    x=22
                                                                     x=167
                                                                   x<18 AND x>10
                                                                     x=30 OR x>200
                 x>40
                                                                                 x=30
          x>10
                                                                             x<>30
                                                                                        SIENA
                                         x<5
*[embedded images: img-030-188.png (1024x768), img-030-189.png (1024x768), img-030-190.png (800x600), img-030-191.png (800x600), img-030-192.png (493x319), img-030-193.png (493x319), img-030-194.png (340x263), img-030-195.png (340x263), img-030-196.png (340x263), img-030-197.png (340x263)]*

## Page 31 — ■The broadcast layer:
    ■The broadcast layer:
        ■A broadcast function B : N x I → I* is available at each router. Given a
          source node s and an input interface i, it returns a set of output interfaces.
                                                                                           2
        ■The broadcast function defines a broadcast tree routed at each source
          node.
        ■The broadcast function satisfies the all-pairs path symmetry property: for
                                                                                           5
          each pair of nodes x and y, the broadcast function defines two broadcast
          trees Tx and Ty, rooted at nodes x and y respectively, such that the path
          x⇝y in Tx is congruent to the reverse of the path y⇝x in Ty.
                                                                                           SIENA
*[embedded images: img-031-198.png (1024x768), img-031-199.png (1024x768), img-031-200.png (800x600), img-031-201.png (800x600)]*

## Page 32 — ■Example:
    ■Example:
                2
                6
                SIENA
*[embedded images: img-032-202.png (1024x768), img-032-203.png (1024x768), img-032-204.png (800x600), img-032-205.png (800x600), img-032-206.png (635x381), img-032-207.png (635x381)]*

## Page 33 — ■Example:
    ■Example:
                2
                6
                SIENA
*[embedded images: img-033-208.png (1024x768), img-033-209.png (1024x768), img-033-210.png (800x600), img-033-211.png (800x600), img-033-212.png (635x381), img-033-213.png (635x381)]*

## Page 34 — ■The content-based layer:
    ■The content-based layer:
       ■Maintains forwarding state in the form of a content-based forwarding table.
         The table, for each node, associates a content-based address to each
                                                                                      2
         interface.
                                                                                      7
                                                                                      SIENA
*[embedded images: img-034-214.png (1024x768), img-034-215.png (1024x768), img-034-216.png (800x600), img-034-217.png (800x600), img-034-218.png (635x381), img-034-219.png (635x381)]*

## Page 35 — ■The message forwarding mechanism:
    ■The message forwarding mechanism:
       ■The content-based forwarding table is used by a forwarding function Fc
         that, given a message m, selects the subset of interfaces associated with
                                                                                     2
         predicates matching m.
       ■The result of Fc is then combined with the broadcast function B,
         computed for the original source of m.
                                                                                     8
       ■A message is therefore forwarded along the set of interfaces returned by
         the following formula:
               ■(B(source(m), incoming_if(m)) ∪ {I0}) ∩ Fc(m)
                                                                                     SIENA
*[embedded images: img-035-220.png (1024x768), img-035-221.png (1024x768), img-035-222.png (800x600), img-035-223.png (800x600)]*

## Page 36 — ■Example:
    ■Example:
                2
                9
                SIENA
*[embedded images: img-036-224.png (1024x768), img-036-225.png (1024x768), img-036-226.png (800x600), img-036-227.png (800x600), img-036-228.png (635x381), img-036-229.png (635x381)]*

## Page 37 — ■Forwarding tables maintenance:
    ■Forwarding tables maintenance:
        ■Push mechanism based on receiver advertisements.
        ■Pull mechanism based on sender requests and update replies.
                                                                                            3
    ■Receiver advertisements:
        ■are issued by nodes periodically and/or when the node changes its local
                                                                                            0
          content-based address p0.
        ■Content-based RA ingress filtering: a router receiving through interface i an RA
          issued by node r and carrying content-based address pRA first verifies
          whether or not the content-based address pi associated with interface i
          covers pRA. If pi covers pRA, then the router simply drops the RA.
        ■Broadcast RA propagation: if pi does not cover pRA, then the router computes
          the set of next-hop links on the broadcast tree rooted in r (i.e., B(r, i)) and
          forwards the RA along those links.
        ■Routing table update: if pi does not cover pRA, then the router also updates its
          routing table, adding pRA to pi, computing pi ← pi ∨ pRA.
                                                                                            SIENA
*[embedded images: img-037-230.png (1024x768), img-037-231.png (1024x768), img-037-232.png (800x600), img-037-233.png (800x600)]*

## Page 38 — ■Example: Broker 6 issues subscription s1
    ■Example: Broker 6 issues subscription s1
                                                               3
       i
       3
           pred
            s1
                                                    i
                                                    4
                                                        pred
                                                         s1
                                                               1
                                         i   pred
                                     6        s1
                               i   pred
                               4    s1
       i   pred
       3    s1
                                                               SIENA
*[embedded images: img-038-234.png (1024x768), img-038-235.png (1024x768), img-038-236.png (800x600), img-038-237.png (800x600), img-038-238.png (635x381), img-038-239.png (635x381)]*

## Page 39 — ■Example: Broker 2 issues subscription s2≺s1
    ■Example: Broker 2 issues subscription s2≺s1
                                                                    3
       i
       3
           pred
            s1
                                     i    pred
                                                         i
                                                         4
                                                             pred
                                                              s1
                                                                    2
       2    s2
                                     6     s1
                                     2     s2
                               i   pred
                              4     s1
       i   pred                                          i   pred
       3    s1                                           4    s2
                                                   S1
                                                    S2
                                                                    SIENA
*[embedded images: img-039-240.png (635x381), img-039-241.png (635x381), img-039-242.png (1024x768), img-039-243.png (1024x768), img-039-244.png (800x600), img-039-245.png (800x600), img-039-246.png (85x86), img-039-247.png (85x86)]*

## Page 40 — ■Notice that, because of the ingress filtering rule, the RA protocol
    ■Notice that, because of the ingress filtering rule, the RA protocol
    can only widen the selection of the content-based addresses stored
    in routing tables. In the long run, this may cause an “inflation” of
                                                                           3
    those content-based addresses.
    ■Example: Broker 6 substitute its predicate with s3≺s1                 3
                                      i    pred
                                     6      s1
                                     2      s2
                                i   pred
                               4     s1                           s3
                                                             s1
                                                                           SIENA
*[embedded images: img-040-248.png (1024x768), img-040-249.png (1024x768), img-040-250.png (800x600), img-040-251.png (800x600), img-040-252.png (635x381), img-040-253.png (635x381)]*

## Page 41 — ■Sender Requests and Update Replies:
    ■Sender Requests and Update Replies:
    ■A router uses sender requests (SRs) to pull content-based addresses from all receivers
       in order to update its routing table.
                                                                                                    3
    ■The results of an SR come back to the issuer of the SR through update replies (URs).
    ■The SR/UR protocol is designed to complement the RA protocol. Specifically, it is
       intended to balance the effect of the address inflation caused by RAs, and also to
                                                                                                    4
       compensate for possible losses in the propagation of RAs.
    ■An SR issued by n is broadcast to all routers, following the broadcast paths defined at
       each router by the broadcast function B(n, . ).
    ■A leaf router in the broadcast tree immediately replies with a UR containing its
       content-based address p0.
    ■A non-leaf router assembles its UR by combining its own content-based address p0 with
       those of the URs received from downstream routers, and then sends its URs upstream.
    ■The issuer of the SR processes incoming URs by updating its routing table. In particular,
       an issuer receiving a UR carrying predicate pUR from interface i updates its routing table
       entry for interface i with pi ← pUR.
                                                                                                    SIENA
*[embedded images: img-041-254.png (1024x768), img-041-255.png (1024x768), img-041-256.png (800x600), img-041-257.png (800x600)]*

## Page 42 — ■Example: Broker 5 sends a Sender Request (SR) to refresh its
    ■Example: Broker 5 sends a Sender Request (SR) to refresh its
    forwarding table.                                               3
                                                                    5
                               i   pred
                              4     s1
         i   pred
        3     s1
                                                                    SIENA
*[embedded images: img-042-258.png (1024x768), img-042-259.png (1024x768), img-042-260.png (800x600), img-042-261.png (800x600), img-042-262.png (635x381), img-042-263.png (635x381)]*

## Page 43 — ■Example: Update Replies (URs) are collected on the paths toward
    ■Example: Update Replies (URs) are collected on the paths toward
    broker 5.                                                          3
                                                                       6
                                                          [s2]
                      []                    [s2 ⋁ s3]
                           [s2 ⋁ s3]
                                       i    pred
                                                          [s3]
                                       4   s2 ⋁ s3
        i    pred
       3    s2 ⋁ s3
                                                                       SIENA
                                             Exercise on Siena…..
*[embedded images: img-043-264.png (1024x768), img-043-265.png (1024x768), img-043-266.png (800x600), img-043-267.png (800x600), img-043-268.png (635x381), img-043-269.png (635x381)]*

## Page 44 — ■Exercise: consider the following system:
    ■Exercise: consider the following system:
                                                                           3
                                                                           7
    ■The event space is represented by a single numerical attribute x
      which can assume real values. Subscriptions can be expressed using
      the operators <=>.
                                                                           SIENA
*[embedded images: img-044-270.png (1024x768), img-044-271.png (1024x768), img-044-272.png (800x600), img-044-273.png (800x600), img-044-274.png (500x340), img-044-275.png (500x340)]*

## Page 45 — ■Subscribers issued the following subscriptions.
    ■Subscribers issued the following subscriptions.
                      Subscriber        Subscription                      3
                          A
                          B
                          C
                                           x>23
                                       x<0 OR x>90
                                           x<40
                                                                          8
                          D           x>25 AND x<60
                          E            x>5 AND x<18
                          F            x>5 AND x<10
                          G           x>15 AND x<20
                          H                x<12
                          I                x>50
    ■Firstly define a spanning tree associated to the broker associated
      with publisher P. Then, for every broker compute the content-
      based forwarding table associated to this spanning tree. Finally
      compute the path followed by event x=16 through the ENS.
                                                                          SIENA
*[embedded images: img-045-276.png (1024x768), img-045-277.png (1024x768), img-045-278.png (800x600), img-045-279.png (800x600)]*

## Page 46 — ■1: define a spanning tree associated to broker 1
    ■1: define a spanning tree associated to broker 1
    ■Every tree including all the brokers is ok.        3
                                                        9
                                                        SIENA
*[embedded images: img-046-280.png (1024x768), img-046-281.png (1024x768), img-046-282.png (800x600), img-046-283.png (800x600), img-046-284.png (500x340), img-046-285.png (500x340)]*

## Page 47 — ■The content of subscription tables is computed starting from each subscriber and
    ■The content of subscription tables is computed starting from each subscriber and
      “climbing the tree” toward the root (broker 1).
                           Broker Interface                 Content-based address
                                                                                                 4
                             1
                             1
                             2
                             3
                                      2
                                      3
                                      7
                                      4
                                                                    x>50
                                              x>23 OR (x<0 OR x>90) OR x<40 OR (x>25 AND x<60)
                                                                    x>50
                                                           x>23 OR (x<0 OR x>90)
                                                                                                 0
                             3        8                   x<40 OR (x>25 AND x<60)
                             4        5                    x>23 OR (x<0 OR x>90)
                             5        6                    x>23 OR (x<0 OR x>90)
                             8       10                   x<12 OR (x>15 AND x<20)
                             8       11                        x>5 AND x<10
                             8       12          x<40 OR (x>5 AND x<18) OR (x>25 AND x<60)
                             10       9                   x<12 OR (x>15 AND x<20)
                             11      13                        x>5 AND x<10
                             12      14              (x>5 AND x<18) OR (x>25 AND x<60)
                             14      15              (x>5 AND x<18) OR (x>25 AND x<60)
    ■We are referring to a run-time status where we can assume that, independently
      from the order used to issue subscriptions, the tables’ content is perfect.
                                                                                                 SIENA
*[embedded images: img-047-286.png (1024x768), img-047-287.png (1024x768), img-047-288.png (800x600), img-047-289.png (800x600)]*

## Page 48 — ■Routing event x=16. Notified subscribers: C, E, G.
    ■Routing event x=16. Notified subscribers: C, E, G.
    ■The table reports which content-based addresses are satisfied by
      the event (in blue).
                                                                                    4
              Broker Interface
                1        2
                                               Content-based address
                                                       x>50
                                                                                    1
                1        3       x>23 OR (x<0 OR x>90) OR x<40 OR (x>25 AND x<60)
                2        7                             x>50
                3        4                    x>23 OR (x<0 OR x>90)
                3        8                   x<40 OR (x>25 AND x<60)
                4        5                    x>23 OR (x<0 OR x>90)
                5        6                    x>23 OR (x<0 OR x>90)
                8       10                   x<12 OR (x>15 AND x<20)
                8       11                        x>5 AND x<10
                8       12          x<40 OR (x>5 AND x<18) OR (x>25 AND x<60)
               10        9                   x<12 OR (x>15 AND x<20)
               11       13                        x>5 AND x<10
               12       14              (x>5 AND x<18) OR (x>25 AND x<60)
                                                                                    SIENA
               14       15              (x>5 AND x<18) OR (x>25 AND x<60)
*[embedded images: img-048-290.png (1024x768), img-048-291.png (1024x768), img-048-292.png (800x600), img-048-293.png (800x600)]*

## Page 49 — ■On the graph:
    ■On the graph:
                     4
                     2
                     SIENA
*[embedded images: img-049-294.png (1024x768), img-049-295.png (1024x768), img-049-296.png (800x600), img-049-297.png (800x600), img-049-298.png (502x340), img-049-299.png (502x340)]*
