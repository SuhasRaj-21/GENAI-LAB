from datetime import datetime, timezone
from collections import deque

class ConversationStore:
    def __init__(self, max_messages=24):
        self._sessions = {}
        self.max_messages = max_messages

    def get(self, session_id):
        if session_id not in self._sessions:
            self._sessions[session_id] = deque(maxlen=self.max_messages)
        return self._sessions[session_id]

    def add(self, session_id, role, content):
        self.get(session_id).append({
            "role": role,
            "content": content,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def clear(self, session_id):
        self._sessions.pop(session_id, None)

    def history(self, session_id):
        return list(self.get(session_id))
