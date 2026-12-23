# Principles and thinking: raw notes

The owner dictates ideas one message at a time. Each is captured here, numbered, untouched.
When the owner says they are done: group them, then build one page per group in principles.py with a picture per principle.

Started 2026-12-23. Page already built: why-it-matters.

## Captured
1. DRY, YAGNI, KISS,
2. Limit Blast Radius , Loosely Coupled
3. Best Practices as code
4. Less Verbose
5. Separation of Concerns
6. How do we achieve a maintainable software
7. SOLID
8. Inversion of Control
9. Abstraction
10. How do we achieve Simple Design, how do we avoid making a software Complex, generally with time how software starts becoming complex and how to avoid it
11. What is the tax of making a complex software system
12. What is Monolith vs Microservices
13. what is Data Mesh

### Suggested by Claude, accepted by the owner ("add all of them")
14. Single Responsibility, Law of Demeter, composition over inheritance
15. Cohesion (the other half of coupling)
16. Make it work, make it right, make it fast (don't optimize early)
17. Reversible vs irreversible decisions (one-way doors)
18. Technical debt (the tax in #11, with interest)
19. Conway's Law
20. Strangler fig (leaving a monolith/legacy gradually; goes with #12)
21. Fail fast, graceful degradation, bulkheads
22. Idempotency, retries and timeouts (already a building-blocks page: link, don't duplicate)
23. Design for failure (assume every dependency will break)
24. Observability
25. Everything as code (infrastructure, config, policy, tests; goes with #3)
26. Automate the boring and risky steps (CI/CD, small releases, feature flags)
27. Least privilege and secure by default
28. Data as a product, data contracts, one source of truth
29. Schema evolution and backward compatibility
30. Centralized vs federated ownership (the real Data Mesh question; goes with #13)
31. Trade-offs, not best answers
32. First principles, 80/20, Chesterton's fence (link to Thinking frameworks)
33. Boring technology

### Owner's questions (not principles; shape the build)
34. If you need to teach system design zero to hero, what will you do?
35. Can we create a simulation that helps?
36. Testing-related thinking

### More testing thinking (owner: "everyone miss that")
37. Regression (testing)
38. A/B (testing)
39. Cross Cutting (concerns)
40. Performance
41. Cost

### Worked designs to add (owner asked; Claude recommended all five)
42. Worked designs, all titled as a "My..." series (owner: "Say MyYoutube, MyUber"): MyYoutube, MyUber, MyClaudeCode, MyKnowledgeGraph, MyKafka. Same page shape as existing worked designs. The content stays a general design (a small coding agent, a knowledge graph over code and data); no private plans or client names. Link to existing queues, key-value store, agent-harness pages instead of repeating.
43. TWO designs (owner asked "are they one"; Claude recommended two):
    - MyLLMServer: serving a model as a system: request queue, batching, KV cache, GPU scheduling, streaming, autoscaling, cost per token. Build first.
    - MyLLM: making a model: data collection and cleaning, tokenizer, training loop, checkpoints, evaluation, fine-tuning. Build after.
    Both general designs; link to the LLM and agent pages.
44. MyAnthropic SECTION (owner: "add MyAnthropic section, and if someone needs to do exactly what Anthropic is doing, what all things are required"). Several pages, not one. Shape: (a) the map, one picture of 13 layers: money, compute, data, research talent, training platform, alignment and safety, evaluation, inference platform, products, distribution, trust and compliance, policy and legal, company; (b) one page per layer group (compute and data; training; safety and evals; serving; products; trust and policy); (c) "what a small team can do today": serve an open model, build API + agent on top, evaluate carefully; (d) each box links to the My... design that teaches it. Products named from public info only: model family, API and console, chat app, coding agent, agent SDK and tool protocol, enterprise, cloud distribution. Build order advice: MyLLMServer, API + console, chat app, coding agent, evals, MyLLM last. Be honest on the page: layers 1-4 and 10-13 are money, people and policy, which a system-design site can describe but not give a build recipe for. No claims about any company's internals; public information only.
