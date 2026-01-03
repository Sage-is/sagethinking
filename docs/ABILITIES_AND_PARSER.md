# How Abilities and the Parser Work

This document explains how **Sage-Thinking** implements Natural Language Tools (NLT), a research-backed approach that improves tool-calling accuracy by on average **18.4 percentage points** and reduces token usage by on average **31%** compared to traditional JSON-based tool schemas.

> [!IMPORTANT]
> This approach is based on the research paper:  
> **"Natural Language Tools: A Natural Language Approach to Tool Calling In Large Language Agents"**  (Reid T. Johnson, Michelle D. Pain, Jordan D. West, 2025)
> [https://arxiv.org/abs/2510.14453](https://arxiv.org/abs/2510.14453)

---

## The Problem with Traditional Tool Calling

Most LLM frameworks (LangChain, OpenAI function calling, etc.) require tools to be defined using **rigid and verbose JSON schemas**:

```json
{
  "name": "get_weather",
  "description": "Get current weather",
  "parameters": {
    "type": "object",
    "properties": {
      "location": {"type": "string"},
      "units": {"type": "string", "enum": ["celsius", "fahrenheit"]}
    },
    "required": ["location"]
  }
}
```

Research shows this approach has significant drawbacks:

| Problem | Impact |
|---------|--------|
| **Format burden** | Models must juggle understanding the query AND conforming to JSON syntax, reducing accuracy by up to 27% |
| **Task interference** | The model handles tool selection, parameter extraction, format compliance, and response generation simultaneously |
| **Token overhead** | JSON schemas consume context window space, degrading performance as context grows |

---

## How Sage-Thinking Solves This

### Natural Language Ability Definitions

Instead of JSON, abilities are defined in **plain English**:

```python
@ability(
    name="calculate_savings_goal",
    description="Figures out how much you need to save each month to reach a financial goal.",
    usage_example="I will use the calculate_savings_goal ability with goal_amount='5000', months='12'."
)
def calculate_savings_goal(goal_amount: str, months: str, current_savings: str = "0"):
    # Implementation here
    pass
```

When presented to the LLM, this becomes:

```text
Ability: calculate_savings_goal
Description: Figures out how much you need to save each month to reach a financial goal.
Parameters:
- goal_amount (str): required
- months (str): required
- current_savings (str): 0
Usage Example: I will use the calculate_savings_goal ability with goal_amount='5000', months='12'.
```

This reads like **natural English instructions**, not specialized programming syntax.  This presentation is more concise and clear. Additionally, Natural Language Tools make it easier for people with limited coding abilities to review and participate in the creative development of tools and applications. In.

---

### The Parser: Simple Pattern Matching

The Sage's parser uses a straightforward Regular Expression (Regex) pattern to detect ability calls:

```python
ability_call_pattern = r"I will use the (\w+) ability with (.+)\."
```

When the LLM decides to use an ability, it generates a sentence like:

```text
I will use the calculate_savings_goal ability with goal_amount='5000', months='12'.
```

The parser then uses Regex and:
1. Extracts the ability name (`calculate_savings_goal`)
2. Extracts the arguments (`goal_amount='5000', months='12'`)
3. Executes the ability function
4. Returns the result to the conversation

### Why This Works So Well

```mermaid
flowchart TD
    A[User Inquiry] --> B[Sage Thinking]
    B --> C{Is an ability needed?}
    C -->|Yes| D["I will use the X ability with the_input='infered information'"]
    D --> E[Parser Extracts Call]
    E --> F[Execute Ability]
    F --> G[Return Result]
    G --> B
    C -->|No| H[I will provide the User the Final Response]
```

The [NLT paper](https://arxiv.org/abs/2510.14453) identifies five mechanisms that explain the performance gains:

| Mechanism                  | Explanation                                                                                                                                                                                                                 |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Reduced format burden**  | Models don't spend capacity on JSON syntax compliance                                                                                                                                                                       |
| **Reduced task burden**    | Tool selection is a natural part of the response, not a separate structured task                                                                                                                                            |
| **Training alignment**     | Large Language Models are trained on natural language, so NLT leverages existing strengths, only a small portioning of LLM training data is JSON and fine tuning them to focus on JSON detracts from their other abilities. |
| **Explicit consideration** | The model naturally considers which abilities fit the context                                                                                                                                                               |
| **Lower token overhead**   | No JSON schema means more room for actual reasoning                                                                                                                                                                         |

---

## Example: The Full Flow

Here's how a Sage agent processes an inquiry using Sage Thinking:

### Step 1: User asks a question
```text
"I make $3,500 per month. How should I split my money?"
```

### Step 2: Our Sage Agent receives abilities in natural language
```text
I have the following abilities available to me:

Ability: budget_breakdown
Description: Creates a simple budget based on the 50/30/20 rule.
Usage Example: I will use the budget_breakdown ability with monthly_income='4000'.
---
Ability: calculate_savings_goal
Description: Figures out how much you need to save each month to reach a goal.
Usage Example: I will use the calculate_savings_goal ability with goal_amount='5000', months='12'.
```

### Step 3: LLM generates a natural language call to an ability
Our Sage Agent "thinks" about its abilities and the user's input. It then chooses to use an ability and specifies what input to provide as argument(s). 
```text
I will use the budget_breakdown ability with monthly_income='3500'.
```

In this case our Sage Agent inferred that they should use the `budget_breakdown` ability with  `3500` as the `monthly_income` based on our user's input.

### Step 4: Parser extracts the ability call

The parser scans the "ability call" for the pattern `I will use the X ability with ...`:

> [!NOTE] 
> In this example, values are hard-coded for the sake of simplicity. In real-world scenarios, the values are extracted from user input and LLMs' responses.

```python
import re # We import the `re` module so we can use "regular expressions" to extract the ability name and input arguments from our Sage Agent's ability call.

# In this example we have the following ability call
ability_call = "I will use the budget_breakdown ability with monthly_income='3500'."

# The regex pattern "I will use the (\w+) ability with (.+)\." This pattern matches the ability call and extracts the ability name and input arguments.
pattern = r"I will use the (\w+) ability with (.+)\."
match = re.search(pattern, ability_call) 
# We use the `re.search` function to match the patterns in the ability call.

ability_name = match.group(1)  # "budget_breakdown"
args_string = match.group(2)   # "monthly_income='3500'"
```

### Step 5: Parser triggers the ability

Once the ability and input argument(s) are extracted, the parser calls the matching ability function:

```python
# Parse argument(s) from the string
arg_matches = re.findall(r"(\w+)='(.+?)'", args_string)
kwargs = {key: value for key, value in arg_matches}
# In this example, kwargs = {"monthly_income": "3500"} as we only have one input argument. 
# kwargs is a special type of "dictionary" of "key-value pairs" where a "key" is the name of the input argument and a "value" is the value of said input argument.

# Call the ability
result = abilities[ability_name](**kwargs) # We call the ability with the extracted input arguments.
```

### Step 6: Result returned to our Sage Agent

The ability executes and returns its result:

```text
Budget Breakdown for $3,500.00/month:

NEEDS (50%): $1,750.00
WANTS (30%): $1,050.00
SAVINGS (20%): $700.00
```

This result is added back to the conversation history, and our Sage Agent continues thinking until it produces a final response.

---

## Key Research Findings

The [NLT paper](https://arxiv.org/html/2510.14453v1) tested 10 frontier models across 6,400 trials:

| Metric | Improvement |
|--------|-------------|
| **Tool-call accuracy** | +18.4 percentage points |
| **Open-weight models** | +26.1 percentage points |
| **Closed-weight models** | +10.6 percentage points |
| **Token usage** | -31.4% reduction |

>[!IMPORTANT] Use of Natural Language Tooling increases accuracy while reducing costs. 
> A boost of 26.1% in tool-call accuracy is significant, especially as it **increases the quality** of results for inexpensive open-weight models to be better than closed-weight models! 
> 
> Moreover, a **1/3rd** reduction in token usage is significant as it means less tokens are used, resulting in a further 31.4% **cost reduction** in the costs! 

> "The Natural Language Tools approach suggests that programmatically structured outputs have been a significant but under appreciated bottleneck in tool calling performance."  
> — [Natural Language Tools, Section 7](https://arxiv.org/html/2510.14453v1#S7)

---

## Why This Matters for Non-Programmers

On top of the significant cost savings of using a Natural Language Tooling approach, there are other additional benefits. Where traditional tool calling requires developers to write complex JSON schemas, with Sage Thinking, non-programmers can:

- Define abilities using simpler plain English descriptions
- Hook in the `@ability` decorator to handle complex technical wiring
- Avoid JSON syntax, as the Ability Parser interprets natural language calls
- Focus on creative AI inference and not code syntax 

This makes AI agents more **accessible** and more **accurate**.

---

## References

1. **Natural Language Tools (NLT) Paper**  
   *"Natural Language Tools: A Natural Language Approach to Tool Calling In Large Language Agents"*  
   [https://arxiv.org/abs/2510.14453](https://arxiv.org/abs/2510.14453)

2. **Source Code**  
   - [abilities/base.py](file:///Users/somma/Downloads/sagethinking/src/sagethinking/abilities/base.py) - Ability class and decorator
   - [core/sage.py](file:///Users/somma/Downloads/sagethinking/src/sagethinking/core/sage.py) - Parser and thinking loop
