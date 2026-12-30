# Web research
- Local PDFs in `../Reserach papers/` come first.
- For web pages use the **ego-browser MCP** (Ego Lite on the Mac). Load the tools with
  `ToolSearch("select:mcp__mcp-gateway__space_open,mcp__mcp-gateway__code_run,mcp__mcp-gateway__code_poll")`.
  The `ego-browser` shell command does not exist in this sandbox; do not test for it.
- Open one space per task with `space_open`, named after the task ID, and follow the guide it
  returns. End with `await task.finish({ keep: [] })`.
- Fall back to WebSearch, WebFetch and alphaXiv only if the MCP tools are missing or fail.
  Say which method was used in your output file.
- The browser uses a real, signed-in profile. Read only: no sign-ins, forms, purchases, posting,
  settings changes, or claiming the user's tabs. On a login or CAPTCHA, hand off and report it.
- Browser scripts run on the Mac, outside the sandbox. Use them for web pages only, never for
  files or shell commands.
