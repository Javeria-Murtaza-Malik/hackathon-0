import subprocess
import time
import logging
from pathlib import Path
import psutil  # Note: This requires 'pip install psutil' but we'll implement a fallback too

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Define the processes to monitor
PROCESSES = {
    'file_watcher': ['python3', 'file_watcher.py'],
    'task_processor': ['python3', 'task_processor.py'],  # Placeholder - in real scenario this would be a daemon
    'log_manager': ['python3', 'log_manager.py']  # Placeholder - in real scenario this would run periodically
}

def is_process_running_by_cmdline(process_name, cmdline_parts):
    """
    Check if a process is running by matching command line parts.
    """
    for proc in psutil.process_iter(['pid', 'cmdline']):
        try:
            # Check if all parts of the command are in this process's command line
            cmdline = ' '.join(proc.info['cmdline'])
            if all(part in cmdline for part in cmdline_parts):
                logger.debug(f"Found {process_name} running with PID {proc.info['pid']}")
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            # Process disappeared or we don't have access, continue checking
            continue
    return False

def is_process_running_fallback(process_name, script_name):
    """
    Fallback method to check if a process is running using pgrep.
    """
    try:
        result = subprocess.run(['pgrep', '-f', script_name], 
                                capture_output=True, text=True, check=False)
        return result.returncode == 0
    except Exception:
        # If pgrep is not available, we'll assume the process is not running
        return False

def check_and_restart():
    """
    Check if monitored processes are running and restart them if needed.
    """
    for name, cmd in PROCESSES.items():
        script_name = cmd[-1]  # Get the script name from the command
        
        # Try using psutil first, fall back to pgrep if not available
        try:
            import psutil
            running = is_process_running_by_cmdline(name, cmd)
        except ImportError:
            # If psutil is not available, use the fallback method
            running = is_process_running_fallback(name, script_name)
        
        if not running:
            logger.warning(f'{name} is not running, restarting...')
            try:
                proc = subprocess.Popen(cmd)
                logger.info(f'Started {name} with PID {proc.pid}')
                
                # Optionally create a PID file (though this is less reliable for monitoring)
                pid_file = Path(f'/tmp/{name}.pid')
                pid_file.write_text(str(proc.pid))
                
                # Notify about the restart (in a real system, this might send an email or notification)
                logger.info(f'{name} was restarted successfully')
            except Exception as e:
                logger.error(f'Failed to restart {name}: {str(e)}')
        else:
            logger.debug(f'{name} is running normally')

def notify_human(message):
    """
    Placeholder function to notify a human about important events.
    In a real implementation, this might send an email, push notification, etc.
    """
    logger.info(f"HUMAN NOTIFICATION: {message}")

def main():
    """
    Main watchdog loop that continuously monitors processes.
    """
    logger.info("Starting watchdog process...")
    
    while True:
        try:
            check_and_restart()
            # Wait 60 seconds before the next check
            time.sleep(60)
        except KeyboardInterrupt:
            logger.info("Watchdog received interrupt signal, shutting down...")
            break
        except Exception as e:
            logger.error(f"Unexpected error in watchdog: {str(e)}")
            # Wait a bit before continuing to avoid rapid error loops
            time.sleep(10)

if __name__ == "__main__":
    main()