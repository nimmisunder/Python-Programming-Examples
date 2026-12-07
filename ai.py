This Kit provides 200+ questions with 6 modules
AI System Design Interview Q&A — Volume 1: Foundations

Q1. You've been asked to add an AI feature to an existing product, but the PM only says "make it smarter." Walk through every clarifying question you would ask before writing a single line of design.
"Make it smarter" is a product wish, not a requirement. Before designing anything, I need to convert that wish into a concrete problem statement with measurable outcomes. Here's exactly how I'd do that.
Questions about the problem:
What specific user behavior or pain point is driving this request? What are users currently doing that they shouldn't have to do manually?
What does "smarter" mean in this context? Faster responses? More accurate results? Personalized recommendations? These are completely different systems.
How are users currently solving this problem? Are they working around a limitation, or is this net-new capability?
Questions about users and usage:
Who are the primary users? Are they technical or non-technical? Internal employees or external customers?
How often will they interact with this feature? Real-time queries, daily batch, or event-triggered?
What does a successful interaction look like from the user's perspective? Can you show me an example of a "good" output?
Questions about data:
What data does the system have access to? Is it structured, unstructured, real-time, or historical?
Is the data clean and labeled, or is that part of the work?
Are there privacy or regulatory constraints on what data can be used?
Questions about quality and constraints:
How do we measure success? Is there a baseline we're trying to beat?
What's acceptable latency for this feature? Is it user-facing and real-time, or can it be async?
What's the error tolerance? If the model is wrong 5% of the time, is that acceptable or catastrophic?
Questions about scale and timeline:
How many users will use this? How many requests per second at peak?
What's the budget for infrastructure and model inference?
Is this a prototype to validate a hypothesis, or a production system from day one?
Questions about integration:
What existing systems does this need to integrate with?
Are there hard technical constraints, like specific cloud providers or existing databases?
Getting answers to these before writing a single line saves weeks of rework. The biggest design mistakes I've seen all trace back to assumptions made at this stage.

Q2. You're given the goal: "improve user experience using AI." How do you break this down into a concrete, scoped system with measurable outcomes?
"Improve user experience using AI" is a direction, not a specification. My job is to decompose it until it becomes buildable and testable.
Step 1: Identify the friction point
I'd start by finding the specific moment in the user journey where the experience breaks down. Is it that users can't find what they're looking for? Are they getting irrelevant results? Are they doing repetitive work that could be automated? You can't improve user experience in general. You can improve a specific step in a specific workflow.
Step 2: Translate the UX goal into an AI task type
Once I know the friction point, I can classify what kind of AI problem this actually is:
Users can't find relevant content: this is a retrieval or search problem
Users are getting one-size-fits-all responses: this is a personalization problem
Users are doing repetitive data entry: this is an extraction or automation problem
Users can't get quick answers: this is a question-answering problem
The task type determines the system architecture entirely.
Step 3: Define measurable outcomes
For each task type, I'd define at least one leading metric (measures the system's output quality) and one lagging metric (measures actual user impact):
Search improvement: retrieval precision and recall (leading), session success rate or time-to-answer (lagging)
Personalization: recommendation click-through rate (leading), session depth or return visit rate (lagging)
Automation: task completion rate (leading), time saved per user per week (lagging)
Step 4: Define what "done" looks like
Set a specific target: "reduce average time-to-answer from 3 minutes to under 45 seconds" or "increase successful search sessions from 60% to 80%." A target without a number isn't a target.
Step 5: Scope the MVP
Define the narrowest version of this that delivers measurable value. Pick one user type, one workflow, one data source. Get a number. Expand from there.

