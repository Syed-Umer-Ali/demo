# Project Plan: Personal AI Employee Hackathon

**Goal:** To build a functional autonomous AI Employee using Claude Code, Obsidian, and Python/Node.js for local-first personal and business automation.

---

## Phase 1: Setup and Prerequisites

*   **Task 1.1: Install Required Software**
    *   Install Claude Code.
    *   Install Obsidian (v1.10.6+).
    *   Install Python (3.13 or higher).
    *   Install Node.js (v24+ LTS).
    *   Install Github Desktop.
*   **Task 1.2: Configure Development Environment**
    *   Create a new Obsidian vault named "AI\_Employee\_Vault".
    *   Verify Claude Code installation by running `claude --version`.
    *   Set up a Python virtual environment for watcher scripts and MCP servers.
*   **Task 1.3: Familiarize with Core Technologies and Concepts**
    *   Review Claude Code documentation and fundamental workflows.
    *   Understand Obsidian's local Markdown knowledge base capabilities.
    *   Review Python scripting for file I/O and basic API integration.
    *   Understand the Model Context Protocol (MCP) for external actions.
    *   Review Agent Skills documentation for structuring AI functionality.
    *   (Optional) Review the provided YouTube videos and articles for deeper understanding.

---

## Phase 2: Foundational Layer - The Local Engine

*   **Task 2.1: Set up Obsidian Vault Structure**
    *   Create essential Markdown files: `Dashboard.md`, `Company_Handbook.md`.
    *   Define initial "Rules of Engagement" and other operational guidelines in `Company_Handbook.md`.
    *   Establish main folder structure within the vault: `/Needs_Action/`, `/Plans/`, `/Done/`, `/Logs/`.
*   **Task 2.2: Implement Claude Code Orchestration**
    *   Configure Claude Code to interact with the Obsidian vault (e.g., using `--cwd` or specifying paths in configuration).
    *   Implement the "Ralph Wiggum" persistence loop for continuous task processing and autonomous iteration.
    *   Ensure Claude Code has read/write permissions for vault files.
*   **Task 2.3: Develop "Watcher" Scripts (Perception Layer)**
    *   **2.3.1 Email Watcher:**
        *   Configure Gmail API credentials.
        *   Implement `gmail_watcher.py` to monitor for unread/important emails.
        *   Create `.md` files in `/Needs_Action/` for new emails, including relevant metadata (sender, subject, received time).
    *   **2.3.2 File System Watcher:**
        *   Implement `filesystem_watcher.py` to monitor a designated local folder for new file drops.
        *   Copy dropped files to `/Needs_Action/` and create associated metadata `.md` files.
    *   **2.3.3 WhatsApp Watcher (For Silver Tier and above):**
        *   Set up Playwright for WhatsApp Web automation.
        *   Implement `whatsapp_watcher.py` to detect messages containing keywords like "urgent," "invoice," etc.
        *   Create `.md` files in `/Needs_Action/` for WhatsApp messages.
*   **Task 2.4: Implement Orchestrator and Process Management**
    *   Create a main `Orchestrator.py` script that monitors `/Needs_Action/`.
    *   When new files appear, the Orchestrator triggers Claude Code to process them.
    *   Configure a process manager (e.g., PM2, Systemd, or a custom `watchdog.py` script) to ensure watcher scripts and the orchestrator run continuously and restart if they crash.

---

## Phase 3: Action Layer and Human Integration

*   **Task 3.1: Develop Basic MCP Server Integrations**
    *   Set up example MCP servers for core actions (e.g., `email-mcp`, `filesystem-mcp`).
    *   Configure these MCP servers in Claude Code's settings (e.g., `mcp.json`).
*   **Task 3.2: Implement Human-in-the-Loop (HITL) Approval Workflow**
    *   Define clear rules for when human approval is required (e.g., payments over a certain amount, new contacts for emails, sensitive file operations).
    *   Implement logic for Claude to generate approval request files in `/Pending_Approval/` (e.g., `EMAIL_invoice_client_a.md`).
    *   Implement a user-driven mechanism to approve/reject requests (e.g., moving files from `/Pending_Approval/` to `/Approved/` or `/Rejected/`).
