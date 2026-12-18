# FastMCP — Case Study Demo

A runnable permission check for a FastMCP tool and a recorded case study of MCP error delivery.

## Boundary graph

**Rule.** The server must check read permission before it runs `read_note`.

```mermaid
flowchart LR
    Rule(["Read permission"]) --- Reader((Reader))
    Rule --- Guest((Guest))
    Reader --> Note["Note returned · one tool call"]
    Guest --> Error["Permission error · zero tool calls"]
    class Rule boundary
    class Reader normal
    class Guest denied
    classDef boundary fill:#e0e7ff,stroke:#4f46e5,color:#111827,stroke-width:2px
    classDef normal fill:#dcfce7,stroke:#15803d,color:#14532d,stroke-width:2px
    classDef denied fill:#fce7f3,stroke:#be185d,color:#831843,stroke-width:2px
```

Both scenarios pass when the reply and the call count match the expected behavior. [Boundary matrix](MATRIX.md) · [Python tests](test_demo.py)

## Run it

Run these commands from the repository root in a Python 3.12 virtual environment.

```sh
python -m pip install -r requirements.txt
python demo.py
python -m unittest -v
```

## CI results

Open the summary of a run to see the response and tool-call count for each scenario. [GitHub Actions](https://github.com/Keedz1Off/fastmcp-case-demo/actions/workflows/checks.yml)

## Case study

**Expected behavior.** When the server rejects a tool call, the client should get an error and the tool should stay uncalled.

**What went wrong.** With the original MCP Python SDK, the server rejected the call before tool execution. The client was still waiting at the two-second cutoff.

**What I verified.** I ran the same regression check against the original SDK and an upstream proposal. The proposal delivered the expected error within the observation window. The tool stayed blocked in both runs.

[MatrixBound Case Study Demos](https://github.com/Keedz1Off/MatrixBound-demo)