Q3. A traditional backend engineer joins your AI team. What are the three biggest mindset shifts they need to make?
Backend engineers are excellent at building reliable, deterministic systems. AI systems are fundamentally different in ways that can be jarring if you're not prepared for them.
Shift 1: From determinism to probabilistic thinking
In traditional backend systems, given the same input, you always get the same output. A function is either correct or it has a bug. In AI systems, the same input produces different outputs across runs, and "correct" is a distribution, not a binary. Quality is measured statistically, not absolutely.
This means you stop thinking about testing as "does this pass or fail" and start thinking about "what fraction of the time does this produce acceptable output." Your success threshold is a rate, not a boolean.
Shift 2: From code correctness to data quality as the primary concern
Backend engineers are trained to find bugs in code. In AI systems, the code is often fine. The problem is the data: biased training data, stale retrieval data, misrepresentative evaluation data. You can write perfect application logic and still build a broken system because the data it relies on is wrong.
This means investing heavily in data pipelines, data validation, and evaluation datasets, things that feel like "not real engineering" to someone from a traditional background but are where the actual quality work happens.
Shift 3: From binary pass/fail to graceful degradation as the design goal
In traditional systems, if something is wrong you fix it. There's usually a definitive right answer. In AI systems, you design for the fact that the model will sometimes be wrong, uncertain, or unreliable. The system needs to handle those cases gracefully: express uncertainty, fall back to simpler logic, escalate to a human.
This is a design philosophy shift. You're not building a system that's always right. You're building a system that fails safely and recovers intelligently.

Q4. Your AI system produces slightly different outputs for the same input on every run. How does this non-determinism affect the downstream components that depend on it?
Non-determinism isn't a bug you can fix. It's a property of the system you have to design around. The question is what assumptions your downstream components are making that this property violates.
Components that break without careful handling:
Caching layers: Traditional caches assume the same input always produces the same output. If you cache LLM responses, you're making a bet that the cached response is acceptable every time that cache key is hit. Sometimes that's fine. Sometimes the response quality variance matters and you shouldn't cache at all, or you should cache with shorter TTLs.
Deterministic testing: Test suites that assert exact output values will fail constantly in AI systems. You need to shift to semantic assertions ("the response mentions the customer's name") or use a separate evaluator model to check whether the output meets quality criteria, rather than checking for exact string matches.
Downstream systems that take action on output: If an AI system routes a customer to a specific support queue and the routing decision varies run-to-run, the downstream queue management system needs to handle inconsistency. Design these integrations with soft handoffs rather than hard dependencies.
Audit and logging: When you log AI responses for compliance or debugging, the log for the same input at two different times will show different content. This is expected but confusing if your audit trail assumes deterministic system behavior.
Practical design responses:
Set temperature to 0 for any system path that requires determinism (safety checks, structured output parsing, classification decisions)
Log the full context alongside every response so you can understand why a specific output was produced
Design downstream systems to be tolerant of output variance within an acceptable quality range
Use output schema validation to catch structural failures even when content varies

Q5. After a model upgrade, accuracy improves by 15% but p99 latency doubles. Your product serves both a real-time chat interface and a batch reporting pipeline. How do you decide what to prioritize?
This is a classic engineering trade-off where the right answer depends on who is waiting for the response.
The real-time chat interface:
Users are waiting for a response. If p99 latency doubles and that puts you above the threshold where users perceive a lag (generally above 1-2 seconds for conversational interfaces), you have a UX problem that will show up in engagement metrics before it shows up in accuracy metrics. Users don't notice 15% accuracy improvement directly. They immediately notice slowness.
For the chat interface, I'd keep the old model until I can close the latency gap, or I'd investigate whether I can reduce latency through caching common responses, parallel processing, or streaming the output so users see tokens arriving rather than waiting for the full response.
The batch reporting pipeline:
Latency barely matters here. No one is waiting synchronously for a batch job. If the job runs overnight and takes 20% longer due to higher latency per request, that's usually acceptable. The 15% accuracy improvement on the other hand directly affects the quality of the reports, which affects business decisions made from those reports.
For the batch pipeline, I'd upgrade immediately and accept the latency increase.
The general principle:
Route the two use cases to different model versions. This isn't unusual. Serving different model versions to different pipeline types lets you optimize each use case independently. The infrastructure complexity is worth it because the trade-offs are genuinely different.
I'd also immediately start profiling where the latency increase comes from in the new model. Is it the model itself, or is it the context processing, output parsing, or something else I can optimize?

