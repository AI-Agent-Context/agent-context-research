---
name: orca-notebooklm-token-refresh
description: Help Orca recover NotebookLM MCP access after a 401 by copying a fresh Google ADC Bearer token for its Authorization header.
---

# Orca NotebookLM Token Refresh

Use this skill only when an Orca call to the NotebookLM MCP server returns `401 Unauthorized`.

1. Run `scripts/refresh-orca-token.ps1` in PowerShell. It obtains a fresh token with `gcloud auth application-default print-access-token` and copies `Bearer <token>` to the clipboard without displaying the token.
2. Tell the user to paste the clipboard value into the `Authorization` header value for `gemini-notebook-api` in Orca, save the server, and preserve its URL and `x-goog-user-project` header. Do not take over the screen or ask the user to send the token in chat.
3. After the user confirms the change is saved, retry the original MCP call once.

The user has authorized this recovery after a 401. Do not refresh proactively or for other errors. After pasting, have the user clear the clipboard and Windows clipboard history if enabled. If the script fails, report its error and stop. If the retry still fails or returns another error, report that result and stop; do not retry in a loop.
