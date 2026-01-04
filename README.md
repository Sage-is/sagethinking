# Sage Thinking: A Sage and Healthy Alternative to AI Chaining

**Version:** 0.1.0

**Author:** [Sage.is](http://Sage.is) Thinking Team ([https://sage.is/sage-thinking](https://sage.is/sage-thinking))  
**Date:** December 30, 2025

## 1. The Philosophy of Sage Thinking

Sage Thinking enables the creation of **Sage Agents** that plan and organize their thought processes through **Sequences. This helps them make** **sage designs and decisions**. This approach reframes the interaction with AI away from binding and control, emphasizing guidance and cultivation.

Sage Thinking is a Python library (sagethinking) developed on the belief that language plays a critical role, especially in designing *Large Language Model (LLM) applications*. Instead of terminology like “chaining,” “agents,” and “tools,” Sage Thinking uses language highlighting wisdom, collaboration, and natural intelligence.

This library is based on the research paper '[The Power of Natural Language Tooling (NLT).' It shows that using natural language specifications for tool interactions improves the accuracy, consistency, and efficiency of Large Language Model (LLM) applications.](https://arxiv.org/html/2510.14453v1)

## 2. Core Components: Moving away from Chaining to Creating

Our Sage Thinking library replaces the core metaphors of traditional LLM frameworks with terms that reflect a more organic, nature-inspired approach—like growth, cultivation, and development—as a metaphor for a wise, natural way to solve problems.

| Column 1 | Column 2 | Column 3 |
| --- | --- | --- |
| Sage Thinking | Traditional AI Terminology | Description |
| *Sage Agent* | *Agent* | The central intelligence that orchestrates the thinking process. A wise guide, not a mere executor. |
| *Sequence* | *Chain* | A structured, multi-step flow of thinking or a path to a solution. A journey, not a rigid link. |
| *Ability* | *Tool* | A capability or skill defined in natural language. An inherent power, not an external, cold instrument. An ability is a function that can be called by Sage Agents. These can be simple internal functions or connect to external tools, MCPs, or even other LLMs. |
| *Lore* | *Memory* | The accumulated knowledge and history of a Sage Agent’s interactions, providing context and continuity. |
| *Inquiry* | *User Prompt* | The input to the system, framed as a request for understanding or guidance. |
| *Logos (LLM)* | *LLM* | The underlying language model, viewed as a source of knowledge and linguistic intuition. |
| *Sage Flow* | *Graph* | Complex execution logic (retries, branching, parallelism) powered by **PocketFlow** integration. |
| *Interpreter* | *None* | The component that understands and executes Sage Agents’ natural language interactions. |


## 3. The Power of Natural Language Tooling (NLT)

The cornerstone of Sage Thinking is its use of **Natural Language Tooling (NLT)**. Instead of using rigid JSON-based tool schemas, we use clear and descriptive natural-language specifications. This makes tool interactions easier to understand and use.

This design choice is grounded in empirical research demonstrating that using natural language for tool-call guidance significantly improves LLM performance. Specifically, NLT has been shown to:

- **Improve Accuracy:** Increase tool-call accuracy by on average 18.5 percentage points.
- **Reduce Variance:** Decrease performance variance by up to 70%.
- **Increase Efficiency:** Reduce token overhead by approximately 31%. (Johnson et al., 2025)

**Natural Language Tools** let non-technical users define and use tools clearly. This broadens accessibility beyond programmers. For example, a user can write, 'Calculate my monthly savings goal to reach $2,000 in 8 months, starting with $300 saved.' The system interprets this directly—no coding needed. Unlike many 'no-code' methods that hide underlying logic, the natural language approach clarifies technical intent. It gives transparency, helps conceptual understanding, and ensures user agency throughout the interaction.

With Sage Thinking, **Sage Agents** present their **Abilities** to the **LLM—called the 'Logos,' from classical philosophy, which means rational discourse or reasoning. They use** natural-language definitions. Sage Agents then ask the LLM which **Ability** to use and how to invoke it. They generate a plain English sentence, which Sage’s internal **Interpreter parses**.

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

> **Why is there an** `**@**` **in @ability? The @ability syntax uses a Python** *decorator*. Think of a decorator as a wrapper that adds extra instructions to a function without rewriting the function itself. When you write `@ability` above your function, it tells Sage Agents about your function—its name, purpose, and usage.
> For more details on decorators, check out the [Python documentation](https://docs.python.org/3/glossary.html#term-decorator).

## 4. Sage Thinking Guide: Create **Your** First Sage Agent

This example demonstrates how to create a Sage Agent, assign Abilities, and guide them through a Sequence **while maintaining Lore, which serves as the agent’s background knowledge or memory.**

### Prerequisites

The library requires an OpenAI-compatible LLM for the `LLM` class.

### Example Code: `sagethinking_demo.py`

```python
# Personal Finance Sage: A Beginner-Friendly Example
# This example shows how Sage Thinking can help you make smarter money decisions

# ============================================================================
# Step 0: Import the Required Modules (https://sage.is/docs/libraries)
# ============================================================================

from sagethinking.core.sage import Sage
from sagethinking.core.llm import LLM
from sagethinking.abilities.base import ability
from sagethinking.sequences.base import Sequence
from sagethinking.lore.base import Lore

# ============================================================================
# Step 1: Define Your Sage's Abilities (What Can They Help You With?)
# ============================================================================

@ability(
    name="calculate_savings_goal",
    description="Figures out how much you need to save each month to reach a financial goal.",
    usage_example="I will use the calculate_savings_goal ability with goal_amount='5000', months='12', current_savings='500'."
)
def calculate_savings_goal(goal_amount: str, months: str, current_savings: str = "0"):
    """Calculate monthly savings needed to reach a goal."""
    try:
        goal = float(goal_amount)
        time = float(months)
        current = float(current_savings)
        
        remaining = goal - current
        monthly_needed = remaining / time
        
        return f"""To reach your goal of ${goal:,.2f} in {int(time)} months
(starting with ${current:,.2f}), you need to save ${monthly_needed:,.2f} per month."""
    except Exception as e:
        return f"I couldn't calculate that. Please check your numbers: {e}"


@ability(
    name="compare_payment_options",
    description="Compares paying off debt vs. investing to help make financial decisions.",
    usage_example="I will use the compare_payment_options ability with debt_amount='10000', interest_rate='0.18', investment_return='0.07'."
)
def compare_payment_options(debt_amount: str, interest_rate: str, investment_return: str):
    """Compare the cost of debt vs. potential investment returns."""
    try:
        debt = float(debt_amount)
        debt_rate = float(interest_rate)
        invest_rate = float(investment_return)
        
        debt_cost = debt * debt_rate
        invest_gain = debt * invest_rate
        difference = debt_cost - invest_gain
        
        if debt_rate > invest_rate:
            recommendation = f"Focus on paying off the debt first - you're losing ${difference:,.2f}/year by not doing so."
        else:
            recommendation = f"Consider investing - you could gain ${abs(difference):,.2f}/year more."
            
        return f"""If you have ${debt:,.2f}:

  - Debt costs you ${debt_cost:,.2f}/year at {debt_rate*100:.1f}% interest
  - Investing could earn ${invest_gain:,.2f}/year at {invest_rate*100:.1f}% returns
  - Net difference: ${abs(difference):,.2f}/year

My recommendation: {recommendation}"""
    except Exception as e:
        return f"I couldn't compare these options: {e}"


@ability(
    name="budget_breakdown",
    description="Creates a simple budget based on the 50/30/20 rule (needs/wants/savings).",
    usage_example="I will use the budget_breakdown ability with monthly_income='4000'."
)
def budget_breakdown(monthly_income: str):
    """Break down income using the 50/30/20 budgeting rule."""
    try:
        income = float(monthly_income)
        
        needs = income * 0.50
        wants = income * 0.30
        savings = income * 0.20
        
        return f"""Budget Breakdown for ${income:,.2f}/month:

NEEDS (50%): ${needs:,.2f}
    Housing, groceries, utilities, insurance, minimum debt payments

WANTS (30%): ${wants:,.2f}
    Dining out, entertainment, hobbies, subscriptions

SAVINGS (20%): ${savings:,.2f}
    Emergency fund, retirement, extra debt payments, investments"""
    except Exception as e:
        return f"I couldn't create a budget: {e}"


# ============================================================================
# Step 2: Create Your Personal Finance Sage
# ============================================================================

llm = LLM()
lore = Lore()

penny = Sage(
    name="Penny the Financial Sage",
    llm=llm,
    abilities=[calculate_savings_goal, compare_payment_options, budget_breakdown],
    lore=lore
)

# ============================================================================
# Step 3: Create a Sequence (A Multi-Step Conversation Flow)
# ============================================================================

def add_encouragement(text: str):
    """Add a motivational message after Penny's advice."""
    return f"""{text}

Remember: Every financial decision you make today shapes your tomorrow. You've got this!"""

financial_guidance = Sequence(
    name="Financial Guidance Flow",
    steps=[penny, add_encouragement]
)

# ============================================================================
# Step 4: Have a Conversation with Your Sage!
# ============================================================================

if __name__ == "__main__":
    print("======================================================================")
    print("                Welcome to Your Personal Finance Sage!                ")
    print("======================================================================")

    inquiry_1 = "I make $3,500 per month. Can you help me understand how I should split my money?"

    print(f"""
YOU: {inquiry_1}

PENNY:""")
    result_1 = financial_guidance(inquiry_1)
    print(result_1)

    inquiry_2 = "That's helpful! I want to save $6,000 for an emergency fund. I have $800 saved already. If I follow your budget, how long will it take?"

    print(f"""

YOU: {inquiry_2}

PENNY:""")
    result_2 = financial_guidance(inquiry_2)
    print(result_2)

    inquiry_3 = "One more question - I have $5,000 in credit card debt at 19% interest. Should I focus on paying that off or start investing in index funds that might return 8% per year?"

    print(f"""

YOU: {inquiry_3}

PENNY:""")
    result_3 = financial_guidance(inquiry_3)
    print(result_3)

    print("""
======================================================================
Thanks for consulting with Penny! Check back anytime for guidance.
======================================================================""")
```

### Demonstrating Sage Thinking’s Philosophy in Practice



The following demo output illustrates how Sage Agents, guided by the core philosophy of Sage Thinking, leverage natural language tooling (NLT) to facilitate ability calls such as 'budget_breakdown' and 'calculate_savings_goal.' This process exemplifies the library’s commitment to intuitive, wisdom-centric interaction. Additionally, the demo demonstrates the preservation of conversational context through Lore, a framework within Sage Thinking that maintains and references prior exchanges. This approach further connects the practical output to the underlying principles of guidance, collaboration, and natural intelligence that define Sage Thinking.

The output demonstrates our Sage Agent’s ability to use NLT to call abilities like `budget_breakdown` and `calculate_savings_goal`, while maintaining the context of the conversation through **Lore**.

```
======================================================================
                Welcome to Your Personal Finance Sage!                
======================================================================

YOU: I make $3,500 per month. Can you help me understand how I should split my money?

PENNY:
With a monthly income of $3,500, the 50/30/20 rule provides a balanced framework to manage your finances effectively. Here is how you can allocate your income:

**1. NEEDS (50%) - $1,750.00**
This portion is dedicated to your essential expenses. It ensures your basic necessities are covered before anything else. This includes:
*   Housing (rent or mortgage)
*   Groceries
*   Utilities (electricity, water, internet)
*   Insurance premiums
*   Minimum debt payments

**2. WANTS (30%) - $1,050.00**
This category allows for flexibility and enjoyment. It covers non-essential expenses that enhance your lifestyle, such as:
*   Dining out
*   Entertainment and hobbies
*   Subscriptions (streaming services, magazines)
*   Personal shopping

**3. SAVINGS (20%) - $700.00**
This is the most critical part for building long-term financial security. Allocating this amount every month allows you to:
*   Build an emergency fund
*   Contribute to retirement accounts
*   Make extra debt payments (to pay off loans faster)
*   Invest for your future goals

By sticking to this split, you ensure that your needs are met, you have room to enjoy life, and you are consistently building a financial cushion. Does this breakdown feel manageable for your current situation?

Remember: Every financial decision you make today shapes your tomorrow. You've got this!


YOU: That's helpful! I want to save $6,000 for an emergency fund. I have $800 saved already. If I follow your budget, how long will it take?

PENNY:
Based on the budget we discussed, where you allocate 20% of your $3,500 monthly income to savings, you are setting aside **$700 per month**.

To determine how long it will take to reach your $6,000 goal, let's look at the numbers:

1.  **Goal Amount:** $6,000
2.  **Current Savings:** $800
3.  **Remaining Amount Needed:** $6,000 - $800 = **$5,200**

Now, we divide the remaining amount by your monthly savings contribution:
$5,200 / $700 ≈ **7.4 months**

So, if you stick to this budget, it will take you approximately **7 and a half months** to fully fund your emergency fund. This is a fantastic timeline for building financial security!

Remember: Every financial decision you make today shapes your tomorrow. You've got this!


YOU: One more question - I have $5,000 in credit card debt at 19% interest. Should I focus on paying that off or start investing in index funds that might return 8% per year?

PENNY:
Based on the comparison, the numbers paint a very clear picture. You should prioritize paying off your credit card debt before you start investing.

Here is the reasoning behind this recommendation:

**1. The Math Favors Debt Repayment**
As the calculation shows, your debt is growing at 19% annually ($950 per year), while your investments would only grow at an estimated 8% ($400 per year). By focusing on investing now, you would effectively be losing $550 a year. It is mathematically impossible to come out ahead in this scenario unless your investment returns were significantly higher than 19%, which is extremely risky and unlikely to sustain.

**2. A Guaranteed Return vs. A Risky Return**
Paying off debt with 19% interest is equivalent to getting a **guaranteed 19% return on your money**. There is no stock market index fund that can promise you that kind of return without significant risk. When you pay off the debt, you stop the bleeding immediately.

**3. Psychological Benefit**
Being free of high-interest debt provides peace of mind and frees up your monthly cash flow. Once that $5,000 is gone, the money you were putting toward minimum payments (and extra payments) can be redirected entirely toward your investment goals.

**My Suggestion:**
Since you are already planning to save $700 a month based on your budget, I recommend directing the bulk of that "Savings" category toward this credit card debt. Once the debt is cleared, you can then pivot that $700 toward investing in those index funds and building your wealth much faster.

Does this strategy make sense to you?

Remember: Every financial decision you make today shapes your tomorrow. You've got this!

======================================================================
Thanks for consulting with Penny! Check back anytime for guidance.
======================================================================
```

## 5. Advanced: Graph Execution with PocketFlow



Sage Thinking integrates PocketFlow, a minimalist, flexible graph-based execution engine that facilitates advanced conversational workflows. The inclusion of PocketFlow aligns with Sage Thinking's philosophy by providing a structural foundation for implementing wisdom-centric, adaptive reasoning processes. In practice, PocketFlow enables the creation of intricate execution graphs that support advanced features such as retries, conditional branching, and parallel execution, thereby overcoming the limitations of traditional linear Sequences. This functionality enables developers to build conversational agents that dynamically adapt their responses to real-time user input and dialogue context. For instance, PocketFlow can be used to automate error recovery when a step fails (via retries), handle diverse scenarios with conditional logic, or execute multiple reasoning steps in parallel. Users encapsulate Sage Agents within PocketFlow Nodes, with each Node representing a discrete computational or conversational function, and combine these Nodes into Flows that facilitate adaptive, responsive dialogue management tailored to complex user needs. This integration therefore enhances the flexibility, robustness, and relevance of conversational agents created with Sage Thinking. (PocketFlow: A minimalist LLM framework in just 100 lines of code, 2023)



Below is an example illustrating how to incorporate PocketFlow within a Sage Thinking application:



```python

from sagethinking.pocketflow import Node, Flow

# Define a SageNode by wrapping a Sage Agent
class SageNode(Node):

    def __init__(self, sage):
        super().__init__()
        self.sage = sage
    
    def exec(self, inquiry):
        return self.sage.think(inquiry)

# Instantiate SageNodes and construct a flow
penny_node = SageNode(penny)

# Example: A simple flow that routes inquiries
financial_flow = Flow(
    nodes=[penny_node],
    edges=[(penny_node,)]  # Define connections for sequential or conditional logic

)



# Execute the flow with a sample inquiry
result = financial_flow.exec('How should I allocate my salary between saving and paying debts?')

print(result)

```



This demonstrates how PocketFlow can be leveraged to embed Sage Agents with reusable nodes and organize them into complex decision graphs. Such graphs enable flexible, maintainable development of intelligent agents. With PocketFlow Sage Agents can better process user queries through multi-step, adaptive workflows. Sage Thinking utilizes PocketFlow to support complex workflows that require multiple retries, conditional branching, and parallel execution.

You can import PocketFlow components directly from the library:

```python
from sagethinking.pocketflow import Node, Flow

# Wrap a Sage in a Node for graph execution
class SageNode(Node):
    def __init__(self, sage):
        super().__init__()
        self.sage = sage
    
    def exec(self, inquiry):
        return self.sage.think(inquiry)
```

This allows you to build sophisticated “Sage Flows” that go beyond simple linear Sequences.

## 6. Configuration

Configure your LLM connection using a `.env` file (see `.env.example`).

```bash
# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-5

# OpenRouter / Ollama / Others
# OPENAI_BASE_URL=https://openrouter.ai/api/v1
# LLM_MODEL=anthropic/claude-3.5-sonnet
```

## 7. Licensing and Patents

This project is licensed under the **Apache License, Version 2.0.** **Why Apache 2.0?**

We chose the Apache 2.0 license to ensure **Sage Thinking** is a reliable standard for both open-source collaboration and commercial applications. It provides legal clarity and safety that simple “permissive” licenses often lack.

- **Seamless Integration**: You can use `sagethinking` in your open-source (MIT, GPL, AGPL) projects OR in proprietary, commercial software without being forced to open-source your own code.
- **Patent Protection**: Unlike the MIT license, Apache 2.0 includes an explicit patent grant. This means that contributors to this project grant you a patent license to use their contributions. This protects you and your organization from patent litigation from contributors.

### Compatibility

- **GPL/AGPL Compatible**: You can safely use this library in projects licensed under GPL v3 or AGPL v3.
- **Commercial Friendly**: You can build closed-source commercial agents and applications on top of this library.

## References

[1] ArXiv. (2025). *Natural Language Tools (NLT): Improving Tool-Call Accuracy and Efficiency in Large Language Models*. [https://arxiv.org/abs/2510.14453](https://arxiv.org/abs/2510.14453)

## 8. Development & Contributing

### Setup

We use `uv` for dependency management and `make` for automation. We also recommend `pyenv` for managing Python versions (this project uses Python 3.12).

1. **Install dependencies**:

```bash
make install
```

1. This will set up a virtual environment and install all necessary packages.
2. **Run Examples**:

```bash
make test
```

### Running Specific Demos

To run the included demos, use `uv run` to ensure all dependencies are loaded correctly:

**Weather Activity Advisor:**

```bash
uv run examples/demo_pocketflow_weather.py
```

**Basic PocketFlow Demo:**

```bash
uv run examples/demo_pocketflow.py
```

### Workflow with `pyenv` + `uv`

This project includes a `.python-version` file (set to 3.12).

- If you use `pyenv`, it will automatically select the correct Python version.
- `uv` will automatically respect this file and use the corresponding Python version for the project environment.

### Publishing

To publish a new version to PyPI, please refer to [PUBLISHING.md](PUBLISHING.md).  


