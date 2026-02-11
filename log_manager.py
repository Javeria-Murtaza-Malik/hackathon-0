import os
import shutil
from datetime import datetime

def manage_logs():
    """
    Manages log file sizes to prevent them from growing forever.
    
    Checks System_Log.md and Logs/watcher_errors.log
    If any file is larger than 1 MB:
    - Renames it with a timestamp (example: System_Log_2026-01-29.md)
    - Starts a fresh empty log file with the original name
    """
    
    # Define the maximum file size (1 MB = 1,048,576 bytes)
    MAX_FILE_SIZE = 1048576  # 1 MB in bytes
    
    # Define the log files to check
    log_files = [
        "System_Log.md",
        os.path.join("Logs", "watcher_errors.log")
    ]
    
    # Process each log file
    for log_file_path in log_files:
        # Check if the file exists
        if not os.path.exists(log_file_path):
            print(f"Log file does not exist: {log_file_path}")
            continue
        
        # Get the file size
        file_size = os.path.getsize(log_file_path)
        
        # Check if the file is larger than 1 MB
        if file_size > MAX_FILE_SIZE:
            # Create a timestamp for the backup file
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            
            # Split the file name and extension to insert the timestamp
            directory, filename = os.path.split(log_file_path)
            name, ext = os.path.splitext(filename)
            
            # Create the backup file name with timestamp
            backup_file_path = os.path.join(directory, f"{name}_{timestamp}{ext}")
            
            # Rename the large file to the backup name with timestamp
            shutil.move(log_file_path, backup_file_path)
            
            # Create a new empty log file with the original name
            with open(log_file_path, 'w') as new_file:
                # For System_Log.md, we'll add back the header
                if log_file_path == "System_Log.md":
                    new_file.write("# System Log\n\n## Activity Log\n\n[System activities will be recorded here]")
                # For other log files, we'll just create an empty file
                # (In this case, watcher_errors.log will be empty initially)
            
            print(f"Log rotation performed: {log_file_path} was {file_size} bytes, exceeded {MAX_FILE_SIZE} bytes.")
            print(f"Archived as: {backup_file_path}")
            print(f"Created new log file: {log_file_path}")
        else:
            print(f"Log file {log_file_path} is {file_size} bytes, within limit of {MAX_FILE_SIZE} bytes.")

if __name__ == "__main__":
    manage_logs()