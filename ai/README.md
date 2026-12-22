# AI routing

`routing.json` is the editable default for Alison Scorpion chat and the smol router.

Change `chat.endpoint` when the model host moves. Do not put that URL only in the Satellite binary.

Order the face uses:

1. `ASX_AI_ENDPOINT` if set
2. `~/.config/copper/ai-routing.json` (local override; Settings can write this)
3. this file, fetched from `asx-resources`
4. built-in last resort `http://127.0.0.1:11434`

`primary.immutable` means Alison Scorpion stays registered. Other AIs go in `auxiliaries` or are added in Settings › Models. Those can be removed.

`router.tools` is false. `asx-smol-router-v3:q8` is a classifier. Sending it a `tools` array returns HTTP 400.
