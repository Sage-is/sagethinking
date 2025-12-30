from typing import Callable, Any, Dict, Optional
import inspect

class Ability:
    """
    A Sage's Ability represents a skill or capability defined in natural language.
    Unlike traditional tool definitions that use rigid JSON schemas, Abilities
    rely on clear, descriptive language to guide the LLM.
    """
    def __init__(
        self, 
        name: str, 
        description: str, 
        func: Callable,
        usage_example: Optional[str] = None
    ):
        self.name = name
        self.description = description
        self.func = func
        self.usage_example = usage_example

    def __call__(self, *args, **kwargs) -> Any:
        return self.func(*args, **kwargs)

    def get_natural_language_definition(self) -> str:
        """
        Returns a natural language description of the ability, including its
        purpose, parameters, and how to invoke it.
        """
        sig = inspect.signature(self.func)
        params = []
        for name, param in sig.parameters.items():
            param_type = param.annotation.__name__ if param.annotation != inspect.Parameter.empty else "any"
            params.append(f"- {name} ({param_type}): {param.default if param.default != inspect.Parameter.empty else 'required'}")
        
        param_str = "\n".join(params)
        definition = f"Ability: {self.name}\nDescription: {self.description}\n"
        if params:
            definition += f"Parameters:\n{param_str}\n"
        
        if self.usage_example:
            definition += f"Usage Example: {self.usage_example}\n"
        else:
            # Generate a default usage example
            example_args = ", ".join([f"{name}='value'" for name in sig.parameters.keys()])
            definition += f"To use this ability, say: 'I will use the {self.name} ability with {example_args}.'\n"
            
        return definition

def ability(name: str, description: str, usage_example: Optional[str] = None):
    """Decorator to easily create an Ability from a function."""
    def decorator(func: Callable):
        return Ability(name=name, description=description, func=func, usage_example=usage_example)
    return decorator
