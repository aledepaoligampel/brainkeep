# Claude Code plugin

`plugins/brainkeep` adds one `PostToolUse` hook. It never blocks a tool. After an
artifact is published or opened, it adds a short reminder to the model's context: save its
link (URL, what it is, who created it; never URLs carrying tokens) if it is not stored yet.

Install from this repository's marketplace:

```text
/plugin marketplace add aledepaoligampel/brainkeep
/plugin install brainkeep@brainkeep
```

Requirements: `python3` on `PATH` and the `brainkeep` MCP server already connected
(see [clients.md](clients.md)). Try it without installing:
`claude --plugin-dir plugins/brainkeep`.

Since 0.3.0 the plugin no longer reminds about project documents. What to save is the
server's memory protocol: what the project already records is not copied. To update, run
`claude plugin update brainkeep@brainkeep`.
