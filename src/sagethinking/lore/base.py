from typing import List, Dict, Any

class Lore:
    """
    Lore represents the accumulated knowledge and history of a Sage's interactions.
    It provides context and continuity, turning a series of interactions into a story.
    """
    def __init__(self):
        self.chronicles: List[Dict[str, str]] = []

    def record(self, role: str, content: str):
        """Records a new entry in the chronicles."""
        self.chronicles.append({"role": role, "content": content})

    def recall(self, limit: int = 10) -> List[Dict[str, str]]:
        """Recalls the most recent entries from the chronicles."""
        return self.chronicles[-limit:]

    def get_as_text(self, limit: int = 10) -> str:
        """Returns the lore as a formatted string for inclusion in a prompt."""
        recent = self.recall(limit)
        if not recent:
            return "There is no prior lore for this interaction."
        
        formatted = "The following lore has been recorded from our past interactions:\n\n"
        for entry in recent:
            prefix = "Inquiry: " if entry["role"] == "user" else "Sage: "
            formatted += f"{prefix}{entry['content']}\n\n"
        return formatted.strip()
