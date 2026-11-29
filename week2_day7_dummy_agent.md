# Week 2 Day 7: Offline Dummy Agent Notes

- What the model does: -> Decides which tool is needed and writes a JSON action request (it does not fetch real data itself).
- What my Python code does: -> Runs a function(get_weather) which work as a tool for the model
- Why the real tool result matters: -> Because tool is the only part where it executes user"s actual demand
- Why the notebook stops the model before "Observation": -> Because some or mostly Model gives fabricate or hallucinates answers, So Model should start Observation only after python programs runs its function or tool.