# Load the smolagents agent, tool decorator, and OpenAI-compatible model connector
from smolagents import CodeAgent, OpenAIModel, tool

# Turn a normal Python function into a Tool the AI agent can call (like a Nuke Gizmo)
@tool
def check_shot_status(shot_name: str) -> str:
    """
    Checks the render status and frame count of a VFX shot.

    Args:
        shot_name: The shot code, such as SH010 or SH020.
    """
    # Fake shot database for testing (never put real client/studio data here)
    shot_db = {
        "SH010": "Ready for comp | 80 frames | 24 fps",
        "SH020": "In ComfyUI cleanup | 150 frames | 25 fps",
        "SH030": "Approved | 95 frames | 24 fps",
    }
    # Return the matching shot info, or a "not found" message
    return shot_db.get(shot_name.upper(), f"Shot {shot_name} not found.")

# Connect to your free local Ollama server (no API credits or real key needed)
model = OpenAIModel(
    model_id="qwen2.5:7b",
    api_base="http://localhost:11434/v1",
    api_key="ollama",
)

# Create the agent and give it our VFX tool
agent = CodeAgent(tools=[check_shot_status], model=model)

# Ask the agent a question so it decides to call check_shot_status on its own
result = agent.run("What is the current status of shot SH030?")
print("\nFinal Agent Result:", result)