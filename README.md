# Sagethinking: A Sage and Healthy Alternative to AI Chaining

**Version:** 0.1.0

**Author:** Sage.is Thinking Team (https://sage.is/sage-thinking)
**Date:** December 30, 2025

## 1. The Philosophy of Sage Thinking

Sage thinking enables the creation of **Sage Agents** that plan and organize their thought processes through **Sequences**, making **sage designs and decisions**. This approach reframes the interaction with AI from one of binding and control to one of guidance and cultivation.

Sage thinking is a python library founded on the principle that **language matters**, especially in the design of Large Language Model (LLM) applications. We reject the mechanistic and oppressive terminology of "chaining" "agents" and "tools" in favor of a lexicon that promotes wisdom, collaboration, and natural intelligence.

This library is based on the research papers [1] and [2].

## 2. Core Components: From Chaining to Cultivation

The Sage thinking library replaces the core metaphors of traditional LLM frameworks with terms that reflect a more organic and wise approach to problem-solving.

| Traditional Terminology | Sage Thinking Terminology | Description |
| :--- | :--- | :--- |
| **Agent** | **Sage Agent** | The central intelligence that orchestrates the thinking process. A wise guide, not a mere executor. |
| **Chain** | **Sequence** | A structured, multi-step flow of thinking or a path to a solution. A journey, not a rigid link. |
| **Tool** | **Ability** | A capability or skill defined in natural language. An inherent power, not an external, cold instrument. |
| **Memory** | **Lore** | The accumulated knowledge and history of a Sage's interactions, providing context and continuity. |
| **Prompt** | **Inquiry** | The input to the system, framed as a request for understanding or guidance. |
| **LLM** | **Logos (LLM)** | The underlying language model, viewed as a source of knowledge and linguistic intuition. |

## 3. The Power of Natural Language Tooling (NLT)

A cornerstone of Sagethinking is its reliance on **Natural Language Tooling (NLT)**, which replaces rigid, JSON-defined tool schemas with clear, descriptive natural language.

This design choice is grounded in empirical research, which demonstrates that using natural language for tool-call guidance significantly improves LLM performance [1]. Specifically, NLT has been shown to:

*   **Improve Accuracy:** Increase tool-call accuracy by up to 18 percentage points.
*   **Reduce Variance:** Decrease the variance in performance by up to 70%.
*   **Increase Efficiency:** Reduce token overhead by approximately 31%.

In Sagethinking, the **Sage** presents its **Abilities** to the **LLM** (conceptually the **Logos**) using their natural language definitions. The Sage then **connects an inference from the Logos or LLM** to decide which Ability to use and how to invoke it by generating a plain English sentence, which is then parsed by the Sage's internal **Interpreter**.

### The `Ability` Class

An `Ability` is defined by a function and a comprehensive natural language description.

```python
from sagethinking.abilities.base import ability

@ability(
    name="calculate_growth",
    description="Calculates the growth of a value over time given a rate.",
    usage_example="I will use the calculate_growth ability with initial_value='100', rate='0.05', years='10'."
)
def calculate_growth(initial_value: str, rate: str, years: str):
    # ... implementation ...
    pass
```

## 4. Usage Guide: Creating Your First Sage Agent

This example demonstrates how to instantiate a **Sage Agent**, equip them with **Abilities**, and guide them through a **Sequence** while maintaining **Lore**.

### Prerequisites

The library requires an OpenAI-compatible LLM for the `LLM` class.

### Example Code: `sagethinking_demo.py`

```python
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

# 2. Setup the Sage
llm = LLM()
lore = Lore()
solon = Sage(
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
    steps=[solon, reflect_on_wisdom]
)

# 4. Run the Demo
inquiry1 = "Tell me about Stoicism and how it can help me grow my inner peace."
result1 = wisdom_journey(inquiry1)
print(f"Inquiry 1: {inquiry1}\nSage's Response:\n{result1}\n")

inquiry2 = "That's helpful. Now, if I grow my inner peace by 10% every year, how much more peaceful will I be in 5 years starting from a base of 100 units of peace?"
result2 = wisdom_journey(inquiry2)
print(f"Inquiry 2: {inquiry2}\nSage's Response:\n{result2}\n")
```

### Output of the Demo

The output demonstrates the Sage's ability to use NLT to call the `search_knowledge_base` ability in the first inquiry and the `calculate_growth` ability in the second, all while maintaining the context of the conversation through **Lore**.

```
Inquiry 1: Tell me about Stoicism and how it can help me grow my inner peace.
Sage's Response:
--- Reflection ---
Stoicism is a school of Hellenistic philosophy that teaches the development of self-control and fortitude. This philosophy can help you grow your inner peace by focusing on what you can control—your thoughts and actions—and accepting what you cannot.
--- End of Reflection ---

Inquiry 2: That's helpful. Now, if I grow my inner peace by 10% every year, how much more peaceful will I be in 5 years starting from a base of 100 units of peace?
Sage's Response:
--- Reflection ---
Starting from 100 units of inner peace and growing at 10% each year, in 5 years you will reach approximately 161.05 units. This means your inner peace will have increased by about 61.05 units, reflecting a significant deepening of tranquility and well-being through steady practice and growth. May this steady ascent inspire you to continue nurturing your inner calm daily.
--- End of Reflection ---
```

## 5. Licensing and Patents

This project is licensed under the **Apache License, Version 2.0**.

### Why Apache 2.0?
We chose the Apache 2.0 license to ensure **Sagethinking** is a reliable standard for both open-source collaboration and commercial application. It provides legal clarity and safety that simple "permissive" licenses often lack.

*   **Seamless Integration**: You can use `sagethinking` in your open source (MIT, GPL, AGPL) projects OR in proprietary commercial software without being forced to open-source your own code.
*   **Patent Protection**: Unlike the MIT license, Apache 2.0 includes an explicit patent grant. This means that contributors to this project grant you a patent license to use their contributions. This protects you and your organization from patent litigation from contributors.

### Compatibility
*   **GPL/AGPL Compatible**: You can safely use this library in projects licensed under GPL v3 or AGPL v3.
*   **Commercial Friendly**: You can build closed-source commercial agents and applications on top of this library.

## References

[1] ArXiv. (2025). *Natural Language Tools (NLT): Improving Tool-Call Accuracy and Efficiency in Large Language Models*. [https://arxiv.org/abs/2510.14453](https://arxiv.org/abs/2510.14453)

## 6. Development & Contributing

### Setup
We use `uv` for dependency management and `make` for automation. We also recommend `pyenv` for managing Python versions (this project uses Python 3.12).

1.  **Install dependencies**:
    ```bash
    make install
    ```
    This will set up a virtual environment and install all necessary packages.

2.  **Run Examples**:
    ```bash
    make test
    ```

### Workflow with `pyenv` + `uv`
This project includes a `.python-version` file (set to 3.12).
*   If you use `pyenv`, it will automatically select the correct Python version.
*   `uv` will automatically respect this file and use the corresponding Python version for the project environment.

### Publishing
To publish a new version to PyPI, please refer to [PUBLISHING.md](PUBLISHING.md).
    ```bash
    make publish
    ```
