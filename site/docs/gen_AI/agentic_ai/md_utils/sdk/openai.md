# OpenAI SDK


# `draw_graph`
- Used to visualize the workflow (graph) of your agentic system.
- It does not execute your agents.
- Instead, it generates a diagram showing how agents, tools, handoffs, and other components are connected.
- This is especially useful when you're building multi-agent systems because it helps you understand and debug the execution flow.

```python
from agents.extensions.visualization import draw_graph

draw_graph(main_agent)
```
- This produces a graphical representation of the graph