Q6. You're launching an AI-powered feature in 4 weeks. How do you define success metrics before launch, and how do those metrics evolve post-launch?
Metrics defined after launch are justified, not measured. You need them defined before so you know what data to collect from day one and what your baseline is.
Pre-launch metric definition:
Start by asking: what specific user behavior are you trying to change? Success metrics should connect directly to that behavior.
For each metric, define:
What exactly you're measuring (specific, not vague)
How you'll collect the data (instrumentation needed before launch)
What the baseline is (before the feature existed, what was the number?)
What success looks like at 30, 60, and 90 days post-launch
Typical pre-launch metric categories for AI features:
Quality metrics (measures if the AI is good):
Task completion rate: what fraction of AI interactions result in the user getting what they needed without escalating or retrying
User correction rate: how often users modify or reject the AI's output
Engagement metrics (measures if users use it):
Feature adoption rate: what fraction of eligible users try the feature
Feature retention rate: what fraction of users who tried it use it again in the next 7 days
Business metrics (measures if it matters):
Downstream conversion rate change for users of the feature vs. those who didn't use it
Support ticket deflection rate if it's a support-related feature
How metrics evolve post-launch:
In the first two weeks, you're focused on catching failures: are there any catastrophic quality failures, unexpected error rates, or security issues? These are binary checks.
Weeks 3-4, you shift to optimizing leading metrics: task completion rate, correction rate, adoption.
Month 2 and beyond, you add lagging business metrics that take time to accumulate: retention, downstream conversion, revenue impact.
The quality metrics never go away. They become part of ongoing monitoring.

Q7. You're reviewing a junior engineer's system design and notice they've defined requirements as "the model should be accurate and fast." What's wrong with this, and how would you guide them?
"Accurate and fast" is the engineering equivalent of a product manager saying "make it good." It sounds like a requirement but provides no actionable specification.
What's wrong specifically:
"Accurate" is undefined:
Accurate on what data? On all inputs or just common ones?
Measured how? Precision? Recall? F1? Human evaluation?
Accurate compared to what baseline?
Acceptable at what threshold? 80% accuracy? 95%? 99.9%?
"Fast" is equally vague:
Fast for which user? The median user? The 99th percentile?
Fast under what load? 10 concurrent users? 10,000?
Fast at what point in the pipeline? Model inference only? End-to-end including retrieval?
What's the acceptable upper bound? 100ms? 2 seconds? 30 seconds?
How I'd guide them:
I'd ask them to rewrite the requirements by answering three questions for each one:
How will we measure this in production? If you can't describe the instrumentation, the requirement isn't concrete.
What's the specific threshold that defines pass/fail? If there's no number, it's not a requirement.
Under what conditions? Load, data distribution, user type.
The rewritten version might be: "The system must return a response with an F1 score of at least 0.85 on our evaluation set, measured weekly, at p95 latency under 800ms at 500 concurrent users."
That's buildable. That's testable. That's something you can make architectural decisions against.

Q8. Your system must respond in under 150ms end-to-end, including model inference. Walk through how this single constraint shapes every architectural decision.
150ms end-to-end is a very tight budget for any AI system. This single constraint eliminates a large number of common architectural choices before you even start designing.
Budget allocation first:
Break the 150ms into a rough budget per stage. A realistic allocation might be: 10ms for input preprocessing, 20ms for retrieval (if any), 100ms for model inference, 15ms for output postprocessing and formatting, and 5ms for network overhead. If any stage reliably exceeds its budget, the whole system fails the SLA.
What this means for model choice:
Large models (70B+ parameters) are immediately off the table unless you have serious GPU infrastructure and high batch throughput. You're looking at smaller, faster models (7B-13B range) served on high-performance inference infrastructure, or API providers that offer dedicated throughput with latency SLAs. GPT-4 on a shared endpoint is unlikely to reliably hit 100ms inference. A smaller specialized model might.
What this means for retrieval:
Traditional RAG with full vector search adds 50-200ms in typical configurations. At 150ms total budget, you have almost no room for vector search. Options: an in-memory cache for common queries (near-zero latency), pre-computed retrieval results for predictable query patterns, or accepting that retrieval is impossible at this latency target and designing without it.
What this means for the system prompt:
Long system prompts increase inference time because they increase token processing. Keep the system prompt minimal. Pre-tokenize and cache it at the inference layer.
What this means for output processing:
No synchronous output validation using a second model call. If you need output validation, it has to be lightweight (regex, schema validation) or async (validate after delivery and handle failures separately).
What this means for infrastructure:
Co-locate inference and application servers to minimize network round-trips. Consider model quantization or distillation to reduce inference time. Implement aggressive caching at every layer for repeated or similar inputs.
The honest answer:
150ms end-to-end is possible but requires very specific trade-offs: small fast models, no complex retrieval, minimal post-processing. If the PM wants this latency AND high quality AND full RAG AND output validation, something has to give. This constraint is the right conversation to have before writing code.

