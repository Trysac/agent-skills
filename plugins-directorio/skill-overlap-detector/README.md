# skill-overlap-detector

Detect skills in use that overlap or contradict: duplicate triggers, near-identical descriptions and opposing instructions, with shown similarity arithmetic. Use when many skills are in use or the agent picks the wrong one.

This plugin packages one Claude skill, `skill-overlap-detector`, as a set of instructions and reference notes. Claude performs the work by reading the files you point it at and applying the written procedure; there is no bundled program. Version 0.1.0, by José Miguel Gómez.

## What it does

- Detect skills in use that overlap or contradict: duplicate triggers, near-identical descriptions and opposing instructions, with shown similarity arithmetic.
- Follows an explicit step-by-step procedure with the rules, thresholds and output format written in `skills/skill-overlap-detector/SKILL.md` and its `references/` folder.

## How to use

Ask Claude in plain language. Claude loads the skill when the request matches its description. Example prompts:

- "Do my skills overlap with each other?"
- "I have two code review skills, which one is redundant?"
- "Find contradictory instructions across my skills."

You can also invoke it directly as `/skill-overlap-detector:skill-overlap-detector`.

## What it runs and accesses

- No bundled code: the plugin contains only Markdown, JSON and a license file. Nothing is executed by the plugin itself.
- No network calls: the skill never asks Claude to fetch anything from the internet.
- Reads only the files you point it at, through Claude's normal file-reading tools and your normal permission prompts.
- Writes nothing unless you ask for it (for example, saving a report or a corrected file to a path you choose).
- No hooks, no MCP servers and no background processes.

## License

License: MIT. The full text is in the `LICENSE` file in this folder.
