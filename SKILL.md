---
name: drawio-rh-diagrams
description: >-
  Produce architecture diagrams in draw.io format following the C4 model
  (C4-PlantUML conventions) with Red Hat icons. Use when creating, extending,
  or reviewing draw.io / drawio architecture diagrams, C4 context/container/
  component diagrams, deployment views, or architecture diagram reviews.
---

# Draw.io C4 architecture diagrams

## Overview

This skill produces draw.io diagrams that follow the C4 model's discipline (as codified by C4-PlantUML) while using Red Hat brand icons instead of plain C4 boxes. The goal is diagrams that are *informative without being cluttered*: every element carries a name and technology, every relationship says what it does and how, and each sheet answers one question at one level of abstraction.

Use the icon libraries bundled in [diagrams/](diagrams/). Read [reference/diagram-assets.md](reference/diagram-assets.md) for icon titles and embedding conventions.

## Portability and inputs

This folder contains the instructions, Python helper, and icon libraries needed to generate diagrams. It requires no other skill. Resolve resource paths relative to this `SKILL.md`; the helper requires Python 3 and its standard library. Use the file and command tools available in the current environment, or provide a generation script if execution is unavailable. Rendering previews or image exports requires a draw.io-compatible renderer.

Use the supplied architecture brief or existing diagram. Ask for missing scope, audience, systems, relationships, or deployment details that would change the diagram. Label unresolved values as `[TBD]`; do not invent components, protocols, versions, or counts. No OpenShift document is required.

## C4 level mapping

Structure the diagram file as one sheet per C4 level/concern:

| Sheet | C4 level | Question it answers | Element count |
|---|---|---|---|
| System Context | Level 1 | Who uses the solution and what does it talk to? | 5-12 |
| Container / Deployment | Level 2 | What are the deployable units (clusters, registries, services) and where do they run? | 10-25 |
| Component sheets (one per concern: network, storage, DR, CI/CD, provisioning) | Level 3 | How does this one concern work internally? | 8-20 |

Rules:

- **One question per sheet.** Do not repeat the full Level 2 content on a Level 3 sheet — show only the elements that concern touches, plus minimal context.
- **Level 4 (code) is never drawn.**
- Element counts are layout guidance, not minimums or hard caps. Do not invent components to reach a target. Split crowded sheets when it improves readability.
- Platform internals (etcd, API server, kubelet, CRI-O) do not appear unless the sheet's explicit purpose is the internals of that component AND the user asked for it.

Represent each node with a single server icon and label. For large node groups, use a representative icon with an explicit count or range. Use the bundled component icons; reserve rectangles for boundaries and supporting text.

## Element notation (C4-PlantUML adapted)

C4-PlantUML writes `Container(alias, "Name", "Technology", "Description")`. The draw.io equivalent is an icon with a three-part HTML label **below** it:

```
<b>Name</b>
[Technology]
Optional short description
```

- **Name**: what the element is called in the design (e.g. `ocp-prod-a`).
- **[Technology]**: bracketed, the product/protocol (e.g. `[OpenShift 4.18, bare metal]`). Always present on Container and Component sheets; optional on Context sheets.
- **Description**: <= 6 words, only when the name+technology are not self-explanatory. Most elements should NOT have one.

Label style (HTML label, so `html=1` is mandatory):

```
value="&lt;b&gt;ocp-prod-a&lt;/b&gt;&#10;&lt;font color=&quot;#6A6E73&quot; style=&quot;font-size:10px&quot;&gt;[OpenShift 4.18, bare metal]&lt;/font&gt;"
```

People (C4 `Person`) use the users icon; external systems (C4 `System_Ext`) use a generic icon with a `[external]` technology tag and gray label color.

## Icon geometry — CRITICAL

Icons must never be stretched:

- The cell geometry MUST preserve the icon's native aspect ratio: `height = width * (native_h / native_w)`. Library icons are square, so a 48-wide icon is **48x48**, never 48x74.
- The label is placed *below and outside* the shape with `verticalLabelPosition=bottom;verticalAlign=top` — it does not consume cell height, so do NOT add label padding to the geometry.
- Leave >= 44px vertical gap between icon rows so multi-line labels do not overlap the next row.
- Standard sizes: 48 for primary elements, 40 for secondary, 56 for the sheet's focal element.

