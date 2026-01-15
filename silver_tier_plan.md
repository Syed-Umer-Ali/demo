# Silver Tier Plan: Functional Assistant

This plan builds on the Bronze Tier to create a more functional AI assistant.

**Estimated time:** 20-30 hours

---

## Phase 1: Setup and Prerequisites (Refer to main plan)

*   Ensure all Bronze Tier requirements are met.

---

## Phase 2: Enhanced Local Engine and Perception

*   **Task 2.1: Integrate WhatsApp Watcher**
    *   Set up Playwright for WhatsApp Web automation.
    *   Implement `whatsapp_watcher.py` to detect messages with keywords like "urgent," "invoice," etc.
    *   Create `.md` files in `/Needs_Action/` for WhatsApp messages.
*   **Task 2.2: Refine Claude Code Orchestration**
    *   Implement Claude's ability to generate `Plan.md` files for multi-step tasks, with checkboxes.
    *   Enhance Claude's reasoning to identify and flag potential bottlenecks or areas for improvement.
*   **Task 2.3: Improve Watcher Management**
    *   Use a robust process manager (e.g., PM2 or Systemd, or the `watchdog.py` script from the document) to ensure watchers and the orchestrator run continuously and restart on failure.

---

## Phase 3: Action Layer and Human Integration

*   **Task 3.1: Implement Core MCP Server for External Actions**
    *   Set up and configure at least one working MCP server (e.g., `email-mcp` to send emails).
    *   Integrate this MCP server so Claude Code can invoke it via the Orchestrator.
*   **Task 3.2: Develop Human-in-the-Loop (HITL) Workflow**
    *   Define clear rules for when human approval is needed for sensitive actions (e.g., sending emails to new contacts).
    *   Implement logic for Claude to generate approval request files in `/Pending_Approval/`.
    *   Implement a mechanism for users to approve/reject requests (e.g., moving files to `/Approved/` or `/Rejected/`).
*   **Task 3.3: Automate Social Media Posting**
    *   Integrate with LinkedIn (or another social platform) to automatically post business-related content.
    *   Ensure the posting is triggered by Claude based on predefined criteria or scheduled events.

---

## Phase 4: Core Functionality and Usability

*   **Task 4.1: Basic Scheduling**
    *   Implement basic scheduling via cron jobs or Task Scheduler for recurring tasks (e.g., daily AI check-ins).
*   **Task 4.2: Enhance Dashboard and Reporting**
    *   Update `Dashboard.md` to provide more detailed summaries of AI activities, pending actions, and recent outcomes.
    *   Ensure all AI functionality is implemented as Agent Skills.

---

## Deliverables:

*   An AI Employee that can ingest emails and WhatsApp messages, process them autonomously with planning, perform external actions via MCP with HITL approval, and post basic updates to social media.
*   Code committed to GitHub.
*   Updated README.md with Silver Tier features and setup.
*   Demo video showcasing the enhanced capabilities.
*   Declaration as Silver Tier completion.

























































































































































































