Q9. Your system has four components: embedding generation, vector retrieval, LLM inference, and response formatting. Under load, one of them will bottleneck first. How do you identify which one before it happens in production?
The component that bottlenecks first is the one with the lowest throughput relative to its demand. You find it through profiling before production and monitoring in production.
Step 1: Measure the latency distribution of each component independently
Instrument each component separately with timing code. Run synthetic load tests that isolate each stage. You're looking for mean latency, p95, p99, and behavior under increasing concurrent load. The component whose p99 degrades earliest as load increases is your likely bottleneck.
Typical rough benchmarks to set expectations:
Embedding generation: 10-50ms per request on GPU, faster with batching, much slower on CPU
Vector retrieval: 20-100ms depending on index size, hardware, and number of results
LLM inference: 100ms-2 seconds depending on model size, hardware, and output length
Response formatting: typically sub-10ms unless it involves complex post-processing
In most systems, LLM inference is the bottleneck by a wide margin. It's compute-intensive, doesn't parallelize easily per-request, and doesn't scale linearly with more instances.
Step 2: Model the system under load before testing
Before running load tests, do a back-of-envelope calculation: if you're targeting 100 RPS and LLM inference takes 500ms, you need 50 concurrent inference slots just to keep up. If your GPU can handle 10 concurrent requests, you're already 5x under capacity. This math often reveals the bottleneck before you've written a line of load test code.
Step 3: Load test with realistic traffic patterns
Run a load test with realistic traffic: gradual ramp-up, sustained peak, and spike scenarios. Monitor each component's queue depth, not just latency. A component whose queue grows under load is the bottleneck, even if its per-request latency looks acceptable.
Step 4: Design your monitoring before deployment
Add metrics for each component: request rate, latency percentiles, queue depth, error rate, and resource utilization. Set alerts before deployment. You want to know which component is under stress in production before users start complaining.

Q10. You're designing a pipeline where user input flows through preprocessing, retrieval, generation, and postprocessing. How does explicitly mapping data flow at each stage change the quality of your design?
Explicitly mapping data flow is not a documentation exercise. It's a design tool that reveals problems before you build anything.
What a data flow map forces you to define:
For each stage transition, you're forced to answer:
What is the exact schema of the data entering this stage?
What transformation happens inside this stage?
What is the exact schema of the data leaving this stage?
What can go wrong in this stage and what happens to the data flow when it does?
Most system designs fail at the stage transitions, not within the stages themselves. The preprocessing stage might work fine. The retrieval stage might work fine. But if preprocessing outputs a raw string and retrieval expects a structured query object, you've found a contract violation before it becomes a runtime bug.
The concrete improvements this creates:
Interface contracts are explicit: Each stage has a defined input and output schema. When a stage is changed or optimized, the contract constrains what can change without breaking downstream components.
Error handling becomes visible: When you map what happens to data flow on failure at each stage, you find gaps. If the retrieval stage returns zero results, does generation get an empty list, a null, or an error? Without explicit data flow mapping, this is usually discovered in production.
Bottlenecks are predictable: When you know the data shape at each stage, you can estimate compute requirements. A stage that takes a 512-dimensional embedding vector and a list of 20 retrieved chunks and produces a 4,000-token prompt is going to have inference implications. You can see this before building.
Testing becomes granular: With explicit data flow, you can build unit tests for each stage with well-defined inputs and expected outputs. Without it, you end up with only integration tests that are slow and hard to debug.
