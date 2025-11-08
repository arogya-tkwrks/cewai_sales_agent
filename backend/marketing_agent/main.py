#!/usr/bin/env python
import warnings
from marketing_agent.crew import MarketingAgent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    
    user_input = """
    {
        website:https://www.bitlabs.in/jobs,
        Name: Bitlabs,
        Strategy: SEO
    }
    """
    crew_instance = MarketingAgent().crew()
    result = crew_instance.kickoff(inputs={"user_input": user_input})

    print("\n\n=== FINAL OUTPUT ===\n\n")
    print(result.final_output)

    # Optional: Inspect intermediate results
    print("\n--- STEP OUTPUTS ---")
    for step, output in crew_instance.tasks_results.items():
        print(f"\n[{step}]\n{output}\n")

if __name__ == "__main__":
    run()
