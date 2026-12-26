sync - December 09
VIEW RECORDING: https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh
Meeting Purpose

Srujan demonstrated his advanced agentic workflow to Vinay.

Key Takeaways

  - Agentic Workflow: Srujan's system uses an Agent Development Environment (ADE) like Pesio, not a traditional IDE, to run multi-agent workflows defined by "protocols" (not simple prompts).
  - Core Components: The workflow is built on a "Harness" (a personal intelligence layer) and a "Control Plane" (a project orchestration system), enabling parallel research and automated merging of diverse agent outputs.
  - Cost-Effective Strategy: The workflow uses a "Free LLM API" to access a wide range of free models, avoiding high subscription costs while maintaining multi-modal capabilities.
  - Strategic Focus: The immediate goal is to develop a standout RAG-RL solution for a potential demo with a large bank, requiring a deep dive into "EVALS" and "RL environments."

Topics

Agent Development Environment (ADE)

  - Srujan uses ADEs (Pesio, Orca) over IDEs (Cursor, Groq Build) for their superior orchestration and multi-provider support.
  - Rationale: ADEs allow integrating models from various providers (Claude, Hermes, GLM, etc.) and managing them via a single API key, unlike IDEs which are often locked to one ecosystem.
  - Tooling:
      - Pesio: Used for its semi-manual control, which aids in personal learning.
      - Orca: A more autonomous option, but Srujan avoids it to prevent over-automation and maintain a learning curve.
      - Free LLM API: A key tool for accessing a wide range of free models (up to 80B params) via a single API key, enabling cost-effective, multi-modal research.

Core Architecture: Harness & Control Plane

  - The workflow is built on two custom components that define the agent's behavior and project management.
  - 1. Hack7Harness: A personal intelligence layer that defines Srujan's work methodology.
      - Purpose: Ensures agent outputs align with personal work style and principles (e.g., deterministic focus, integrated research).
      - Design: A meta-harness that adopts and merges the best methodologies from other popular harnesses (e.g., DeepSeek, Hermes) to avoid being a "cage" to intelligence.
  - 2. VaultStack R&D Control Plane (BSRNDCP): An orchestration system for managing multiple projects (RAG-RL, Medical Dataset, VaultVision).
      - Structure: A hierarchical agent system (L1 Lead → L0 Workers) that separates strategic planning from execution.
      - Function: The Control Plane receives high-level instructions and generates detailed "protocols" for worker agents, which then execute the tasks.

Execution: Protocols & Hybrid Merging

  - The workflow uses "protocols" for end-to-end task completion, a more robust method than simple prompts.
  - Protocol Generation: A top-tier model (e.g., Claude, Gemini) generates a detailed protocol from a high-level goal, specifying:
      - Required outcomes (e.g., CSV, MD files)
      - Agent roles (e.g., global search, regional focus, independent verifier)
      - Prioritization and merging rules
  - Parallel Execution: Worker agents (L0) run the protocol in parallel across different online platforms (OpenAI, Anthropic, DeepSeek) to maximize coverage and diversity.
  - Hybrid Merging: A final "merging protocol" is run on all agent outputs to create a single, high-quality "hybrid" result.
      - Rationale: This process synthesizes information, eliminating duplicates and inconsistencies, rather than just appending raw data.

Strategic Direction: Bank Demo & Key Concepts

  - Immediate Goal: Prepare a standout RAG-RL demo for a large bank that has expressed inbound interest.
  - Key Concepts for Exploration:
      - EVALS: AI evaluation frameworks.
          - Rationale: Crucial for automated quality assurance and ensuring non-deterministic outputs align with desired behavior.
      - RL Environments: Reinforcement Learning environments.
          - Rationale: A core skill for improving models and creating high-value business functions.
  - New Project Ideas: Srujan shared documents outlining ~100 RAG-RL commercialization ideas to explore for the bank demo.

Next Steps

  - Vinay:
      - Set up an ADE (Pesio recommended) and the "Free LLM API."
      - Explore Srujan's "Harness" and "Control Plane" concepts.
      - Research "EVALS" and "RL environments."
      - Review the ~100 RAG-RL commercialization ideas.
  - Srujan:
      - Share the "Hack7Harness" and "BSRNDCP" zip files.
      - Share the ~100 RAG-RL commercialization ideas.
Action Items
  - Set up Free LLM API; configure OpenCode/ADE w/ keys, rate-limit checks, top-model harness - WATCH (5 secs): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=529.9999
  - Send harness/control-plane zips + model screenshot to Vinay - WATCH (5 secs): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=910.9999
  - Read evals literature; propose evals plan for workflow - WATCH (5 secs): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3027.9999
  - Review RL basics - WATCH (5 secs): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3474.9999
  - Schedule recurring 30‑min sync every 3 days w/ Srujan - WATCH (5 secs): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3718.9999
  - Review RAG‑RL phases 1–4; send priorities to Srujan - WATCH (5 secs): https://fathom.video/share/bZEpx8kLcVmssjchKoemUgoJj2zskwQh?timestamp=3954.9999
