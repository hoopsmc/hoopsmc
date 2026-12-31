# Hoops McCann

I make mods for the strategy game Hearts of Iron IV (HOI4) and develop HOI4 Factory, the tools with which AI agents build them.

<a href="https://hoi4factory.app"><img src="https://hoi4factory.app/img/workshop/cards/website.gif" width="100%" alt="Website: hoi4factory.app"></a>
<a href="https://hoi4factory.app/wiki/tools"><img src="media/wiki.gif" width="100%" alt="Tool wiki: every tool, what it does and how it works"></a>
<a href="https://discord.gg/rAXesGcT2t"><img src="https://hoi4factory.app/img/workshop/cards/discord.gif" width="100%" alt="Discord: ask a question, show your mod"></a>
<a href="https://www.youtube.com/@ChaosRedux"><img src="https://hoi4factory.app/img/workshop/cards/youtube.gif" width="100%" alt="YouTube: @ChaosRedux"></a>

## The tools

### [Agentic HOI4 Modding](https://github.com/hoopsmc/Agentic-HOI4-Modding)

<a href="https://github.com/hoopsmc/Agentic-HOI4-Modding"><img src="media/kit.webp" width="100%" alt="A focus tree, a creature beside a city and two windows of the mod ZIN in the game"></a>

The kit with which a coding agent plans and builds a whole mod: map, countries, characters, focus trees, events, decisions, windows, technologies, units, art, 3D models, sound and text. It puts 42 skills, 24 specialist agents, an offline script wiki and file checks into the mod folder.

### [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup)

<a href="https://github.com/hoopsmc/HOI4-Mod-Setup"><img src="media/setup.webp" width="100%" alt="Setup creates a mod, takes the choice of workflows and coding clients, downloads the parts and reports that the mod is ready"></a>

The app that prepares a new or existing mod for AI work, on Windows, macOS, Linux or in the browser. It installs the kit and the tools you choose, writes the instructions for Claude Code, Codex, Cursor and other coding clients, and later updates and repairs them. It asks before it changes a file you edited.

### [HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools)

<a href="https://github.com/hoopsmc/hoi4-agent-tools"><img src="media/agent-tools.webp" width="100%" alt="An island is sketched and written into the map files while a focus tree grows branch by branch"></a>

An MCP server for everything in the mod's source, without starting the game. An agent looks up script documentation, finds and explains errors, writes and draws world maps, focus trees, technologies, windows, events and decisions, calculates what the AI is likely to choose and tests game mechanics.

### [HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp)

<a href="https://github.com/hoopsmc/hoi4-imagegen-mcp"><img src="media/imagegen.webp" width="100%" alt="Generated game art: focus icons, equipment, news pictures, super events, flags, faction logos, unit counters, doctrines, division emblems and medals"></a>

An MCP server for the art of a mod: icons, leader portraits, flags, event and loading pictures, unit counters, buildings, window skins and animated sprites. It plans each picture in the style of the mod, generates it, brings it into the game's format and installs it after a review.

### [HOI4 ComfyUI Portrait Workflow](https://github.com/hoopsmc/comfyui-hoi4-portraits)

<a href="https://github.com/hoopsmc/comfyui-hoi4-portraits"><img src="media/portraits.webp" width="100%" alt="A faded photograph, the restored colour photograph and the painted game portrait of the same man"></a>

Workflows for ComfyUI that turn photos or a written description into leader portraits in the painted style of the game. They restore and colour old photos, keep the person recognisable, work on one picture or a whole folder and export the files the game loads.

### [HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools)

<a href="https://github.com/hoopsmc/hoi4-blender-tools"><img src="media/blender-tools.webp" width="100%" alt="A tank as reference picture, bare model, textured model and driving unit"></a>

A Blender add-on for the game's 3D models and animations. It opens them, lets you change shape, parts, materials and movement, finds faults before the export, shows the unit at map size and works from scripts too.

### [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools)

<a href="https://github.com/hoopsmc/HOI4-Live-Tools"><img src="media/live-tools.webp" width="100%" alt="An agent gets the order to take Poland, draws battle plans and moves the armies in the running game"></a>

An MCP server that lets an agent use the running game. It tests the events, focuses, decisions and windows of a mod and reports faults with screenshot and log line. It reads the state of the campaign, gives orders like a player and plays campaigns from a plan.

### [HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender)

<a href="https://github.com/hoopsmc/hoi4-script-extender"><img src="media/script-extender.webp" width="100%" alt="A volcano erupts, an island rises from the sea, a meteor strikes and a front burns on the game map"></a>

Gives mods about fifty abilities that the game's own script does not have. Mods can react to battles, captured land, focuses, technologies, buildings, ships, trade and decisions, change terrain, borders and coastlines, set light, colour, snow and weather, stage camera scenes with moving models, adapt the game's windows and control time, combat and production.

### More of HOI4 Factory

- **[ChaosX Bot](https://github.com/hoopsmc/chaosx-discord-bot)** answers modding questions on Discord, reads screenshots and error messages, looks up script commands and draws focus trees and event chains.
- **[HOI4 Factory](https://github.com/hoopsmc/hoi4-factory)**, in development, is the workspace for whole mods in the browser, with visual editors, an agent that works on its own branch and the mod's files in Git.
- **[HOI4 Engine Accelerator](https://github.com/hoopsmc/hoi4-engine-accelerator)**, an experiment without a release, is meant to make the game's simulation faster while a campaign ends the same.

## The mods

### [ZIN](https://hoi4factory.app/wiki/zin)

<a href="https://hoi4factory.app/wiki/zin"><img src="media/zin.webp" width="100%" alt="A storm over a walled city, a dragon in flight and snowy mountains on the map of ZIN"></a>

A total conversion in development that turns the World War II game into the fantasy continent of Aoaz: its own map, realms, peoples and history, with heroes, magic, towers, spies, court and economy, great enemies and disasters. [How ZIN is built](https://hoi4factory.app/blog/how-zin-is-built/) follows it from source files into the game.

### [Chaos Redux](https://github.com/hoopsmc/Chaos-Redux)

<a href="https://github.com/hoopsmc/Chaos-Redux"><img src="media/chaos-redux.webp" width="100%" alt="An event window, a combat robot, a night lit by the pointer and an event about a train without brakes"></a>

A mod in which random events and linked crises break up the campaign. A Chaos Meter rises with wars, deaths and unrest and decides how far events evolve, up to scenarios that end the world. Famine, migration, poisoned air, chemical and biological weapons and special projects belong to it. Each event can be turned off in the settings.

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
- Projects by other developers build on the tools, among them a voice assistant and a mod with a 170-focus tree.

## Licences

The kit, Setup and Agent Tools are Apache-2.0. Imagegen, ComfyUI Portrait Workflow and Script Extender are MIT, Blender Tools GPL-3.0 and Factory AGPL-3.0. Live Tools is free for noncommercial use under PolyForm Noncommercial.
