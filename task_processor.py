import os
import shutil
import re
from datetime import datetime

def process_tasks():
    """
    Process all tasks in the Needs_Action folder.
    
    This function:
    1. Opens the Needs_Action folder
    2. Reads each task file
    3. Understands the task from its content
    4. Marks its status as completed inside the file
    5. Moves the file to the Done folder
    6. Updates Dashboard.md:
       - Adds the task under "Completed Tasks"
       - Removes it from "Pending Tasks" if present
    7. Appends a short entry to System_Log.md describing what was completed
    """
    
    needs_action_folder = "Needs_Action"
    done_folder = "Done"
    dashboard_file = "Dashboard.md"
    system_log_file = "System_Log.md"
    
    # Get all task files in the Needs_Action folder
    task_files = []
    if os.path.exists(needs_action_folder):
        task_files = [f for f in os.listdir(needs_action_folder) if f.endswith('.md')]
    else:
        print(f"Warning: {needs_action_folder} folder does not exist.")
        return
    
    if not task_files:
        print("No tasks to process.")
        return
    
    print(f"Processing {len(task_files)} task(s)...")
    
    for task_file in task_files:
        task_path = os.path.join(needs_action_folder, task_file)
        
        # Read the task file content
        with open(task_path, 'r') as f:
            content = f.read()
        
        # Extract the filename from the task metadata
        filename_match = re.search(r'filename:\s*(.+)', content)
        original_filename = filename_match.group(1).strip() if filename_match else task_file.replace('_task.md', '')
        
        # Mark the status as completed in the content
        updated_content = re.sub(r'(status:\s*)pending', r'\g<1>completed', content)
        
        # Update the task file with the new status
        with open(task_path, 'w') as f:
            f.write(updated_content)
        
        # Move the task file to the Done folder
        destination_path = os.path.join(done_folder, task_file)
        shutil.move(task_path, destination_path)
        
        print(f"Processed task for '{original_filename}', moved to Done folder.")
        
        # Update Dashboard.md
        update_dashboard(original_filename)
        
        # Update System_Log.md
        log_completion(original_filename)
    
    print("All tasks processed successfully.")

def update_dashboard(task_name):
    """
    Update Dashboard.md:
    - Add the task under "Completed Tasks"
    - Remove it from "Pending Tasks" if present
    """
    dashboard_file = "Dashboard.md"
    
    with open(dashboard_file, 'r') as f:
        dashboard_content = f.read()
    
    # Remove the task from Pending Tasks if it exists
    pending_section_start = dashboard_content.find("## Pending Tasks")
    if pending_section_start != -1:
        pending_section_end = dashboard_content.find("\n## ", pending_section_start + len("## Pending Tasks"))
        if pending_section_end == -1:
            pending_section_end = len(dashboard_content)
        
        pending_section = dashboard_content[pending_section_start:pending_section_end]
        
        # Remove the task from pending section
        updated_pending_section = re.sub(r'^\[.+\]\s*' + re.escape(task_name) + r'\s*$\n?', '', pending_section, flags=re.MULTILINE)
        
        # Replace the old pending section with the updated one
        dashboard_content = dashboard_content[:pending_section_start] + updated_pending_section + dashboard_content[pending_section_end:]
    
    # Add the task to Completed Tasks
    completed_section_start = dashboard_content.find("## Completed Tasks")
    if completed_section_start != -1:
        completed_section_end = dashboard_content.find("\n## ", completed_section_start + len("## Completed Tasks"))
        if completed_section_end == -1:
            completed_section_end = len(dashboard_content)
        
        completed_section = dashboard_content[completed_section_start:completed_section_end]
        
        # Add the task to the completed section if it's not already there
        if task_name not in completed_section:
            # Find the position to insert the task (after the header)
            insertion_point = completed_section_start + len("## Completed Tasks\n\n")
            new_completed_section = (
                dashboard_content[:insertion_point] +
                f"- {task_name}\n" +
                dashboard_content[insertion_point:]
            )
            dashboard_content = new_completed_section
    
    # Write the updated content back to the dashboard file
    with open(dashboard_file, 'w') as f:
        f.write(dashboard_content)

def log_completion(task_name):
    """
    Append a short entry to System_Log.md describing what was completed
    """
    system_log_file = "System_Log.md"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_entry = f"\n- [{timestamp}] Completed task: {task_name}"
    
    with open(system_log_file, 'a') as f:
        f.write(log_entry)

if __name__ == "__main__":
    process_tasks()