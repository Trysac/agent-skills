# Rules

| Id | Flags | Fix |
|---|---|---|
| R01 | the same instruction twice | keep the first, delete the copy |
| R02 | near-duplicate instructions (similar wording) | merge into one sentence |
| R03 | a section over 40 lines | move to references/ and link |
| R04 | filler with no instruction (welcome lines, thanks, "this document explains") | delete |
| R05 | a code block or command was changed | restore it byte for byte |
| R06 | an instruction of the original is missing from the new file | restore it inline or in a linked reference |

R01 and R03 have mechanical definitions (see SKILL.md). R02, R04, R05 and R06 are judgment checks made with the inventory in checklist.md.