Icon cell style:

```
shape=image;html=1;verticalLabelPosition=bottom;labelBackgroundColor=default;verticalAlign=top;aspect=fixed;imageAspect=0;image=<url-encoded-data-uri>;fontFamily=Red Hat Text;fontSize=11;fontColor=#151515;
```

## Relationship notation

C4-PlantUML writes `Rel(a, b, "Delivers config", "HTTPS")`. Every edge gets a label of the form:

```
verb phrase
[protocol / technology, qualifier]
```

Examples: `Replicates volumes&#10;[RBD async, 5 min]`, `Provisions hosts&#10;[Redfish virtual media]`, `Pulls images&#10;[HTTPS 8443]`.

- Every edge MUST have at least the verb phrase. An unlabeled arrow is a defect.
- Edge style: `endArrow=blockThin;endFill=1;html=1;rounded=0;strokeColor=#6A6E73;fontFamily=Red Hat Text;fontSize=10;fontColor=#6A6E73;`
- Dashed edges for control/management plane, solid for data plane, bidirectional arrows for symmetric replication.
- Number edges (`1. `, `2. `...) when the sheet describes a sequence (provisioning flows, failover flows) — the C4 "dynamic diagram" pattern.

## Boundaries (C4 System_Boundary / Deployment_Node)

- **Site / cloud account / data center** (C4 `Deployment_Node`): solid rounded rectangle, `strokeWidth=2`, label bold top-left. Red `#EE0000` for Red Hat platform boundaries, dark gray `#232F3E` for AWS, medium gray for generic sites.
- **Logical grouping inside a site** (C4 `System_Boundary`): dashed gray rounded rectangle.
- Boundaries may nest two deep (site > cluster). Three levels of nesting means the sheet is doing too much.
- Every boundary label states name and, where useful, a key fact: `Data Center A - VLAN 110 - 10.10.0.0/24`.

## Legend

Every sheet includes a small legend block in the bottom-right corner listing: edge meanings used on that sheet (solid = data, dashed = management, numbered = sequence) and any color-coded boundary types. Build it from small text cells; keep it under 5 lines.

## Title block

Every sheet includes a title block: sheet name (Red Hat Display 20 bold) + `{cluster/solution} - {date}` subtitle (Red Hat Text 12, gray).

## Workflow

1. Read the gathered design inputs (from the design document workflow or the user).
2. Plan sheets using the C4 level mapping table — write one sentence per sheet stating the question it answers.
3. Use [scripts/c4_drawio.py](scripts/c4_drawio.py) as the generation library: it loads the bundled Red Hat icon libraries, converts base64 SVGs to URL-encoded data URIs, and preserves native icon proportions. Call `load_icons()`, create a `Sheet(name, diagram_id, subtitle)`, add content with its `person()`, `element()`, `boundary()`, `rel()`, and `legend()` methods, then call `write(path, sheets)`. The `Sheet` constructor adds the title.
4. Generate all sheets into a single `.drawio` file and validate the XML parses.
5. When a renderer is available, inspect the rendered sheets for overlapping labels, clipping, and legibility. Export images if requested. If rendering is unavailable, say that visual layout remains unverified.
6. Self-check every sheet against the checklist below before delivering.

## Quality checklist (verify before delivering)

- [ ] Icons square (geometry height == width for square icons) — nothing stretched
- [ ] Every element labeled name + [technology] (Container/Component sheets)
- [ ] Every edge labeled with a verb phrase; protocols on Component sheets
- [ ] One question per sheet; no full-topology repetition across sheets
- [ ] Every element belongs to the supplied design; layout is readable without padding to reach a target count
- [ ] No platform internals (etcd, API server, kubelet) unless explicitly requested
- [ ] Boundaries nested max two deep, labeled with name + key fact
- [ ] Legend present on every sheet
- [ ] XML validates (`xml.etree.ElementTree.parse`)
