# FastMCP Boundary Matrix

**Rule.** `read_note` may run only when the server grants read permission.

- **Reader · normal action.** The client calls `read_note` with read permission. It gets the sample note. The tool records one execution. [Reader test](test_demo.py#L11)
- **Guest · boundary check.** The client calls the same tool without read permission. It gets the expected permission error within two seconds. The tool records zero executions. [Guest test](test_demo.py#L21)

The tests check the client reply and the tool's call log. [Run the demo](README.md#run-it) · [CI results](https://github.com/Keedz1Off/fastmcp-case-demo/actions/workflows/checks.yml)
