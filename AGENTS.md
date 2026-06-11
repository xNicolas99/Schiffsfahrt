# AGENT INSTRUCTIONS (READ FIRST)

Any future AI Agent or coding assistant looking at this repository MUST read this file first.
Your instructions are as follows:

1. **Obey the History:** This file acts as a persistent memory and documentation of all changes made to this project.
2. **Update on Action:** Whenever you complete a step, implement a feature, or change the architecture, you MUST append a detailed entry to the "CHANGE HISTORY" section below.
3. **Format:** Include the Date, Step/Phase being worked on, and a detailed description of WHAT was done and HOW it was implemented.
4. **Follow TDD & Rules:** Always write tests for your code. Maintain a clean codebase. Follow the workflow rules defined in the original project plan.
5. **No Local Testing from User:** The human user will NOT run local tests at every step. You MUST thoroughly verify your code yourself using tests and build commands within your environment before proceeding.
6. **Data Persistence:** Remember that all persistent data (database, configs, secrets) lives in `/app/config` (or the `CONFIG_DIR` env variable).

---

## CHANGE HISTORY

### Date: 2024-05-22
**Phase 1-7: Fundament bis Automatisierung & Dokumentation (Completed)**
- **What was done:** Complete implementation of the YachtPlus V2 container management interface based on user requirements.
- **How it was implemented:**
  - **Phase 1:** Setup FastAPI, SQLAlchemy, Pydantic with SQLite persistence in `/app/config/database.db`. Setup Vue 3 with Vite, Pinia, Tailwind, Vue Router. Proxy configurations handled.
  - **Phase 2:** Argon2 auth, HttpOnly JWT cookies, pyotp for 2FA, and forced password reset flow for default `admin`/`admin`.
  - **Phase 3:** Integration of `docker` python SDK. Exposed full CRUD routes for containers, networks, volumes. Used `python-on-whales` for Compose up/down. WebSockets set up for logs/xterm.js.
  - **Phase 4:** Implemented `apscheduler` based Watchtower logic to auto-pull out-of-date images while skipping blacklisted containers.
  - **Phase 5:** Built `aiosmtplib` Smart SMTP notification system with MX lookup auto-discovery. Added an asyncio background task polling docker events to alert on crashes/OOMs.
  - **Phase 6:** Built the Vue frontend Dashboard, Terminal (xterm.js), Compose Editor (Monaco Editor), and Settings.
  - **Phase 7:** Wrote `Dockerfile` for serving the static files from the FastAPI backend and created GitHub Actions CI pipeline. Included full `README.md`.
