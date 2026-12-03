# drawio-rh-diagrams

A Claude skill for creating draw.io architecture diagrams that follow the C4 model, using Red Hat icons.

## Contents

- `SKILL.md`: diagram rules, workflow and quality checklist
- `scripts/c4_drawio.py`: Python 3 helper (standard library only) that builds `.drawio` files
- `diagrams/`: draw.io icon and shape libraries
- `reference/diagram-assets.md`: icon names and embedding notes

## Usage

1. Zip the `drawio-rh-diagrams` folder itself, so the archive contains `drawio-rh-diagrams/SKILL.md`.
2. Import it:
   - **Claude:** upload the ZIP in Customize > Skills. You can rename it to `drawio-rh-diagrams.skill` (still a ZIP file).
   - **Codex:** unzip it into `~/.agents/skills/`.
   - **ChatGPT desktop app:** open Skills in the sidebar and ask `@skill-creator` to install the skill from your ZIP (not tested).

## Third-party assets

The icons and logos in `diagrams/` and `scripts/` belong to their respective owners, including Red Hat. They remain subject to those owners' brand and usage terms. This project is not affiliated with or endorsed by Red Hat.
