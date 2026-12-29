# N.O.V.A

**Neural OS & Voice Assistant** — a self-learning PC AI agent built from scratch by Tushar Yadav.

Nova is being built in phases: Python foundations first, then a text assistant with persistent memory, then voice and a local LLM brain, then a code-writing agent. The goal is a privacy-first, local-first assistant that controls the PC, learns from history, and keeps user data on the user's own machine.

## Current status (Phase B, in progress)

- Persistent JSON memory: remember things with `yaad rakho category: key = value`, recall with `kya yaad hai`.
- Category-less commands save under `general`; malformed commands are rejected without crashing.
- Data safety: a corrupt memory file stops saving instead of being overwritten, and saves are atomic via a temporary file.
- Command loop: Nova keeps running and answering until told `kaam close`.

`memory.json` is personal data and is intentionally not tracked in this repository.

## Roadmap

- Phase A — Python foundations: complete
- Phase B — Text assistant v1 (memory, command loop, file/app opening, GitHub): in progress
- Phase C — Voice + local LLM brain
- Phase D — Code-writing agent
- Phase E — Mail/messaging, permissions, vector memory
- Phase F — Small GPT from scratch, packaging
