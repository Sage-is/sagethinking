from sagethinking.pocketflow import Node, Flow
from sagethinking.core.sage import Sage
from sagethinking.core.llm import LLM
from sagethinking.abilities.base import ability
from sagethinking.lore.base import Lore
import re
import os

# Load .env manually for demo purposes (since python-dotenv is not installed)
if os.path.exists(".env"):
    with open(".env") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                if key not in os.environ:
                    os.environ[key] = value

# 1. Define a SageNode that adapts Sage capabilities to PocketFlow Node
class SageNode(Node):
    def __init__(self, sage: Sage):
        super().__init__()
        self.sage = sage
        
    def prep(self, shared):
        # Retrieve the relevant inquiry from shared state
        return shared.get("inquiry")

    def exec(self, inquiry):
        print(f"\n[{self.sage.name}] Thinking about: {inquiry}")
        return self.sage.think(inquiry)
    
    def post(self, shared, prep_res, exec_res):
        print(f"[{self.sage.name}] Result: {exec_res}")
        shared["result"] = exec_res
        
        # Simple routing logic: if result looks positive, go to "success", else "retry"
        if "error" in exec_res.lower() or "not found" in exec_res.lower():
            return "retry"
        return "success"

# 2. Define Sage Abilities (Standard Sagethinking)
@ability(
    name="check_database",
    description="Checks the internal database for specific topics.",
    usage_example="I will use the check_database ability with topic='pricing'."
)
def check_database(topic: str):
    data = {
        "pricing": "Our standard plan is $10/month.",
        "features": "We offer AI-powered thinking."
    }
    return data.get(topic.lower(), "Topic not found/Error.")

# 3. Setup Entities
llm = LLM()
lore = Lore()

# Initialize Sage
researcher = Sage(
    name="Researcher",
    llm=llm,
    abilities=[check_database],
    lore=lore
)

# 4. Create the Flow
# Node 1: Research
research_node = SageNode(researcher)

# Node 2: Success Handler (Simple formatting)
class FormatterNode(Node):
    def exec(self, _):
        print("\n[System] Formatting final response...")
        return "Process completed successfully."

# Node 3: Error Handler
class EscalationNode(Node):
    def exec(self, _):
        print("\n[System] Escalating to human support due to failure...")
        return "Process failed."

# Build Graph
# Research --(success)--> Formatter
# Research --(retry)--> Escalation
# (Also using PocketFlow's retry mechanism on the node itself if we wanted)

research_node - "success" >> FormatterNode()
research_node - "retry" >> EscalationNode()

flow = Flow(start=research_node)

# 5. Execute
print("--- Test 1: Successful Query ---")
shared_state_1 = {"inquiry": "What is the pricing?"}
flow.run(shared_state_1)

print("\n--- Test 2: Failed Query ---")
shared_state_2 = {"inquiry": "What is the roadmap?"} # Will trigger 'not found' -> 'retry'
flow.run(shared_state_2)
