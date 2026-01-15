# skill: process_file_content
# Description: Processes the content of a dropped file and extracts basic information.
# Author: Claude Code
# Version: 1.0.0

import os
import json
from datetime import datetime

def run(input_data):
    """
    Processes file drop content.
    Args:
        input_data (dict): A dictionary expected to contain 'file_path' to the .md file
                           created by the filesystem watcher.
    Returns:
        dict: A dictionary containing the result of the processing, e.g., file type and size.
    """
    file_path = input_data.get('file_path')
    if not file_path or not os.path.exists(file_path):
        return {"error": "Invalid or missing file_path provided."}

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Parse YAML frontmatter (assuming a simple structure from watcher)
        frontmatter = {}
        body_parts = content.split('---\n', 2)
        if len(body_parts) > 1:
            lines = body_parts[1].strip().split('\n')
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    frontmatter[key.strip()] = value.strip()

        # --- AI Processing Logic ---
        # For Bronze Tier, we'll extract original filename and size from frontmatter.
        original_filename = frontmatter.get('original_filename', 'Unknown')
        original_filesize = frontmatter.get('original_filesize', 'Unknown')

        # Identify file type based on extension if available in original filename
        file_extension = os.path.splitext(original_filename)[1].lower()
        file_type = file_extension[1:] if file_extension else "unknown" # remove leading dot

        result_summary = f"Processed file drop: '{original_filename}' (Size: {original_filesize} bytes, Type: {file_type})"

        return {
            "status": "success",
            "summary": result_summary,
            "file_details": frontmatter,
            "processed_at": datetime.utcnow().isoformat() + "Z"
        }

    except FileNotFoundError:
        return {"error": f"File not found at {file_path}"}
    except Exception as e:
        return {"error": f"An error occurred during file processing: {str(e)}"}

if __name__ == "__main__":
    # Example usage (simulating input data)
    dummy_needs_action_dir = "Needs_Action_Dummy_Skills"
    os.makedirs(dummy_needs_action_dir, exist_ok=True)
    dummy_file_drop_md = os.path.join(dummy_needs_action_dir, "FILE_report.2026.md")

    dummy_file_content = """---
type: file_drop
original_filename: "Project_Report_Q1_2026.pdf"
original_filesize: 1024000
timestamp: 1673788800.0
---

New file dropped for processing.
"""
    with open(dummy_file_drop_md, "w", encoding="utf-8") as f:
        f.write(dummy_file_content)

    print(f"Created dummy file drop metadata file: {dummy_file_drop_md}")

    simulated_input_data = {"file_path": dummy_file_drop_md}
    result = run(simulated_input_data)

    print("\n--- Skill Execution Result ---")
    print(json.dumps(result, indent=2))

    # Clean up dummy files
    if os.path.exists(dummy_file_drop_md):
        os.remove(dummy_file_drop_md)
    if os.path.exists(dummy_needs_action_dir):
        os.rmdir(dummy_needs_action_dir)
    print("\nDummy files cleaned up.")
