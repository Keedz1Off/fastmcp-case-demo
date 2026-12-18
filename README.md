# FastMCP / MCP Python SDK

Stefan Somin's case study of a known client error-handling issue.

**Expected behavior.** A rejected tool call gives the client an error and leaves the tool uncalled.

```mermaid
flowchart LR
    Denied["Server rejects tool call"]
    Denied --> Before["Original SDK"] --> Wait["Client still waiting after two seconds"]
    Denied --> After["Proposed upstream fix"] --> Error["Client receives expected error within two seconds"]
```

The same regression check ran on both versions. The server rejected the call in both runs. The comparison confirmed delivery of the expected error within the observation window after the proposed change.

Stefan ran the comparison and checked the observations. The change came from the upstream SDK project. The result covers this error-handling scenario.

[MatrixBound Demo](https://github.com/Keedz1Off/MatrixBound-demo)
