from sagethinking.core.sage import Sage
from sagethinking.core.llm import LLM
from sagethinking.abilities.base import ability
from sagethinking.sequences.base import Sequence

# 1. Define some sage abilities
@ability(
    name="calculate_math",
    description="Solves mathematical expressions accurately.",
    usage_example="I will use the calculate_math ability with expression='(15 * 3) + 7'."
)
def calculate_math(expression: str):
    try:
        # In a real app, use a safer eval or a math library
        return eval(expression)
    except Exception as e:
        return f"Error: {str(e)}"

@ability(
    name="get_wisdom_quote",
    description="Provides a sage quote related to a specific topic.",
    usage_example="I will use the get_wisdom_quote ability with topic='patience'."
)
def get_wisdom_quote(topic: str):
    quotes = {
        "patience": "Patience is the companion of wisdom. - Saint Augustine",
        "knowledge": "The only true wisdom is in knowing you know nothing. - Socrates",
        "action": "The path to wisdom is paved with action, not just thought."
    }
    return quotes.get(topic.lower(), "Wisdom is found in the journey, not just the destination.")

# 2. Initialize the LLM (Conceptually the Logos)
llm = LLM()

# 3. Create a Sage
solon = Sage(
    name="Solon",
    llm=llm,
    abilities=[calculate_math, get_wisdom_quote]
)

# 4. Define a Sequence
def summarize_wisdom(text: str):
    return f"The Sage has spoken: {text}"

sage_sequence = Sequence(
    name="Wisdom Flow",
    steps=[solon, summarize_wisdom]
)

# 5. Execute the Sequence
inquiry = "I am trying to understand the value of patience in my work. Can you give me a quote about it and also calculate what 12% of 500 is for my project budget?"
print(f"Inquiry: {inquiry}\n")

result = sage_sequence(inquiry)
print(f"\nFinal Result:\n{result}")
