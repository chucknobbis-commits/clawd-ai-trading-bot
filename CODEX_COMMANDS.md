# Codex CLI Commands for Common Tasks

## Architecture Review

```bash
cd ~/ai-workstation/projects/my-app && codex "Review the architecture in /server/routes and /src/components. Check for security issues, performance bottlenecks, and scalability concerns. Focus on auth flow and database queries."
```

## Code Review Specific File

```bash
cd ~/ai-workstation/projects/my-app && codex "Review src/components/Dashboard.tsx for TypeScript strictness, error handling, and performance. Suggest improvements."
```

## Debug Complex Issue

```bash
cd ~/ai-workstation/projects/my-app && codex "There's a memory leak in the WebSocket connection handler. Review server/websocket.ts and identify the root cause. Suggest a fix with proper cleanup."
```

## Security Audit

```bash
cd ~/ai-workstation/projects/my-app && codex "Perform a security audit on all API routes in /server/routes. Check for: SQL injection, XSS, CSRF, auth bypasses, and insecure direct object references. Report CRITICAL vs WARNING severity."
```

## Pre-Deployment Review

```bash
cd ~/ai-workstation/projects/my-app && codex "Final production review: Check Docker config, env var handling, error boundaries, logging, and database migrations. Ensure nothing will break on deploy."
```
