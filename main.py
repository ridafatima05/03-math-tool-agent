from agents import Runner, set_tracing_disabled
from my_agents.math_agent import math_agent

# Disable tracing for cleaner output
set_tracing_disabled(True)

# Run the agent synchronously
result = Runner.run_sync(
    starting_agent=math_agent,
    input="What is 5 + 7?"
)

# Print the agent's final output
print("\n=== Agent Response ===")
print(result.final_output)