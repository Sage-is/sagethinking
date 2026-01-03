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

        return f"""
If you have ${debt:,.2f}:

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
    print("=" * 70)
    print("Welcome to Your Personal Finance Sage!")
    print("=" * 70)

    # Question 1: Understanding budgets
    inquiry_1 = "I make $3,500 per month. Can you help me understand how I should split my money?"

    print(f"""
YOU: {inquiry_1}

PENNY:""")
    result_1 = financial_guidance(inquiry_1)
    print(result_1)

    # Question 2: Savings goal
    inquiry_2 = "That's helpful! I want to save $6,000 for an emergency fund. I have $800 saved already. If I follow your budget, how long will it take?"

    print(f"""

YOU: {inquiry_2}

PENNY:""")
    result_2 = financial_guidance(inquiry_2)
    print(result_2)

    # Question 3: Debt vs investing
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
