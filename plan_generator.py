import os
import re
from datetime import datetime

def make_plan_for_tasks():
    """
    Creates a plan for all pending tasks in Needs_Action folder.
    
    This function:
    1. Reads all files in Needs_Action
    2. Analyzes what types of tasks are pending
    3. Creates a new file inside Plans named: Plan_<timestamp>.md
    4. The Plan file includes:
       - List of pending tasks
       - Suggested order of execution
       - Any risks or unclear items
       - A short strategy paragraph
    """
    
    needs_action_folder = "Needs_Action"
    plans_folder = "Plans"
    
    # Get all task files in the Needs_Action folder
    task_files = []
    if os.path.exists(needs_action_folder):
        task_files = [f for f in os.listdir(needs_action_folder) if f.endswith('.md')]
    else:
        print(f"Warning: {needs_action_folder} folder does not exist.")
        return
    
    if not task_files:
        print("No pending tasks found in Needs_Action folder.")
        return
    
    print(f"Analyzing {len(task_files)} pending task(s)...")
    
    # Collect information about each task
    tasks_info = []
    for task_file in task_files:
        task_path = os.path.join(needs_action_folder, task_file)
        
        with open(task_path, 'r') as f:
            content = f.read()
        
        # Extract task information
        # Look for type, status, priority, and filename from the YAML frontmatter
        type_match = re.search(r'type:\s*(.+)', content)
        status_match = re.search(r'status:\s*(.+)', content)
        priority_match = re.search(r'priority:\s*(.+)', content)
        filename_match = re.search(r'filename:\s*(.+)', content)
        
        task_info = {
            'filename': task_file,
            'content': content,
            'type': type_match.group(1).strip() if type_match else 'unknown',
            'status': status_match.group(1).strip() if status_match else 'unknown',
            'priority': priority_match.group(1).strip() if priority_match else 'unknown',
            'original_filename': filename_match.group(1).strip() if filename_match else task_file.replace('_task.md', '')
        }
        
        tasks_info.append(task_info)
    
    # Generate the plan file
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    plan_filename = f"Plan_{timestamp}.md"
    plan_path = os.path.join(plans_folder, plan_filename)
    
    # Sort tasks by priority (high, medium, low)
    priority_order = {'high': 1, 'medium': 2, 'low': 3}
    tasks_info.sort(key=lambda x: priority_order.get(x['priority'], 99))
    
    # Create the plan content
    plan_content = f"# Task Plan - Generated on {datetime.now().strftime('%Y-%m-%d at %H:%M:%S')}\n\n"
    
    plan_content += "## List of Pending Tasks\n\n"
    for i, task in enumerate(tasks_info, 1):
        plan_content += f"{i}. **{task['original_filename']}**\n"
        plan_content += f"   - Type: {task['type']}\n"
        plan_content += f"   - Priority: {task['priority']}\n"
        plan_content += f"   - Status: {task['status']}\n\n"
    
    plan_content += "## Suggested Order of Execution\n\n"
    for i, task in enumerate(tasks_info, 1):
        plan_content += f"{i}. Process **{task['original_filename']}** ({task['priority']} priority)\n"
    
    plan_content += "\n## Risks and Unclear Items\n\n"
    unclear_items = []
    for task in tasks_info:
        # Look for incomplete checkboxes which might indicate unclear items
        incomplete_steps = re.findall(r'- \[ \] (.+)', task['content'])
        if incomplete_steps:
            unclear_items.extend([f"{task['original_filename']}: {step}" for step in incomplete_steps])
    
    if unclear_items:
        for item in unclear_items:
            plan_content += f"- {item}\n"
    else:
        plan_content += "- No unclear items identified.\n"
    
    plan_content += "\n## Strategy\n\n"
    plan_content += "Prioritize high-priority tasks first. Address any unclear items by seeking clarification before proceeding. "
    plan_content += "Group similar task types together for efficiency. Monitor progress regularly and update task statuses accordingly."
    
    # Write the plan to the file
    with open(plan_path, 'w') as plan_file:
        plan_file.write(plan_content)
    
    print(f"Plan created successfully: {plan_path}")
    print(f"Included {len(task_files)} tasks in the plan.")

if __name__ == "__main__":
    make_plan_for_tasks()