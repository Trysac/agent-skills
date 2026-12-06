# Rules, decision tree and questions

Not legal advice. Regulation last verified: 2026-12-03.

## Keyword rules (whole-word, case-insensitive)

| Rule | Check | Keywords |
|---|---|---|
| SK051-R01 | The `role` key has no value (provider, deployer, importer or distributor) | - |
| SK051-R02 | Purpose matches an Annex III area; likely high-risk | cv, resume, recruit*, hiring, candidate(s), biometric*, credit scoring, creditworthiness, proctor*, exam scoring, asylum, visa application, border control, law enforcement, court ruling, election(s), critical infrastructure |
| SK051-R03 | Potentially prohibited practice (Art. 5) | social scoring, subliminal, exploiting vulnerabilit*, untargeted scraping, predictive policing, emotion recognition in the workplace |
| SK051-R06 | Transparency duty without a declared notice (only when `transparency_notice` is not yes or true) | chatbot(s), conversational, virtual assistant, deepfake(s), synthetic content, generated content |

## Decision tree

1. Does the description match a prohibited practice (social scoring, subliminal manipulation, untargeted facial scraping, predictive policing of individuals, workplace emotion recognition)? Yes: classification prohibited; stop and involve counsel (R03).
2. Does the purpose fall in an Annex III area (biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration, justice and democracy)? Yes: presumed high-risk unless an Art. 6(3) exemption is documented (R02).
3. Does the system talk to people or generate synthetic content? Yes: transparency notice needed (R06).
4. Otherwise: minimal risk; voluntary codes of conduct.

Roles: provider (develops or places on the market under its name), deployer (uses under its authority), importer, distributor. Undeclared role: R01.

## Guided questions

- Who builds the system and who runs it? Which role does your organisation hold?
- What decision or output does the system produce, and about whom?
- Which data about people does it use?
- Is a person always able to review or override the output?
- Does it interact with people or generate text, audio, images or video?
- Are risk management, event logs and human oversight documented? Where?
