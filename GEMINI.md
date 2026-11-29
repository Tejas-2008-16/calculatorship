# GEMINI.md — Calculatorship Project Instructions

This project uses [AGENTS.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/AGENTS.md) as its main agent instruction and rules specification.

## Core Directives

1. **Article Creation Skill:**
   Whenever asked to "write an article about [topic]" or create/update an article for Calculatorship:
   - Follow the `write-article` skill step-by-step: [.agents/skills/write-article/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/write-article/SKILL.md) / [skills/write-article/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/skills/write-article/SKILL.md).
   - Do not skip or shorten any steps.
   - Stop and report if any fact cannot be verified from a primary source.

2. **Standards & Templates:**
   - Template Specification: [TEMPLATE_SPEC.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/TEMPLATE_SPEC.md)
   - Style & Tone Standards: [.agents/skills/humanizer/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/humanizer/SKILL.md)
   - Research Documentation: Save all primary sources and verified data in `research/[slug].md`.
