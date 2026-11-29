# Load Python's built-in JSON tool
import json

# The tool (like a Nuke node that does one job)
def get_weather(location):
    return f"the weather in {location} is sunny with 22 degrees"

# Pretend this is what the model wrote (the "Action")
model_output = '{"action": "get_weather", "action_input": {"location": "Patna"}}'

# ACT: read the model's JSON request and run the real Python tool
request = json.loads(model_output)
if request["action"] == "get_weather":
    observation = get_weather(request["action_input"]["location"])

# OBSERVE: this real result goes back to the model
print("Observation:", observation)