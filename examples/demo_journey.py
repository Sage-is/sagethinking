from sagethinking.core.sage import Sage
from sagethinking.core.llm import LLM
from sagethinking.abilities.base import ability
from sagethinking.sequences.base import Sequence
from sagethinking.lore.base import Lore

# 1. Define Sage Abilities
@ability(
    name="search_knowledge_base",
    description="Searches a sage knowledge base for information on a topic.",
    usage_example="I will use the search_knowledge_base ability with topic='ancient philosophy'."
)
def search_knowledge_base(topic: str):
    knowledge = {
        "stoicism": "Stoicism is a school of Hellenistic philosophy that teaches the development of self-control and fortitude.",
        "epicureanism": "Epicureanism is a system of philosophy based on the teachings of Epicurus, who advocated for a life of simple pleasures.",
        "virtue": "Virtue is moral excellence. In many sage traditions, it is the foundation of a good life."
    }
    return knowledge.get(topic.lower(), "No specific knowledge found on this topic, but wisdom can be found everywhere.")

@ability(
    name="calculate_growth",
    description="Calculates the growth of a value over time given a rate.",
    usage_example="I will use the calculate_growth ability with initial_value='100', rate='0.05', years='10'."
)
def calculate_growth(initial_value: str, rate: str, years: str):
    try:
        v = float(initial_value)
        r = float(rate)
        t = float(years)
        final_value = v * (1 + r)**t
        return f"The final value after {years} years at a rate of {rate} is {final_value:.2f}."
    except Exception as e:
        return f"Error in calculation: {str(e)}"

# 2. Setup the Sage Agent
llm = LLM()
lore = Lore()
sage = Sage(
    name="Solon the Wise",
    llm=llm,
    abilities=[search_knowledge_base, calculate_growth],
    lore=lore
)

# 3. Define a Sequence for a "Wisdom Journey"
def reflect_on_wisdom(text: str):
    return f"--- Reflection ---\n{text}\n--- End of Reflection ---"

wisdom_journey = Sequence(
    name="Wisdom Journey",
    steps=[sage, reflect_on_wisdom]
)

# 4. Run the Demo
print("=== Sagethinking Library Demo ===\n")

# Step 1: Initial Inquiry
inquiry1 = "Tell me about Stoicism and how it can help me grow my inner peace."
print(f"Inquiry 1: {inquiry1}")
result1 = wisdom_journey(inquiry1)
print(f"Sage's Response:\n{result1}\n")

# Step 2: Follow-up Inquiry (using Lore and another Ability)
inquiry2 = "That's helpful. Now, if I grow my inner peace by 10% every year, how much more peaceful will I be in 5 years starting from a base of 100 units of peace?"
print(f"Inquiry 2: {inquiry2}")
result2 = wisdom_journey(inquiry2)
print(f"Sage's Response:\n{result2}\n")

print("=== Demo Complete ===")
