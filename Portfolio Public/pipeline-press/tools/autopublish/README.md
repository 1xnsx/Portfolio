# autopublish — scheduled publishing with a human veto

Runs `publish.sh` once daily at a fixed hour via launchd. Between builds and the scheduled push there is a review window: staged content can be inspected or reverted before it ships. Double-clicking the app = approve and publish immediately.

## Why an AppleScript app (and not plain launchd + bash)

- launchd → `/bin/bash publish.sh`: **TCC blocks it** — the bare interpreter can't be granted Files-and-Folders access ("Operation not permitted").
- Copying bash to a renamed binary: **SIGKILL** — macOS kills relocated platform binaries (code-signing protection).
- `osacompile` an AppleScript wrapper into a real `.app`: **works** — the app is a stable identity that TCC can authorize, and launchd can launch it by bundle path.

## Setup

```bash
osacompile -o ~/Library/AutoPublish/AutoPublish.app AutoPublish.applescript
cp com.example.autopublish.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.example.autopublish.plist
# grant AutoPublish.app disk access on first run when macOS prompts
```

No credentials are stored anywhere: `git push` uses the existing OS credential helper.
