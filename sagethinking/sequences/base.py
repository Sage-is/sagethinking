from typing import List, Callable, Any

class Sequence:
    """
    A Sequence is a sage alternative to a chain. It represents a 
    structured flow of thinking or a series of steps to achieve a goal.
    """
    def __init__(self, name: str, steps: List[Callable]):
        self.name = name
        self.steps = steps

    def execute(self, initial_input: Any) -> Any:
        """
        Executes the sequence of steps, passing the output of one 
        step as the input to the next.
        """
        current_value = initial_input
        for step in self.steps:
            if hasattr(step, 'think'): # If it's a Sage
                current_value = step.think(current_value)
            else:
                current_value = step(current_value)
        return current_value

    def __call__(self, initial_input: Any) -> Any:
        return self.execute(initial_input)
