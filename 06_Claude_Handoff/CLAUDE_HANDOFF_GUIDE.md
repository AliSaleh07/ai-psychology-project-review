# CLAUDE_HANDOFF_GUIDE.md

## Production purpose

Use this package to typeset the final academic PDF for **The impact of artificial intelligence on individual psychology**. The research and manuscript are complete. The production stage should improve layout, hierarchy, and visual communication without changing the scientific meaning or silently adding claims.

## Recommended page order

1. Cover page with verified university and faculty information.
2. Abstract and keywords, if required by the institution.
3. Table of contents.
4. List of figures.
5. List of tables.
6. Scope and evidence note from the manuscript.
7. Chapter 1: Introduction to artificial intelligence and individual psychology.
8. Chapter 2: Positive psychological effects.
9. Chapter 3: Negative psychological effects and risks.
10. Chapter 4: Emotions, relationships, and social behavior.
11. Chapter 5: Developmental and age-group differences.
12. Chapter 6: AI, mental health, and psychological safety.
13. Chapter 7: Theoretical perspectives.
14. Chapter 8: Case studies and real-world research.
15. Chapter 9: Prevention and responsible use.
16. Chapter 10: Future perspectives and conclusion.
17. References.
18. Optional appendix containing the five original conceptual diagrams if the institution wants a separate asset appendix.

## Manuscript sources

The primary editable manuscript is `01_Manuscript/AI_Psychology_Complete_Manuscript.docx`. The source text is `01_Manuscript/SOURCE_MANUSCRIPT.md`. Preserve the numbered citations `[1]` through `[18]` and the complete reference list. The Markdown source is the authority for exact paragraph wording if a layout conversion introduces a discrepancy.

## Visual identity

Use a restrained academic palette. Use deep navy for chapter headings and evidence/governance elements, teal for potential benefits and constructive pathways, amber for uncertainty and conditional interpretation, and muted red for risks. Use a clean sans-serif typeface for headings and tables. Body text should remain highly readable in print. Keep generous margins and avoid dense decorative backgrounds.

The cover should use a quiet, high-contrast visual treatment rather than a generic stock photograph. Use `D1_Human_AI_Psychology_Map.png` as the suggested central visual only if it remains legible at cover scale. Do not use an institutional logo unless it is verified and authorized.

## Figure and asset placement map

| Asset | File | Placement | Required caption / treatment |
|---|---|---|---|
| Figure 1 | `03_Visual_Assets/D1_Human_AI_Psychology_Map.png` | Chapter 1, after §1.3 “Why context matters” | “Conceptual model … Original diagram; it is not a measured causal model.” |
| Figure 2 | `03_Visual_Assets/D2_Risk_Protection_Balance.png` | Chapter 9, after §9.4 “Designers and policymakers” | “Conceptual balance … arrows represent hypothesized pathways, not effect estimates.” |
| Figure 3 | `03_Visual_Assets/D3_AI_Mental_Health_Governance.png` | Chapter 6, after §6.5, or in the optional appendix | Identify it as a governance process, not a clinical protocol or validated scale. |
| Figure 4 | `03_Visual_Assets/D4_Cognitive_Offloading_Loop.png` | Chapter 3, after §3.1, or in the optional appendix | Identify it as a conceptual trade-off based on the cited offloading literature. |
| Figure 5 | `03_Visual_Assets/D5_Age_Group_Considerations.png` | Chapter 5 opening, or in the optional appendix | Identify it as an original age-group comparison model, not a risk score. |

All five PNGs have matching editable Mermaid sources in `04_Original_Diagrams/`. Do not replace them with code-only figures. Preserve the image files at their available resolution and do not upscale them artificially.

## Table formatting

The theory comparison table in Chapter 7 should remain a three-column table with compact but readable text. Use a dark navy header row and alternating pale teal rows.

The evidence table in Chapter 8 should remain a four-column table. Give the “Design and sample” and “Limitation” columns enough width to prevent unreadable wrapping. Keep sample sizes, effect sizes, and confidence-relevant information exactly as written. Do not turn the effect sizes into a chart unless the source, metric, and limitation are visible.

## Citations and references

Use numbered in-text citations in square brackets, matching the reference list. Keep DOI URLs as clickable hyperlinks where available. Keep direct publication or institutional links for sources without DOIs. Reference [2] has a verified 2026 Journal of Consumer Research publication page and working-paper materials. Reference [18] is a verified 1976 book with a WorldCat catalog record and no DOI.

Do not convert a conceptual statement into a measured result. Keep source limitations next to claims where they affect interpretation. Do not merge general-purpose chatbot evidence with purpose-built mental-health intervention evidence.

## Elements that must not be modified or omitted

- The balanced treatment of benefits and risks.
- The distinction between association, experimental evidence, and causal claims.
- The statement that AI chatbots and wellness apps do not replace qualified mental-health providers or emergency services.
- The limitations of the loneliness meta-analysis, including heterogeneity and possible small-study effects.
- The cognitive-offloading trade-off between immediate performance and later memory or learning.
- The adolescent safeguards and human-relationship recommendations.
- The evidence-quality and ethics limitations in the verification report.
- The bracketed institutional placeholders until verified details are provided.
- The conceptual-diagram labels stating that the diagrams are original models rather than effect estimates.
- The complete reference list and direct source links.

## Final production checks

Before exporting the PDF, confirm that every chapter appears once, every subsection is present, the two manuscript tables are readable, all five figures are present, figure numbering is sequential, citations match references, URLs are clickable, and no placeholder has been silently filled with invented information. Confirm that the final PDF remains legible in both screen view and print view.
