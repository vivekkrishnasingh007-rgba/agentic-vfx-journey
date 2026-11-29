# Week 2 Day 7: Offline Dummy Agent Notes

- What the model does: -> Thinks through the request, decides which tool is needed, and outputs a JSON action request (it does not fetch real data itself).
- What my Python code does: -> Reads the JSON request, runs the `get_weather` function as a tool, and passes the result back to the model.
- Why the real tool result matters: -> Because the tool is the only part connected to real data or software to execute the user's actual request, replacing guesses with facts.
- Why the notebook stops the model before "Observation": -> Because if it doesn't stop, the model will keep generating text and hallucinate a fake answer instead of waiting for Python to run the real tool.