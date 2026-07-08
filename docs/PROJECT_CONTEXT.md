# AI Core Context

## General Information
- **Project Name:** AI Core Operations Platform
- **Purpose:** Membangun AI Sysadmin / Autonomous Operator untuk Server nine-lives.
- **Current Phase:** Phase 1 - Foundation & Local Guardrails

## Primary Infrastructure Environment
- **Host OS:** Ubuntu Server 26.04 LTS
- **Hardware Host:** AMD Ryzen 5 5600G (12 Cores), RAM 26GB, SSD 1TB
- **Container Engine:** Docker Engine v29.6.0 & Docker Compose v5.2.0
- **App Orchestrator:** Coolify (Self-hosted via Docker volumes)
- **Network Ingress:** Cloudflare Tunnel (Cloud-Managed / Dashboard) + Tailscale

## Tech Stack & Architecture Style
- **Backend Framework:** FastAPI (Python 3.14.x)
- **Package & Environment Manager:** `uv`
- **Architecture Pattern:** Clean Architecture (Separation of Routers, Services, and Integrations)
- **Target Integrations:** Hermes Agent Core + Telegram Gateway API + Guardian Policy Engine
