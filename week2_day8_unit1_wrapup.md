# Week 2 Day 8: Unit 1 Wrap-Up & smolagents Notes

- Unit 1 Final Quiz score: -> 90%
- Space duplication note: -> I skipped running the duplicated Space because its inference required paid usage. I read the smolagents code and understood how the @tool decorator exposes a Python function for an agent to use.
- What smolagents automates compared to Day 7's manual loop: -> It manages the agent’s run cycle: gives the task to the model, executes the agent’s action or tool call, feeds the result back as an observation, and repeats until it returns an answer. On Day 7, I wired those steps together manually. This automates the workflow during a run; it doesn’t mean the model retrains itself
- One VFX tool I could turn into a @tool function later: -> A Nuke shot-folder audit tool that scans for EXR sequences, checks for missing frames, and reports problems. Python could do the file checks, while an agent could decide what to inspect and summarize the results.