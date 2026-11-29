# What each file does

| File | Purpose | What happens on failure |
| --- | --- | --- |
| app/hello_nim.py | One direct call to a Nemotron NIM | Raises the API error |
| app/mcp_server.py | Exposes search_policies and create_ticket over MCP | Agent cannot start without it |
| app/search.py | Ranks policies by embedding similarity | Falls back to keyword search |
| app/api.py | Public API; validates input and calls the agent | 422 for bad input, 502 if the agent fails |
| configs/workflow.yml | Model, tools and agent type | `nat validate` reports bad settings |
| configs/eval.yml | Workflow plus evaluators and profiler | Repeats model settings, so change both files |
| data/eval.json | 24 test questions with expected answers | |
| tests/ | Tests that need no API key | CI turns red |
| scripts/benchmark.py | Time to first token and output speed | Stops if the server sends no usage data |

## Experiment to try
Run the evaluation, then add a `system_prompt` under `workflow` telling the agent to
answer only from the policies and to say when they do not cover a question.

## Results
Not yet measured against a real model.
