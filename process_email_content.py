# skill: process_email_content
# Description: Processes the content of an email and extracts key information or summarizes it.
# Author: Claude Code
# Version: 1.0.0

import os
import json
from datetime import datetime

def run(input_data):
    """
    Processes email content.
    Args:
        input_data (dict): A dictionary expected to contain 'file_path' to the .md file.
                           The .md file should have YAML frontmatter with email details.
    Returns:
        dict: A dictionary containing the result of the processing, e.g., a summary.
    """
    file_path = input_data.get('file_path')
    if not file_path or not os.path.exists(file_path):
        return {"error": "Invalid or missing file_path provided."}

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Parse YAML frontmatter (assuming a simple structure from watcher)
        # In a real scenario, you'd use a YAML parser like PyYAML
        frontmatter = {}
        body_parts = content.split('---\n', 2) # Split by '---' to get parts
        if len(body_parts) > 1:
            # Simple parsing for frontmatter: assumes key: value format
            lines = body_parts[1].strip().split('\n')
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    frontmatter[key.strip()] = value.strip()

        email_body = body_parts[2].strip() if len(body_parts) > 2 else ""

        # --- AI Processing Logic ---
        # For Bronze Tier, we'll keep it simple: a basic summary and action item identification.
        summary = f"Email from {frontmatter.get('Sender', 'Unknown')} with subject '{frontmatter.get('Subject', 'No Subject')}' received at {frontmatter.get('Received', 'Unknown')}. "

        # Basic keyword spotting for action items
        action_keywords = ["action", "please", "required", "urgent", "task"]
        if any(keyword in email_body.lower() for keyword in action_keywords):
            summary += "This email may require specific action. "
        else:
            summary += "This email appears to be informational. "

        # For more complex AI, this is where you'd call an LLM
        # e.g., using Claude Code's prompting capabilities or a dedicated AI service.

        return {
            "status": "success",
            "summary": summary,
            "email_details": frontmatter,
            "processed_at": datetime.utcnow().isoformat() + "Z"
        }

    except FileNotFoundError:
        return {"error": f"File not found at {file_path}"}
    except Exception as e:
        return {"error": f"An error occurred during email processing: {str(e)}"}

if __name__ == "__main__":
    # Example usage (simulating input data)
    # In a real Claude Code execution, 'input_data' would be provided by the orchestrator.
    # For testing, create a dummy file:

    # Create a dummy Needs_Action directory and file for testing
    dummy_needs_action_dir = "Needs_Action_Dummy_Skills"
    os.makedirs(dummy_needs_action_dir, exist_ok=True)
    dummy_email_file = os.path.join(dummy_needs_action_dir, "EMAIL_12345_Test_Email.md")

    dummy_email_content = """---
Sender: Test Sender <sender@example.com>
Subject: Urgent action required for project X
Received: 2026-01-15T10:00:00Z
MessageID: 12345
---

Please review the attached document and provide your feedback by EOD. This task is urgent.
"""
    with open(dummy_email_file, "w", encoding="utf-8") as f:
        f.write(dummy_email_content)

    print(f"Created dummy email file: {dummy_email_file}")

    # Simulate the input data passed to the skill
    simulated_input_data = {"file_path": dummy_email_file}

    # Run the skill
    result = run(simulated_input_data)

    # Print the result
    print("\n--- Skill Execution Result ---")
    print(json.dumps(result, indent=2))

    # Clean up dummy files
    if os.path.exists(dummy_email_file):
        os.remove(dummy_email_file)
    if os.path.exists(dummy_needs_action_dir):
        os.rmdir(dummy_needs_action_dir)
    print("\nDummy files cleaned up.")
