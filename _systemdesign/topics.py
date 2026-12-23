"""System design topics, one page each. Edit here, then: python3 _systemdesign/build.py

Each topic: slug, title, summary (one line), group, body (small Markdown: ## headings, lists, | tables |, `code`).
Every page follows one shape: the idea, how it works, the trade-offs, when to use it, check yourself.
"""

TOPICS = [
    dict(slug="how-to-approach", group="Start here", title="How to approach any system design problem",
         summary="A seven-step routine that turns a vague prompt into a design you can defend.",
         body="""
## The idea

A system design question is never "draw the right boxes". It is "show me how you decide". The same seven steps work for an interview, a design review and a real project. Spend the first third of your time on steps 1 to 3. Most bad designs come from solving the wrong problem well.

## The seven steps

1. **Clarify requirements.** What must the system do (functional)? How well must it do it (latency, availability, consistency, durability)? What is out of scope? Write both lists down.
2. **Estimate the scale.** Users, requests per second, data per day, read to write ratio. Rough numbers are enough. See [back-of-the-envelope estimation](/system-design/estimation/).
3. **Sketch the API.** The three to six calls a client makes. This fixes what the system is for.
4. **Design the data.** What are the entities, how are they keyed, how are they read? Pick the store from the access pattern, not from habit.
5. **Draw the simple version.** Client, load balancer, stateless service, database. Make it work for one user first.
6. **Go deep where it hurts.** Pick the two or three hardest parts (the hot key, the fan-out, the slow join) and solve them properly.
7. **Name the bottlenecks and failures.** What breaks first at ten times the load? What happens when a node, a zone or a dependency dies?

## What good looks like

| Habit | Why it helps |
|---|---|
| Ask before drawing | Different requirements give very different designs |
| Say the trade-off aloud | Every choice gives something up; naming it shows you know |
| Start simple, then scale | Complexity should be earned by a number, not added by default |
| Use numbers | "A lot of traffic" is not a design input; 5,000 requests per second is |
| Cover failure | Production is mostly the unhappy path |

## Check yourself

- Which requirement would most change your design if it flipped (for example strong consistency instead of eventual)?
- What is the first number you would estimate, and why?
- Where in your sketch is the single point of failure?
"""),

    dict(slug="estimation", group="Start here", title="Back-of-the-envelope estimation",
         summary="Powers of two, latency numbers and the quick arithmetic that sizes a system.",
         body="""
## The idea

Before choosing technology, find the order of magnitude. Is this 100 requests per second or 100,000? One server or a hundred? One terabyte or one petabyte? You only need the right power of ten.

## Numbers worth remembering

| Quantity | Rough value |
|---|---|
| Seconds in a day | about 86,400, round to 100,000 |
| 1 million requests per day | about 12 per second |
| 1 billion requests per day | about 12,000 per second |
| Memory read | about 100 nanoseconds |
| SSD random read | about 100 microseconds |
| Same-datacentre round trip | about 0.5 milliseconds |
| Cross-continent round trip | about 150 milliseconds |
| A character of text | 1 byte (ASCII) to 4 bytes (UTF-8 worst case) |

The ratios matter more than the exact values: memory is about a thousand times faster than SSD, and SSD is about a hundred times faster than a cross-continent call.

## A worked example

A photo app has 10 million daily users. Each uploads 2 photos of 2 MB a day, and views 50 photos.

- Writes: 20 million photos a day is about 230 per second, 460 MB per second of uploads.
- Storage: 20 million times 2 MB is 40 TB a day, about 15 PB a year before replication. Replicate three times and you need about 45 PB. That tells you object storage, not a database.
- Reads: 500 million views a day is about 5,800 per second. Reads outnumber writes 25 to 1, so a CDN and caching carry the design.

## Rules of thumb

- Peak traffic is often 2 to 5 times the average. Size for the peak.
- Round aggressively. Say "about 10 thousand", not 11,574.
- Always state your assumptions so a reviewer can change one and recompute.

## Check yourself

- How many requests per second is 300 million a day?
- Why does a read to write ratio of 100 to 1 point to caching and replicas?
"""),

    dict(slug="scalability", group="Building blocks", title="Scalability: scale up, scale out, stay stateless",
         summary="How a system grows from one machine to many, and why statelessness is the key.",
         body="""
## The idea

Scalability means the system keeps working acceptably as load grows, and that adding resources buys more capacity. There are two ways to add resources.

| | Scale up (vertical) | Scale out (horizontal) |
|---|---|---|
| What | A bigger machine | More machines |
| Good | Simple, no code change | No hard ceiling, tolerates failure |
| Bad | Ceiling, single point of failure, price rises steeply | Needs a load balancer, shared state is hard |
| Use for | Early stage, databases | Web and application tiers |

## Stateless services

A stateless service keeps nothing about a user between requests. Any copy can answer any request, so you can add or remove copies freely. Put state somewhere shared instead: a database, a cache, or a signed token the client carries (such as a JWT).

## How a system usually grows

1. One server runs the app and the database.
2. Split the database onto its own machine.
3. Add a load balancer and several app servers.
4. Add a cache in front of the database and a CDN for static files.
5. Add read replicas, then move slow work to [queues](/system-design/queues/).
6. Finally, [shard](/system-design/replication-sharding/) the data and split services by domain.

Each step solves a measured bottleneck. Do not skip ahead.

## Trade-offs

More machines means more failure modes, network calls instead of function calls, and harder debugging. Scale when a number says you must.

## Check yourself

- Why is a stateless web tier easy to scale but a database tier not?
- Where does a user's login session live in a stateless design?
"""),

    dict(slug="load-balancing", group="Building blocks", title="Load balancing",
         summary="Spreading requests across servers: algorithms, layers and health checks.",
         body="""
## The idea

A load balancer sits in front of a group of servers and sends each request to one of them. It hides the number of servers from clients, spreads work, and removes dead servers from rotation.

## Algorithms

| Algorithm | How it picks | Good when |
|---|---|---|
| Round robin | Each server in turn | Servers and requests are similar |
| Weighted round robin | Bigger servers get more | Mixed machine sizes |
| Least connections | Server with fewest open requests | Request times vary a lot |
| IP or key hash | Same client goes to same server | You need stickiness or cache locality |
| Power of two choices | Pick two at random, send to the less loaded | Large fleets; cheap and nearly optimal |

## Layers

- **Layer 4** balances by IP and port. Very fast, knows nothing about the request.
- **Layer 7** reads the HTTP request: path, headers, cookies. It can route `/api` and `/images` to different pools, terminate TLS and retry.

## Health checks and failure

The balancer probes each server (for example `GET /health` every few seconds) and stops sending to one that fails several checks. The balancer itself must not be a single point of failure: run it as a pair, or use a managed one spread across zones.

## Related ideas

- **Global load balancing** uses DNS or anycast to send users to the nearest region.
- **Sticky sessions** pin a user to one server. Avoid them if you can; they fight [statelessness](/system-design/scalability/).

## Check yourself

- Why is least connections better than round robin when some requests take 10 ms and others 10 s?
- What happens to in-flight requests when a server is removed?
"""),

    dict(slug="caching", group="Building blocks", title="Caching",
         summary="Keeping a copy close to the reader: where to cache, how to update, and when it goes wrong.",
         body="""
## The idea

A cache stores the result of slow or repeated work so the next request is fast. It works because access is skewed: a small share of items gets most of the reads.

## Where caches live

| Place | Example | Notes |
|---|---|---|
| Browser | HTTP cache headers | Free, but you cannot clear it |
| CDN | Static files, images, even API responses | Moves data near the user |
| Application | Redis, Memcached | The workhorse; shared by all app servers |
| In process | A local map | Fastest, but each server has its own copy |
| Database | Buffer pool, query cache | Built in |

## Write strategies

| Strategy | What happens | Risk |
|---|---|---|
| Cache aside | App reads the cache, on a miss reads the database and fills the cache | Stale data until it expires or is deleted |
| Read through | The cache loads from the database itself | Same, but simpler app code |
| Write through | Write to the cache and database together | Slower writes |
| Write back | Write to the cache, flush later | Fastest, but data is lost if the cache dies |

## Eviction

When the cache is full something must go. **LRU** (least recently used) is the usual choice. **LFU** keeps the most frequently used. A **TTL** (time to live) expires entries after a fixed time and bounds staleness.

## Classic problems

- **Stale data.** Delete or update the key on write, and set a TTL as a safety net.
- **Cache stampede.** A hot key expires and thousands of requests hit the database at once. Fix with request coalescing, jittered TTLs or refreshing early.
- **Hot key.** One key overloads one cache node. Replicate it or add a small in-process layer.
- **Cold start.** An empty cache sends everything to the database. Warm it before taking traffic.

> There are only two hard things in computer science: cache invalidation and naming things.

## Check yourself

- What is the cheapest way to bound how stale a cache can be?
- Why does a cache help a read-heavy system but not a write-heavy one?
"""),

    dict(slug="replication-sharding", group="Data", title="Databases: SQL or NoSQL, replication and sharding",
         summary="Choosing a store from the access pattern, then copying and splitting it to scale.",
         body="""
## Choosing a store

| Family | Strength | Weakness | Examples |
|---|---|---|---|
| Relational (SQL) | Joins, transactions, flexible queries | Harder to scale writes across machines | PostgreSQL, MySQL |
| Key-value | Very fast lookup by key, easy to scale | Only lookup by key | DynamoDB, Redis |
| Document | Nested records in one read | Joins are awkward | MongoDB |
| Wide column | Huge write volume, time-ordered data | Query patterns fixed in advance | Cassandra, Bigtable |
| Graph | Relationships and traversals | Narrow use | Neo4j |
| Search | Text search, filters, ranking | Not a source of truth | Elasticsearch |
| Object store | Cheap bulk files | No queries | S3, Blob storage |

Start with a relational database unless the access pattern clearly says otherwise. See also [database families](/learn/fundamentals/database-families/).

## Replication: copies for reads and safety

One **leader** takes writes and ships changes to **followers**, which serve reads and take over if the leader dies.

- **Synchronous** replication waits for the follower: safer, slower.
- **Asynchronous** replication does not wait: faster, but a crash can lose recent writes and followers can lag (a user may not see their own write).
- **Multi-leader and leaderless** designs accept writes in several places, which brings conflict handling.

## Sharding: splitting the data

When one machine cannot hold the data or the writes, split it into **shards** by a key.

| Method | How | Catch |
|---|---|---|
| Range | Keys A to F here, G to M there | Hot ranges (all new orders land on one shard) |
| Hash | Hash the key, mod the shard count | Even spread, but range queries scatter |
| Directory | A lookup table says where each key lives | The table is a dependency |

Pick a key with high cardinality and even traffic. Queries across shards, and transactions across shards, become slow and hard. Resharding is painful, so use [consistent hashing](/system-design/consistent-hashing/) to limit data movement.

## Check yourself

- What breaks if you shard users by country?
- How does replication lag show up to a user, and how would you hide it?
"""),

    dict(slug="consistency-cap", group="Data", title="Consistency, CAP and PACELC",
         summary="What you give up when data lives on more than one machine.",
         body="""
## The idea

When data is copied to several machines, two copies can disagree for a moment. How a system behaves in that moment is its consistency model.

## CAP, said plainly

When a network partition cuts machines off from each other, a system must choose:

- **Consistency (C):** refuse requests that might return stale data, or
- **Availability (A):** keep answering, accepting that answers may be stale.

Partitions happen, so the real choice is C or A *during a partition*. Outside a partition you can have both.

## PACELC: the everyday version

Even with no partition, there is a trade between **latency** and **consistency**: waiting for every replica to agree is slower. PACELC says: if Partition, choose A or C; Else, choose Latency or Consistency.

## Consistency models, strongest to weakest

| Model | Promise |
|---|---|
| Linearizable | Behaves like one copy; every read sees the latest write |
| Sequential | Everyone sees writes in the same order |
| Causal | A reply is never seen before the message it replies to |
| Read your writes | You see your own updates |
| Eventual | Copies converge if writes stop |

## Choosing

- Money, inventory, unique usernames: strong consistency.
- Likes, view counts, feeds: eventual is fine.
- Many systems mix: strong for the order, eventual for the recommendation.

**Quorums** tune this. With N replicas, writing to W and reading from R, you get fresh reads when R + W > N.

## Check yourself

- Is a bank balance better served by CP or AP? Why?
- A user posts a comment and refreshes; it is missing. Which guarantee failed?
"""),

    dict(slug="consistent-hashing", group="Data", title="Consistent hashing and partitioning",
         summary="Spreading keys across nodes so that adding a node moves only a little data.",
         body="""
## The problem

With `hash(key) mod N` the node for a key changes whenever N changes. Add one node to a 10-node cluster and most keys move, which empties your cache or triggers a huge data shuffle.

## The idea

Place both nodes and keys on a ring of hash values. A key belongs to the first node clockwise from it. Add a node and it takes over only the slice between it and its neighbour; roughly 1/N of the keys move. Remove a node and its keys pass to the next one.

## Virtual nodes

A node with one point on the ring may get an uneven slice. Give each physical node many virtual points (100 or more). Load evens out, and a stronger machine can own more points.

## Replication on the ring

To keep copies, store each key on the next several distinct nodes clockwise. Dynamo-style systems and Cassandra work this way.

## Where it is used

| System | Use |
|---|---|
| Distributed caches | Add or lose a cache node without a flood of misses |
| Dynamo, Cassandra, Riak | Place data and replicas |
| Load balancers | Keep a client on the same backend |
| CDNs | Decide which edge holds an object |

## Trade-offs

Simple and cheap to compute, but it does not fix a **hot key** (one very popular key still lands on one node) and does not by itself balance load by traffic.

## Check yourself

- With 10 nodes, roughly what fraction of keys move when an eleventh joins, under mod N and under consistent hashing?
- Why add virtual nodes?
"""),

    dict(slug="queues", group="Building blocks", title="Message queues and streams",
         summary="Decoupling producers from consumers, and the delivery guarantees that matter.",
         body="""
## The idea

A queue lets one part of the system hand work to another without waiting. The producer writes a message and moves on; consumers process it when they can.

## Why use one

- **Absorb spikes.** A burst of work queues up instead of crashing the service.
- **Decouple.** Producer and consumer can be deployed, scaled and fail separately.
- **Retry safely.** A failed message goes back for another attempt.
- **Fan out.** One event can feed many consumers.

## Queue or log

| | Queue (SQS, RabbitMQ) | Log (Kafka, Kinesis) |
|---|---|---|
| Message after read | Removed | Kept for a retention period |
| Replay | No | Yes, from any offset |
| Ordering | Often per queue | Per partition |
| Best for | Task distribution | Event streams, many readers, history |

## Delivery guarantees

| Guarantee | Meaning | Reality |
|---|---|---|
| At most once | Never repeated, may be lost | Cheap, rarely wanted |
| At least once | Never lost, may repeat | The usual default |
| Exactly once | Processed once | Built from at-least-once plus [idempotent](/system-design/reliability/) consumers |

So design consumers to tolerate duplicates.

## Things to plan for

- **Dead letter queue** for messages that keep failing.
- **Backpressure:** what happens when consumers fall behind? Alert on queue depth and age.
- **Ordering:** only guaranteed within a partition; choose the partition key (for example the order id) so related events stay together.

For the data side see [data in motion](/learn/data-in-motion/) and [streaming](/learn/streaming/).

## Check yourself

- Why is "exactly once" usually achieved by making the consumer idempotent?
- What would you alert on to catch a stuck consumer?
"""),

    dict(slug="rate-limiting", group="Building blocks", title="Rate limiting",
         summary="Protecting a service from too much traffic: algorithms and where to enforce.",
         body="""
## The idea

A rate limiter caps how many requests a client may make in a period. It protects against abuse, runaway clients and your own bugs, and keeps one tenant from starving the others.

## Algorithms

| Algorithm | How | Notes |
|---|---|---|
| Token bucket | A bucket refills at a steady rate; each request takes a token | Allows short bursts; the most common |
| Leaky bucket | Requests drain at a fixed rate | Smooths traffic |
| Fixed window | Count per minute, reset on the minute | Simple, but allows a double burst at the boundary |
| Sliding window | Count over the last 60 seconds | Accurate, costs more memory |

## Where to enforce

At the edge (API gateway or CDN) for crude limits, and inside the service for fine-grained ones (per user, per API key, per endpoint). Key the limit on the user or key, not only the IP address, which many people share.

## Doing it across many servers

Keep counters in a shared fast store such as Redis, and update them atomically (a small script or an atomic increment with expiry). Accept a little inaccuracy: syncing every request is costly, so some systems allow each server a share of the budget.

## Responding well

Return HTTP 429 with a `Retry-After` header. Tell clients which limit they hit. Well-behaved clients back off with [jittered retries](/system-design/reliability/).

## Check yourself

- Why does a fixed window allow twice the limit at a boundary?
- Fail open or closed if the limiter's store is down?
"""),

    dict(slug="reliability", group="Building blocks", title="Reliability: timeouts, retries, circuit breakers, idempotency",
         summary="Making a system survive the failures that will certainly happen.",
         body="""
## The idea

In a distributed system something is always failing. Reliability is the set of habits that stop a small failure becoming an outage.

## The toolkit

| Tool | What it does | Watch out for |
|---|---|---|
| Timeout | Gives up on a slow call | Every network call needs one; no timeout means threads pile up |
| Retry with backoff and jitter | Tries again after a growing, randomised pause | Retries multiply load; cap them |
| Circuit breaker | Stops calling a failing dependency for a while | Needs a sensible fallback |
| Bulkhead | Separate resource pools per dependency | One slow service cannot use every thread |
| Idempotency key | A repeat of the same request has the same effect | Store the key and result |
| Graceful degradation | Serve a simpler answer (cached, default) | Decide in advance what to drop |
| Load shedding | Reject excess work early | Protects the core path |

## Idempotency, the quiet hero

A retry is only safe if repeating the request does no extra harm. Charge a card twice and the customer is angry. Send the client's unique request id with the call; the server records it and returns the first result for any repeat.

## Measuring it

- **Availability** is the share of time the service works. 99.9% allows about 8.8 hours of downtime a year; 99.99% about 53 minutes.
- Set an **SLO** (the target), measure an **SLI** (the real number), and keep an **error budget**: the allowed failure that lets you ship changes. See [Site Reliability Engineering](/system-design/books/sre/).
- **Redundancy** removes single points of failure: multiple instances, zones and, for the critical, regions.

## Check yourself

- Why add random jitter to retry delays?
- If service A calls B with three retries and B calls C with three retries, how many calls can C see for one user request?
"""),

    dict(slug="api-and-services", group="Building blocks", title="APIs, microservices and monoliths",
         summary="How to draw service boundaries, and when a single deployable is the better answer.",
         body="""
## API styles

| Style | Good for | Notes |
|---|---|---|
| REST over HTTP | Public and simple CRUD APIs | Cacheable, easy to debug |
| gRPC | Internal service to service | Fast, typed, streaming |
| GraphQL | Clients that need to shape their own response | Harder to cache and to limit cost |
| Events and webhooks | Telling others that something happened | Pair with [queues](/system-design/queues/) |

Good API habits: version from the start, paginate lists, make writes idempotent, return clear errors, and never break existing clients.

## Monolith or microservices

| | Monolith | Microservices |
|---|---|---|
| Deploy | One unit | Many small units |
| Team scale | Fine for small teams | Lets many teams move independently |
| Complexity | In the code | In the network, data and operations |
| Data | One database, easy transactions | Each service owns its data; [consistency](/system-design/consistency-cap/) gets hard |
| Failure | All or nothing | Partial failures everywhere |

Start with a well-organised monolith (a "modular monolith"). Split a service out when a team, a scaling need or a release cadence truly differs. Splitting too early gives you the cost of distribution with none of the benefit.

## Drawing boundaries

Split along business capabilities (orders, payments, catalogue), not technical layers. A service should own its data, expose a small API and change for one reason. If two services always change together, they are one service.

## Sagas instead of distributed transactions

A business step that spans services (book flight, hotel, car) becomes a chain of local transactions, each with a compensating action to undo it if a later step fails.

## Check yourself

- What is the sign that you split too early?
- Why should two services not share a database?
"""),

    dict(slug="url-shortener", group="Worked designs", title="Worked design: a URL shortener",
         summary="The classic first design, end to end, using the seven-step routine.",
         body="""
## Requirements

- Create a short link for a long URL; visiting it redirects.
- Links last for years; custom aliases optional.
- Very read-heavy. Redirects must be fast (under about 50 ms) and highly available.

## Estimates

100 million new links a month is about 40 writes per second. With a 100 to 1 read ratio that is about 4,000 redirects per second, peaking at maybe 20,000. Five years of links is about 6 billion records at roughly 500 bytes each: about 3 TB. That fits comfortably in a sharded store and the hot set fits in cache.

## API

- `POST /links` with `{url, alias?}` returns `{short}`
- `GET /{short}` returns HTTP 301 or 302 to the long URL

Use 302 if you want every click to reach you for analytics; 301 lets browsers cache and skip you.

## Making the short code

| Approach | Idea | Catch |
|---|---|---|
| Hash and truncate | Hash the URL, take 7 characters | Collisions; need a check and retry |
| Counter, base 62 | Encode an incrementing id (a-z, A-Z, 0-9) | Guessable; needs a distributed id source |
| Pre-generated keys | A service hands out unused random keys | Extra component, but fast and collision free |

Seven base-62 characters give 62^7, about 3.5 trillion codes, plenty.

## Architecture

1. Client to a [load balancer](/system-design/load-balancing/) to stateless app servers.
2. Reads go to a [cache](/system-design/caching/) first (Redis, keyed by short code); a miss reads the store and fills the cache.
3. The store is a key-value or wide-column database keyed by short code, [sharded](/system-design/replication-sharding/) by that key. Reads dominate, so add replicas.
4. A CDN or edge can serve the hottest redirects.
5. Click analytics go through a [queue](/system-design/queues/) to a separate pipeline so redirects stay fast.

## Failure and extras

Expire links with a TTL and a cleanup job. Rate-limit creation. Scan for malware links. Consider what happens when the key service is down (pre-fetch batches of keys per app server).

## Check yourself

- Why use a queue for click counts?
- What is the trade-off between 301 and 302?
"""),

    dict(slug="news-feed", group="Worked designs", title="Worked design: a news feed",
         summary="Fan-out on write versus on read, and why real systems mix both.",
         body="""
## Requirements

Users post; they see a feed of posts from people they follow, newest and most relevant first. Feeds must load fast. Some users have millions of followers.

## The core question: when do you build the feed?

| | Fan-out on write (push) | Fan-out on read (pull) |
|---|---|---|
| When a post is made | Copy its id into every follower's feed list | Store it once |
| When a feed is read | Read one precomputed list: very fast | Fetch recent posts from everyone followed, merge, sort |
| Cost | Heavy writes; a celebrity post means millions of writes | Heavy reads; slow feed |
| Fits | Most users | Users with huge follower counts |

## The hybrid answer

Push for normal accounts. For celebrities, do not push; at read time merge the precomputed feed with the celebrity's recent posts. This caps write amplification and keeps reads quick.

## Architecture

1. **Post service** stores the post (sharded by author) and writes an event to a [queue](/system-design/queues/).
2. **Fan-out workers** read the event, look up followers, and push the post id onto each follower's feed list in a [cache](/system-design/caching/) such as Redis (a capped list of the latest few hundred ids).
3. **Feed service** reads the list, fetches post bodies in a batch (cached), adds the celebrity posts, ranks, and returns a page.
4. **Social graph store** holds who follows whom.
5. Media goes to object storage behind a CDN.

## Details that matter

- Store ids in feeds, not whole posts, so edits and deletes apply once.
- Paginate with a cursor (the last post id), not an offset.
- Ranking can start as "newest first" and later become a model.
- Accept [eventual consistency](/system-design/consistency-cap/): a new post may take a few seconds to reach followers.

## Check yourself

- Why is a celebrity post a problem for fan-out on write?
- Why store post ids rather than post contents in each feed?
"""),
]
