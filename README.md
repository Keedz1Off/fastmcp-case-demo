# FastMCP Permission Demo

Run a FastMCP client and server in one Python process. The server checks whether the caller can read a sample note before it runs `read_note`.

[Demo code](demo.py) · [Python tests](test_demo.py) · [Passing CI run](https://github.com/Keedz1Off/fastmcp-case-demo/actions/runs/50319572222)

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

I ran the same regression check against the original MCP Python SDK and a proposed change from upstream. The server rejected the call in both runs. The original client was still waiting after two seconds. The client received the expected error within that window with the proposed change. [MatrixBound Demo](https://github.com/Keedz1Off/MatrixBound-demo)
