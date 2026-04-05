# Building Reliable Agents - Python

## Introduction

LangChain Academy's **Building Reliable Agents** course!

---


## 🎓 Lessons

### OfficeFlow Agent

The course builds an iterative customer support agent (versions v0–v6) for OfficeFlow Supply Co., with tools for database queries and knowledge base search.

### Module 1: Observation

- **Lesson 1 — Observability.** Why traditional debugging falls short for AI agents and how observability tools fill the gap.
- **Lesson 2 — Tracing with LangSmith.** Instrument your agent so every LLM call, tool invocation, and decision is captured in a trace.
- **Lesson 3 — Analyzing your Agent.** Use traces to run through PRD scenarios, spot failures, and iteratively debug your agent across multiple versions.

### Module 2: Evaluation

- **Lesson 1 — Evaluating Agents.** Why you need automated evals to monitor agent quality over time and detect regression as you develop.
- **Lesson 2 — Creating Datasets.** Build collections of test inputs and reference outputs for repeatable evaluation.
- **Lesson 3 — Running Experiments.** Connect a target, a dataset, and evaluators to run your first experiment in LangSmith.
- **Lesson 4 — Eval 1 - Code-based Eval.** Write deterministic evaluators that work like unit tests — checking tool usage, output shape, and keyword matching.
- **Lesson 5 — Eval 2 - LLM-as-Judge.** Use an LLM to evaluate subjective criteria that are hard to test with code alone.
- **Lesson 6 — Eval 3 - Pairwise Evaluations.** Compare two agent versions side by side to measure which performs better.

### Module 3: Moving Towards Production

- **Lesson 1 — Moving Towards Production.** Transition from internal testing to real users, and learn the techniques needed to observe and evaluate at scale.
- **Lesson 2 — Insights Agent.** Automatically analyze traces at scale to detect usage patterns and failure modes across hundreds of traces.
- **Lesson 3 — Online Evals.** Automatically score every production trace as it comes in, giving you continuous signal on agent quality.

[LCA Repo](https://github.com/langchain-ai/lca-reliable-agents.git)