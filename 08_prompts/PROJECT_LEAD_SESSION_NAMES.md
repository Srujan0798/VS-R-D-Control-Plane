# Persistent project session naming

Open Claude Code in each exact project directory and set the session name:

- RAG-RL workspace: `/rename VS-RAGRL-LEAD`
- Medical Dataset workspace: `/rename VS-MEDICAL-DATA-LEAD`
- Vault Vision/South/Vajrastra workspace: `/rename VS-VAULT-VISION-LEAD`

Open Claude Code in this control-plane folder and set:

- `/rename VS-PORTFOLIO-ORCHESTRATOR`

Then from the control-plane session run `/list-agents`. Cross-session `@` messaging depends on compatible Claude Code versions and the target being reachable. If not available, use the file outbox and manually open the project session.
