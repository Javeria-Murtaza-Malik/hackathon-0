import os
import time
from datetime import datetime

def file_watcher():
    """
    Monitors the 'Inbox' folder and creates task files in 'Needs_Action' when new files appear.
    
    The script runs continuously, checking for new files every 5 seconds.
    For each new file found in 'Inbox', it creates a corresponding task file in 'Needs_Action'
    with the required format and avoids duplicate task creation.
    """
    
    # Define the folder paths
    inbox_folder = "Inbox"
    needs_action_folder = "Needs_Action"
    logs_folder = "Logs"
    
    # Create folders if they don't exist
    os.makedirs(inbox_folder, exist_ok=True)
    os.makedirs(needs_action_folder, exist_ok=True)
    os.makedirs(logs_folder, exist_ok=True)
    
    # Keep track of files we've already processed to avoid duplicates
    processed_files = set()
    
    print(f"Starting file watcher...")
    print(f"Monitoring '{inbox_folder}' folder")
    print(f"Creating tasks in '{needs_action_folder}' folder")
    
    # Main loop wrapped in try/except to prevent crashes
    while True:
        try:
            # Get the list of files in the Inbox folder
            inbox_files = os.listdir(inbox_folder)
            
            # Check for new files that haven't been processed yet
            for filename in inbox_files:
                # Skip if we've already processed this file
                if filename in processed_files:
                    continue
                
                # Mark this file as processed to prevent duplicate tasks
                processed_files.add(filename)
                
                # Create the task file in Needs_Action folder
                task_filename = f"{filename}_task.md"
                task_filepath = os.path.join(needs_action_folder, task_filename)
                
                # Create the content for the task file using the new template
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                task_content = f"""---
type: file_review
status: pending
priority: medium
created_at: {timestamp}
related_files: ["Inbox/{filename}"]
---

# Review File: {filename}

## Description
A new file was added to the Inbox. Review the content and determine the appropriate action.

- [ ] Review the content of {filename}
- [ ] Determine if any action is needed based on the content
- [ ] Document findings and next steps

## Notes
This task was automatically created when {filename} was detected in the Inbox folder.
"""
                
                # Write the task content to the file
                with open(task_filepath, 'w') as task_file:
                    task_file.write(task_content)
                
                print(f"Created task for '{filename}' -> '{task_filename}'")
        
        except FileNotFoundError as fnf_error:
            # Handle case where a file/folder doesn't exist (though we create them now)
            error_msg = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] FileNotFoundError: {str(fnf_error)}"
            print(f"FileNotFoundError occurred: {str(fnf_error)}")
            
            # Write error to log file
            with open(os.path.join(logs_folder, "watcher_errors.log"), 'a') as log_file:
                log_file.write(error_msg + "\n")
        
        except PermissionError as perm_error:
            # Handle permission-related errors
            error_msg = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] PermissionError: {str(perm_error)}"
            print(f"PermissionError occurred: {str(perm_error)}")
            
            # Write error to log file
            with open(os.path.join(logs_folder, "watcher_errors.log"), 'a') as log_file:
                log_file.write(error_msg + "\n")
        
        except Exception as e:
            # Handle any other unexpected errors
            error_msg = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] General Error: {str(e)}"
            print(f"An unexpected error occurred: {str(e)}")
            
            # Write error to log file
            with open(os.path.join(logs_folder, "watcher_errors.log"), 'a') as log_file:
                log_file.write(error_msg + "\n")
        
        # Wait for 5 seconds before checking again
        time.sleep(5)

if __name__ == "__main__":
    file_watcher()