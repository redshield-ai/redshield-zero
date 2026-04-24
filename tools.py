import subprocess
import shlex
import os

class Toolbox:
    def __init__(self):
        # List of forbidden keywords for basic security filtering
        self.blacklist = ["rm -rf", "mkfs", "dd if=/dev/zero", ":(){ :|:& };:", "chmod -R 777 /"]

    def execute_shell(self, command_str):
        """Executes a shell command and returns output."""
        # Pre-check for destructive commands
        for forbidden in self.blacklist:
            if forbidden in command_str:
                return f"Error: Command contains blocked string '{forbidden}' for security reasons."

        try:
            # Use shlex to handle execution safely
            args = shlex.split(command_str)
            result = subprocess.run(
                args,
                capture_output=True,
                text=True,
                timeout=30 # Timeout to prevent hanging
            )
            
            output = result.stdout
            if result.stderr:
                output += f"\nSTDERR: {result.stderr}"
            
            if not output.strip():
                return "Command executed successfully with no output."
                
            return output
        except subprocess.TimeoutExpired:
            return "Error: Command timed out after 30 seconds."
        except Exception as e:
            return f"Error executing command: {str(e)}"

    def write_file(self, filename, content):
        """Writes content to a file. Useful for creating exploit scripts or payloads."""
        try:
            with open(filename, 'w') as f:
                f.write(content)
            return f"Successfully wrote to {filename}"
        except Exception as e:
            return f"Error writing file: {str(e)}"

    def get_capability_definitions(self):
        """Returns a string describing available capabilities for the LLM prompt."""
        return """
AUTHORIZED CAPABILITIES:
- COMMAND: Execute any authorized linux command (e.g. nmap, gobuster, msfconsole, etc).
- WRITE_FILE: Create a file with specific content (syntax: `WRITE_FILE: filename | content`).
- SYSTEM_INFO: Get info about the current environment (whoami, hostname, uname -a).
"""