*   **Task 3.3: Connect Action and Approval to Orchestration**
    *   The Orchestrator monitors the `/Approved/` folder.
    *   Upon detecting an approved action file, trigger the corresponding MCP server to perform the action.
    *   Log all executed actions, parameters, and outcomes to `/Logs/` (e.g., `YYYY-MM-DD.json` files).
    *   Update `Dashboard.md` with task status, outcomes, and any generated reports.

---

## Phase 4: Advanced Features and Automation (Targeting Silver/Gold Tiers)

*   **Task 4.1: Implement Advanced Claude Reasoning and Planning**
    *   Enable Claude to generate `Plan.md` files for complex, multi-step tasks, breaking them down into actionable checkboxes.
    *   Implement Claude's ability to make proactive suggestions based on `Company_Handbook.md` rules and analyzed data (e.g., cost optimization, upcoming deadlines).
*   **Task 4.2: Integrate Scheduling and Automated Reporting**
    *   Set up cron jobs (Linux/Mac) or Task Scheduler (Windows) for recurring tasks.
    *   Implement the "Monday Morning CEO Briefing" to summarize weekly business performance, bottlenecks, and proactive suggestions.
    *   Integrate with `Business_Goals.md` and financial data for comprehensive audits.
*   **Task 4.3: Develop Specific Gold Tier Integrations**
    *   Integrate with Xero accounting API for financial management and transaction logging.
    *   Integrate with social media platforms (LinkedIn, Facebook, Instagram, Twitter) for posting messages and generating summaries.
*   **Task 4.4: Implement Robust Error Handling and Recovery**
    *   Integrate retry logic with exponential backoff for transient errors in API calls.
    *   Implement graceful degradation strategies for when components (watchers, MCPs, Claude) become unavailable.
    *   Enhance the `watchdog.py` or process manager to monitor and restart core processes, and alert supervisors on critical failures.

---

## Phase 5: Productionization and Security (Targeting Platinum Tier)

*   **Task 5.1: Cloud Deployment Strategy**
    *   Provision a cloud VM (e.g., Oracle Cloud Free Tier) for 24/7 operation.
    *   Deploy watchers, orchestrator, and MCP servers to the cloud environment.
    *   Configure health monitoring for cloud-hosted processes.
    *   Implement "Work-Zone Specialization" strategy (e.g., Cloud handles drafts, Local handles approvals/sensitive actions).
*   **Task 5.2: Refine Security and Privacy Architecture**
    *   Implement strict credential management: use environment variables, a secrets manager, or secure `.env` files (ensure `.env` is always in `.gitignore`).
    *   Ensure robust sandboxing and isolation: use `DEV_MODE` flags, `--dry-run` flags for actions, and test/sandbox accounts during development.
    *   Mandate comprehensive audit logging for all AI actions, including parameters, approvals, and results.
    *   Define and enforce clear permission boundaries for AI actions, differentiating between auto-approved and human-approved tasks.
*   **Task 5.3: Implement Vault Synchronization and Data Management**
    *   Choose a synchronization method (Git or Syncthing) for the Obsidian vault.
    *   Crucially, ensure sensitive data (secrets, API keys, session tokens) are *never* synced to any cloud repository or shared storage.
    *   Implement comprehensive audit logging and data retention policies (e.g., 90 days for logs).

---

**Deliverables:**

*   A functional autonomous Personal AI Employee application.
*   A GitHub repository containing all source code.
*   A `README.md` with setup instructions, architecture overview, and security disclosures.
*   A demo video (5-10 minutes) showcasing key features.
*   Declaration of the achieved tier (Bronze, Silver, Gold, Platinum).
*   Submission to the provided hackathon form.
