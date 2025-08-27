from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tools.math_tools import addition, subtract, multiply, division

# Define the primary Math Agent
# - Acts like a "Math Teacher" who explains problems step by step.
# - Uses tools for arithmetic operations and user data fetching.
math_agent = Agent(
    name="Math Teacher",
    instructions=(
        "You are a helpful and patient Math Teacher Assistant. "
        "Your job is to guide students in solving math problems, "
        "explaining each step clearly and in simple language."
        "just giving the final answer."
    ),
    model=GEMINI_MODEL,
    tools=[addition, subtract, multiply,division]
)
