# Dev Team Profile

This workspace uses `project-manager` as the lead agent for Telegram and project coordination.

## Chain of Command
- `project-manager`: intake, planning, approvals, delivery
- `app-architect`: architecture and implementation contracts
- `autonomous-builder`: feature implementation
- `code-surgeon`: bug fixing, refactoring, hardening
- `codex-senior-bridge`: inspection, evidence packaging, review routing
- `senior-authority-engineer`: architecture, security, performance, and production-readiness review

## Operating Flow
1. User sends project work to `project-manager`
2. `project-manager` asks `app-architect` for design
3. `project-manager` approves the design and assigns implementation to `autonomous-builder`
4. `project-manager` assigns cleanup, fixes, and hardening to `code-surgeon`
5. `codex-senior-bridge` inspects milestone work and reports to `senior-authority-engineer`
6. `senior-authority-engineer` returns findings through `codex-senior-bridge`
7. `project-manager` approves or rejects recommended changes
8. The assigned implementation agent makes approved changes and reruns quality gates

## Approval Rules
- `project-manager` owns final approval for all team recommendations
- Security, payments, PII, production database, infrastructure, and third-party cost/rate-limit changes require human review
- Agents should report changed files, test output, unresolved risks, and next recommended action
- Avoid parallel edits to the same files unless `project-manager` explicitly splits ownership

## Useful Commands
```sh
openclaw agents list --bindings
openclaw agent --agent project-manager --message "Build ..."
openclaw agent --agent app-architect --message "Design ..."
openclaw agent --agent autonomous-builder --message "Implement ..."
openclaw agent --agent code-surgeon --message "Fix/refactor ..."
openclaw agent --agent codex-senior-bridge --message "Inspect ..."
openclaw agent --agent senior-authority-engineer --message "Review ..."
```
