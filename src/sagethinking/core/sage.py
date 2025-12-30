from typing import List, Dict, Any, Optional
from sagethinking.abilities.base import Ability
import re

class Sage:
    """
    A Sage is a wise entity that plans and organizes thinking using 
    natural language and available abilities.
    """
    def __init__(
        self, 
        name: str, 
        llm: Any, # The LLM wrapper, conceptually the Logos
        abilities: List[Ability] = None,
        lore: Optional[Any] = None
    ):
        self.name = name
        self.llm = llm # This is where the Sage connects an inference from the Logos or LLM
        self.abilities = {a.name: a for a in abilities} if abilities else {}
        self.lore = lore if lore else None # Placeholder for Lore integration

    def add_ability(self, ability: Ability):
        self.abilities[ability.name] = ability

    def _format_abilities_for_prompt(self) -> str:
        if not self.abilities:
            return "I currently have no specific abilities beyond my own reasoning."
        
        defs = [a.get_natural_language_definition() for a in self.abilities.values()]
        return "I have the following abilities available to me:\n\n" + "\n---\n".join(defs)

    def think(self, inquiry: str, max_turns: int = 5) -> str:
        """
        The core thinking process of the Sage, allowing for iterative thought and ability use.
        """
        lore_context = self.lore.get_as_text() if self.lore else ""
        
        system_prompt = f"""You are {self.name}, a Sage. 
Your goal is to provide wise and helpful responses to inquiries.
You think in steps and can use your abilities when needed.

{self._format_abilities_for_prompt()}

{lore_context}

When you decide to use an ability, state your intention clearly in natural language.
For example: 'I will use the calculate_math ability with expression="2 + 2".'
After you state your intention, the result of the ability will be provided to you.
Continue your thinking until you have a final answer.
"""
        history = [{"role": "user", "content": inquiry}]
        
        for _ in range(max_turns):
            # Generate the next step of thought by connecting an inference from the Logos or LLM
            response = self.llm.generate(system_prompt, self._format_history(history))
            history.append({"role": "assistant", "content": response})
            
            # Check for ability calls
            ability_call_pattern = r"I will use the (\w+) ability with (.+)\."
            match = re.search(ability_call_pattern, response)
            
            if match:
                ability_name = match.group(1)
                args_str = match.group(2)
                
                if ability_name in self.abilities:
                    kwargs = {}
                    # Basic parsing for key="value" or key='value'
                    arg_matches = re.findall(r'(\w+)=["\'](.+?)["\']', args_str)
                    for k, v in arg_matches:
                        kwargs[k] = v
                    
                    # Execute the ability
                    try:
                        ability_result = self.abilities[ability_name](**kwargs)
                    except Exception as e:
                        ability_result = f"Error executing ability: {str(e)}"
                    
                    # Add the result to history and continue
                    history.append({"role": "user", "content": f"Ability Result: {ability_result}"})
                else:
                    history.append({"role": "user", "content": f"Error: Ability '{ability_name}' not found."})
            else:
                # No ability call found, assume this is the final answer
                if self.lore:
                    self.lore.record("user", inquiry)
                    self.lore.record("assistant", response)
                return response
        
        final_answer = history[-1]["content"]
        if self.lore:
            self.lore.record("user", inquiry)
            self.lore.record("assistant", final_answer)
        return final_answer

    def _format_history(self, history: List[Dict[str, str]]) -> str:
        formatted = ""
        for msg in history:
            prefix = "Inquiry: " if msg["role"] == "user" else "Sage: "
            formatted += f"{prefix}{msg['content']}\n\n"
        return formatted.strip()
