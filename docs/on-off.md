# On and Off: Installing for a Task and Cleaning Up After

Nothing in this collection is always on. Turn a tool on for the task that needs it, and off when the task is done. This keeps the context window small and leaves fewer signed-in services behind.

> **For agents:** This is the standard procedure for every larger install in this repo. A tool's own guide in `docs/` or `servers/` adds the details. Where the two differ on commands, the tool's guide wins.

## On

1. **Check first (read-only).** Run `claude mcp list` and look for an existing entry. Say what is present and what is missing. If the tool was already there, it is not yours to remove afterwards.
2. **Read the source.** Being listed in [connectors.yaml](../catalog/connectors.yaml) means wanted, not vetted. Take the command from the vendor's own documentation, and pin a version when there is one.
3. **Ask, then install.** Name the command, the scope, what it costs and what it can reach. A request to install this tool is already a yes.
4. **Let the user sign in.** The user enters passwords and codes and approves the access. Never ask for them in chat.
5. **Verify.** `claude mcp list` shows `Connected`. Then make one read-only call.
6. **Note what you added:** the entry, its scope, sign-ins, plugins, packages and folders. That list is the Off list.

| Kind | On | Off |
| :--- | :--- | :--- |
| Remote MCP (`http`) | `claude mcp add --transport http -s user <name> <url>`, then `claude mcp login <name>` | `claude mcp logout <name>`, then `claude mcp remove -s user <name>` |
| Local MCP (`stdio`) | `claude mcp add -s user <name> -- <command>` | `claude mcp remove -s user <name>` |
| Connector in the Claude app | **+** → **Connectors** → **Manage connectors** | Disconnect or remove it in the same place |
| CLI from winget | `winget install -e --id <id>` | `winget uninstall -e --id <id>` |

A running session keeps the tools it started with. Start a new session after turning a tool on or off.

## Off

1. **Save the results.** Download finished files, and check that no job is still running.
2. **Ask before turning off**, unless the user already said to. Remove only what is on your list.
3. **Sign out before removing.** `claude mcp logout <name>` needs the entry to still exist.
4. **Remove the entry**, then check that `claude mcp get <name>` finds nothing.
5. **Leave the big parts alone.** Apps, shared tools such as `uv`, Node.js and Python, cloned folders and the user's files stay, unless the user names them.
6. **Report** what was removed, what was left, and what only the user can do, such as withdrawing access on the vendor's site.

## Quick Reference

| Tool | Guide | Off in Claude Code | Stays unless the user says otherwise |
| :--- | :--- | :--- | :--- |
| HeyGen | [mcp-heygen.md](./mcp-heygen.md) | `claude mcp logout heygen`, then `claude mcp remove -s user heygen` | Videos in the HeyGen account |
| Blender | [mcp-blender.md](./mcp-blender.md) | `claude mcp remove blender` | Blender, its addon, `uv` |
| DaVinci Resolve | [mcp-resolve.md](./mcp-resolve.md) | `claude mcp remove davinci-resolve --scope user` | Resolve, the cloned folder, Python |

Claude Desktop has its own configuration. Removing a tool from Claude Code does not remove it there.
