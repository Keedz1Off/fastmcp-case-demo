# FastMCP — Case Study Demo

A public case study of MCP error delivery, with a runnable tool-permission check. The demo runs a FastMCP client and server in one Python process.

[Demo code](demo.py) · [Python tests](test_demo.py) · [Passing CI run](https://github.com/Keedz1Off/fastmcp-case-demo/actions/runs/50324066469)

**Rule.** The server must reject a call without read permission before the tool executes.

```mermaid
flowchart LR
    Client["FastMCP client"] --> Permission{"Read permission?"}
    Permission -->|Yes| Tool["Tool runs once"] --> Note["Client gets the note"]
    Permission -->|No| Error["Client gets a permission error"]
```

## Run it

In a Python 3.12 virtual environment, run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python demo.py
python -m unittest -v
```

## What the tests check

- **Reader** receives the sample note. The tool records one call.
- **Guest** receives a permission error within two seconds. The tool records zero calls.

[`demo.py`](demo.py) sets read permission on the server for each scenario. [`test_demo.py`](test_demo.py) checks the client response and the tool's call log. [GitHub Actions](https://github.com/Keedz1Off/fastmcp-case-demo/actions) runs both tests.

## Case study

**Expected behavior.** When the server rejects a tool call, the client should get an error and the tool should stay uncalled.

**What went wrong.** With the original MCP Python SDK, the server rejected the call before tool execution. The client was still waiting at the two-second cutoff.

**What I verified.** I ran the same regression check against the original SDK and an upstream proposal. The proposal delivered the expected error within the observation window. The tool stayed blocked in both runs.

[MatrixBound Case Study Demos](https://github.com/Keedz1Off/MatrixBound-demo)
