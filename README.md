# Hoops McCann

I make mods for the strategy game Hearts of Iron IV (HOI4) and develop HOI4 Factory, the tools with which AI agents build them.

[hoi4factory.app](https://hoi4factory.app) · [Tool wiki](https://hoi4factory.app/wiki/tools) · [Discord](https://discord.gg/rAXesGcT2t) · [YouTube](https://www.youtube.com/@ChaosRedux)

## How an agent knows that a mod works

A mod is a folder of script, map bitmaps, window layouts, textures and 3D models. The game ships no test runner for them and no API for reading a campaign. A script can parse, name an existing country and still do nothing when the player presses the button. An agent that sees only the text files cannot tell.

[HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) checks the source and draws maps, focus trees (a country's branching list of goals) and windows without starting the game. [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools) runs the game with the mod, acts through player input and returns a report with the log line, the screenshot and the game date. [How the workflow works](https://hoi4factory.app/blog/how-the-modding-workflow-works/) follows one mod through both.

<picture>
  <source media="(max-width: 900px) and (prefers-color-scheme: dark)" srcset="assets/architecture-phone-dark.svg">
  <source media="(max-width: 900px)" srcset="assets/architecture-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <img width="100%" src="assets/architecture-light.svg" alt="A modder describes a mod to a coding agent. In the offline loop the agent checks and renders the mod folder through HOI4 Agent Tools. In the live loop Hearts of Iron IV loads the mod, and HOI4 Live Tools plays it and returns a report to the agent. Content tools add art and models, and HOI4 Agentic Setup installs the kit and registers the MCP servers.">
</picture>

## Who uses it

Read on 31 December 2026.

- [`hoi4-agent-tools` on npm](https://www.npmjs.com/package/hoi4-agent-tools): 8,022 downloads from 1 to 30 December. npm counts automated installs too.
- [Setup releases](https://github.com/hoopsmc/HOI4-Mod-Setup/releases): 2,351 installer downloads since 13 October, without update checks.
- [Shelter](https://github.com/IT-Shelter-Labs/shelter), a voice assistant for Windows, Linux and Android, connects to HOI4 through Live Tools.
- [HOI_BattleOfAgents](https://github.com/Jianqu0817/HOI_BattleOfAgents) lets language models play countries against each other. It reads the game's files with modules from Live Tools 1.3.0.
- [patis-hoi4-agora-addon](https://github.com/negabols1-cyber/patis-hoi4-agora-addon), a mod with a 161-focus tree for Syria, has the kit, Agent Tools and Imagegen installed.

## The projects

**Set up and instruct the agent**
- **[Agentic HOI4 Modding](https://github.com/hoopsmc/Agentic-HOI4-Modding)** is the kit in the mod folder: 42 skills, 24 specialist agents, file checks and an offline wiki. A JSON ledger lists each feature's dependencies and the files its writer may change, so several agents can work at once.
- **[HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup)** is the desktop app that installs the kit and registers the MCP servers. A lock file records every file it manages, and files you changed are put up for review before an update.

**Build**
- **[HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools)** is the MCP server of the offline loop. Its mechanic tests count passed, failed and unresolved separately, so an undecided case is never reported as a pass.
- **[HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp)** is an MCP server for icons, flags and event pictures. Each of its 52 still asset families has the canvas size measured from the installed game.
- **[HOI4 Portraits for ComfyUI](https://github.com/hoopsmc/comfyui-hoi4-portraits)** turns a photo into a leader portrait. One graph restores the photo, applies a style LoRA and saves a 156 × 210 DDS.
- **[HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools)** opens, checks and exports the game's models. The sample aircraft, exported without edits, gives a byte-identical file.

**Run and test**
- **[HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools)** is the MCP server of the live loop. On macOS, 106 read tools take the state from process memory without pausing the game, and 124 action tools check their effect and return a receipt.
- **[HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender)** adds script commands, battle events and map effects on Windows. It compares the SHA-256 of the game with known builds before it installs a hook, and leaves an unknown build unchanged.

**In development**
- **[HOI4 Factory](https://github.com/hoopsmc/hoi4-factory)** is a hosted workspace with a Rust agent that keeps mods in Git.
- **[HOI4 Engine Accelerator](https://github.com/hoopsmc/hoi4-engine-accelerator)** is a design and test plan for faster test campaigns.

[ChaosX Bot](https://github.com/hoopsmc/chaosx-discord-bot) answers questions about the tools on Discord.

The kit, Setup and Agent Tools are Apache-2.0. Imagegen, Portraits and Script Extender are MIT, Blender Tools GPL-3.0 and Factory AGPL-3.0. Live Tools is free for noncommercial use under PolyForm Noncommercial.

## The mods

- **[ZIN](https://hoi4factory.app/wiki/zin)**, in development, replaces the game's map, countries and units with a fantasy world. [How ZIN is built](https://hoi4factory.app/blog/how-zin-is-built/) follows it from source files into the game.
- **[Chaos Redux](https://github.com/hoopsmc/Chaos-Redux)** adds a Chaos Meter that rises with wars and deaths and decides how far world events escalate.
