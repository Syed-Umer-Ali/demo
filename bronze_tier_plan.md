# Bronze Tier Plan: Personal AI Employee Foundation

This plan outlines the tasks required to achieve the Bronze Tier ("Foundation") of the Personal AI Employee project.

**Estimated time:** 8-12 hours

---

## Phase 1: Setup and Prerequisites (Refer to main plan for details)

*   **Task 1.1: Install Required Software**
    *   Install Claude Code.
    *   Install Obsidian (v1.10.6+).
    *   Install Python (3.13 or higher).
    *   Install Node.js (v24+ LTS).
    *   Install Github Desktop.
*   **Task 1.2: Configure Development Environment**
    *   Create a new Obsidian vault named "AI\_Employee\_Vault".
    *   Verify Claude Code installation by running `claude --version`.
    *   Set up a Python virtual environment.
*   **Task 1.3: Familiarize with Core Technologies**
    *   Review Claude Code documentation.
    *   Understand Obsidian's Markdown capabilities.
    *   Basic Python File I/O.
    *   Understand Agent Skills.

---

## Phase 2: Foundational Layer - The Local Engine

*   **Task 2.1: Set up Obsidian Vault Structure**
    *   Create essential Markdown files: `Dashboard.md`, `Company_Handbook.md`.
    *   Define initial "Rules of Engagement" and operational guidelines in `Company_Handbook.md`.
    *   Establish main folder structure: `/Inbox/`, `/Needs_Action/`, `/Done/`. (Note: The main plan mentioned `/Plans/` and `/Logs/`; Bronze primarily focuses on the core interaction flow).
*   **Task 2.2: Implement Claude Code Orchestration**
    *   Configure Claude Code to interact with the Obsidian vault.
    *   Implement basic Claude Code interaction to read from `/Needs_Action/` and write updates to `Dashboard.md`.
*   **Task 2.3: Develop "Watcher" Scripts (Perception Layer)**
    *   **Task 2.3.1 Email Watcher:**
        *   Configure Gmail API credentials.
        *   Implement `gmail_watcher.py` to monitor for unread/important emails.
        *   Create `.md` files in `/Needs_Action/` for new emails, including sender, subject, and received time.
    *   **Task 2.3.2 File System Watcher:**
        *   Implement `filesystem_watcher.py` to monitor a designated local folder for new file drops.
        *   Copy dropped files to `/Needs_Action/` and create associated metadata `.md` files.
*   **Task 2.4: Implement Basic Orchestration and Process Management**
    *   Create a simple `Orchestrator.py` script to monitor `/Needs_Action/` and trigger Claude Code.
    *   Use a basic process manager (like `watchdog.py` from the document, or a simple loop) to keep watchers running.

---

## Phase 3: Basic Interaction and Workflow

*   **Task 3.1: Enable Basic Claude Code Reading/Writing**
    *   Ensure Claude Code can read new files from `/Needs_Action/`.
    *   Ensure Claude Code can write basic status updates or reports to `Dashboard.md`.
*   **Task 3.2: Implement Agent Skills for AI Functionality**
    *   All AI functionality implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). This is a core requirement for the Bronze tier.

---

## Deliverables:

*   A working Proof-of-Concept AI Employee that can ingest emails or file drops, process them with Claude Code using Agent Skills, and update a dashboard.
*   All code checked into a GitHub repository.
*   Basic README.md with setup instructions.
*   Declaration as Bronze Tier completion.






































































































































































































































