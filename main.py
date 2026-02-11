import file_watcher
import task_processor
import plan_generator
import threading
import sys

def main():
    """
    Main interface for the Bronze Tier AI Employee system.
    
    This script allows you to interact with the system by accepting commands:
    - 'start watcher' to start monitoring the Inbox folder
    - 'process tasks' to process all tasks in Needs_Action folder
    - 'make a plan for tasks' to create a strategic plan for pending tasks
    - 'quit' to exit the system
    """
    
    print("Bronze Tier AI Employee System")
    print("Commands: 'start watcher', 'process tasks', 'make a plan for tasks', 'quit'")
    
    watcher_thread = None
    
    while True:
        command = input("\nEnter command: ").strip().lower()
        
        if command == "start watcher":
            # Start the file watcher in a separate thread so it doesn't block
            if watcher_thread and watcher_thread.is_alive():
                print("Watcher is already running!")
            else:
                watcher_thread = threading.Thread(target=file_watcher.file_watcher, daemon=True)
                watcher_thread.start()
                print("File watcher started. Monitoring Inbox folder...")
        
        elif command == "process tasks":
            print("Processing tasks...")
            task_processor.process_tasks()
            print("Tasks processed and moved to Done folder.")
        
        elif command == "make a plan for tasks":
            print("Making a plan for tasks...")
            plan_generator.make_plan_for_tasks()
            print("Plan created in the Plans folder.")
        
        elif command == "quit":
            print("Shutting down the system...")
            sys.exit(0)
        
        else:
            print("Unknown command. Available commands: 'start watcher', 'process tasks', 'make a plan for tasks', 'quit'")

if __name__ == "__main__":
    main()