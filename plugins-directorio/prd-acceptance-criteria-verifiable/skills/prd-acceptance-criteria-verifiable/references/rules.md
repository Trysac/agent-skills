# Vague terms, checklist and template

## Vague terms (SK065-R01), case-insensitive
English: fast, faster, quick, quickly, easy, easily, intuitive, user-friendly, simple, seamless, robust, scalable, efficient, flexible, modern.
Spanish: rápido, rápida, rápidamente, fácil, fácilmente, intuitivo, intuitiva, sencillo, sencilla, eficiente, escalable, robusto, robusta.

## Criterion checklist
- Has an actor (R02).
- No vague term without a figure (R01).
- Has a Given, a When and a Then.
- The Then is observable: something displayed, returned, stored, sent or counted (R03).
- One action per scenario (R05).
- The story has an error scenario (R04) and at least one criterion (R07).
- No two requirements contradict each other (R06).

## Given/When/Then template

```
## Story S1: <short goal>
As a <actor>, I want <goal>.
### Scenario: <happy path>
- Given <precondition>
- When <one action>
- Then <observable result>
### Scenario: <error case>
- Given <precondition>
- When <invalid or failing action>
- Then <visible error or rejection>
```

Unknown parts go to a list of open questions, never into the criteria.
