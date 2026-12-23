# Getting Started: HeyGen MCP (Windows)

Make avatar and AI videos from Claude Code with [HeyGen's remote MCP server](https://developers.heygen.com/docs/mcp/claude-code.md). There is nothing to run locally, and no API key.

> **For agents:** Follow [on-off.md](./on-off.md). Run step 1 and report before changing anything. The user signs in, not you.

## Before You Start

- A HeyGen account. HeyGen recommends its Creator plan or above.
- **Videos cost credits.** MCP use draws on the plan's credits. Tell the user what you are about to make, and get a yes before each video.
- **Scripts and uploads go to HeyGen.** Send nothing confidential.
- **People in images:** animate only the user, someone who has agreed to it, or a fictional person.

## 1. Check (read-only)

```powershell
claude mcp get heygen
```

## 2. On

```powershell
claude mcp add --transport http -s user heygen https://mcp.heygen.com/mcp/v1/
```

```powershell
claude mcp login heygen
```

The second command opens the browser. The user signs in to HeyGen and approves the access.

## 3. Verify

1. `claude mcp get heygen` shows `Connected`.
2. Start a new Claude Code session, so that the tools load.
3. Make a read-only call that costs nothing: *"List my latest HeyGen videos."*

## 4. Use

*"Make a 30-second HeyGen explainer about our new release. Show me the script first."*

Finished videos also appear under **Projects** in HeyGen. `delete_video` and `delete_video_translation` cannot be undone, so ask first.

## 5. Off

Download the finished videos first.

```powershell
claude mcp logout heygen
```

```powershell
claude mcp remove -s user heygen
```

`claude mcp get heygen` should now answer `No MCP server named "heygen"`. The videos stay in the HeyGen account.

## Gotchas

- `! Needs authentication` means that step 2 is half done. Run `claude mcp login heygen`.
- Log out **before** removing. `logout` needs the entry.
- The Claude app has its own connector list. Added there, it must be removed there.
- HyperFrames is another HeyGen server (`https://mcp.heygen.com/mcp/hyperframes`), with its own entry in the connector list.
