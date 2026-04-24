import json
import os
from datetime import datetime

class Memory:
    def __init__(self, filepath="session_history.json"):
        self.filepath = filepath
        self.history = self.load_history()

    def load_history(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []

    def add_interaction(self, role, content, tool_results=None):
        entry = {
            "timestamp": datetime.now().isoformat(),
            "role": role,
            "content": content
        }
        if tool_results:
            entry["tool_results"] = tool_results
        
        self.history.append(entry)
        self.save_history()

    def get_full_context(self):
        # Format for LLM injection
        context = ""
        for entry in self.history[-15:]: # Keep last 15 for context window management
            context += f"[{entry['role'].upper()}]: {entry['content']}\n"
            if "tool_results" in entry:
                context += f"[SYSTEM_OBSERVATION]: {entry['tool_results']}\n"
        return context

    def save_history(self):
        with open(self.filepath, 'w') as f:
            json.dump(self.history, f, indent=4)

    def clear(self):
        self.history = []
        if os.path.exists(self.filepath):
            os.remove(self.filepath)
