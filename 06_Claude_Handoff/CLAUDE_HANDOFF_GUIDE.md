# Claude production handoff guide

## Production purpose

Use this package to typeset the final academic PDF for **The impact of artificial intelligence on individual psychology**. The manuscript and research verification are complete. The production stage should improve hierarchy, page composition, and visual communication without changing the scientific meaning or adding unsupported claims.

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
18. Optional appendix containing the five legacy conceptual diagrams and their editable Mermaid sources.

## Visual direction

The final PDF must look like a professionally art-directed scientific magazine or international research publication. The primary language is editorial photography, restrained neuroscience illustration, human-centered conceptual artwork, and carefully typeset evidence charts. The old flowchart-heavy direction is not the main design system.

Use deep navy for headings, evidence, and governance. Use warm off-white for the page field. Use restrained teal for potential benefits and protective factors. Use muted amber for uncertainty and mixed findings. Use muted burgundy for risk and concern. Keep the palette quiet and consistent across chapters.

Do not use cartoon robots, robot handshakes, generic stock technology imagery, or decorative neon circuitry. Do not generate additional basic box-and-arrow figures. At most one process flowchart may appear in the main text if it genuinely clarifies mental-health AI safety. The existing Mermaid diagrams should be treated as optional appendix material unless a chapter specifically needs one.

## Manuscript sources

The primary editable manuscript is `01_Manuscript/AI_Psychology_Complete_Manuscript.docx`. The source text is `01_Manuscript/SOURCE_MANUSCRIPT.md`. Preserve the numbered citations `[1]` through `[18]` and the complete reference list. The Markdown source is the authority for exact paragraph wording if a layout conversion introduces a discrepancy.

## Figure and asset placement map

| Figure | File | Placement | Caption and treatment |
|---|---|---|---|
| Cover | `03_Visual_Assets/editorial/cover_human_mind_ai.png` | Cover page | Use as the dominant cover visual with negative space for the title. It is original artwork, not evidence. |
| Figure 1 | `03_Visual_Assets/neuroscience/brain_cognitive_processes.png` | Chapter 1 or Chapter 7 | Conceptual illustration of attention, memory, decision-making, cognitive control, and emotional processing. Do not label unsupported brain regions. |
| Figure 2 | `03_Visual_Assets/statistical_infographics/chart1_ai_conversational_agents_forest.png` | Chapter 2 or Chapter 6 evidence section | Li et al. (2023). Show Hedges’ g, confidence intervals, study count, participant count, and high heterogeneity. |
| Figure 3 | `03_Visual_Assets/editorial/cognitive_offloading_scaffold.png` | Chapter 3 or Chapter 7 | Conceptual contrast between delegating thinking and using AI as a learning scaffold. It is not an effect estimate. |
| Figure 4 | `03_Visual_Assets/statistical_infographics/chart3_oecd_ai_job_anxiety.png` | Chapter 3 work and uncertainty section | OECD (2026). Keep worker concern and employer headcount panels separate. |
| Figure 5 | `03_Visual_Assets/statistical_infographics/chart4_genai_critical_thinking.png` | Chapter 3 or Chapter 7 | Lee et al. (2025). State that percentages describe 936 retained task examples and critical thinking is self-reported. |
| Figure 6 | `03_Visual_Assets/emotional_and_social/emotional_attachment_ai_companionship.png` | Chapter 4 companionship section | Editorial image about perceived companionship and simulated empathy. It is not a prevalence estimate. |
| Figure 7 | `03_Visual_Assets/emotional_and_social/social_relationships_digital_companionship.png` | Chapter 4 social relationships section | Documentary-style conceptual scene. Do not use it as evidence of social substitution. |
| Figure 8 | `03_Visual_Assets/statistical_infographics/chart2_relational_agents_loneliness.png` | Chapter 4 evidence section | Sha et al. (2024). Show the pooled estimate, confidence interval, I², 14 studies, 286 participants, and individual n range. |
| Figure 9 | `03_Visual_Assets/statistical_infographics/chart5_ai_companions_five_studies.png` | Chapter 4 evidence section | De Freitas et al. Use the five-study map without inventing effect sizes or percentages. |
| Figure 10 | `03_Visual_Assets/photography/age_groups_ai_interaction.png` | Chapter 5 opening | Five-panel life-course composition. It is a narrative structure, not a risk score. |
| Figure 11 | `03_Visual_Assets/neuroscience/ai_mental_health_human_oversight.png` | Chapter 6 human-oversight section | Conceptual illustration of AI-supported tools under qualified psychological care. It is not a clinical protocol. |

The five legacy conceptual diagrams remain in `03_Visual_Assets/` and their editable sources remain in `04_Original_Diagrams/`. Preserve them in the package. If used in the main body, label them as original conceptual models rather than measured causal models or effect estimates.

## Data integrity rules for charts

Use the PNG charts together with the CSV files in `03_Visual_Assets/source_data/` and the reproducible script `create_charts.py`. Do not redraw the numbers manually. Put the original DOI or institutional link directly beneath each statistical figure.

Li et al. (2023) reports 15 studies and 1,744 participants. Depression is g=0.644 with a 95% CI of 0.17–1.12. Psychological distress is g=0.70 with a 95% CI of 0.18–1.22. Psychological well-being is g=0.32 with a 95% CI of −0.13–0.78. Heterogeneity is I²=95.3% for distress and I²=91.3% for well-being.

Sha et al. (2024) reports 14 studies and 286 participants. The pooled Hedges’ g is −0.552 with a 95% Knapp–Hartung CI of −0.877 to −0.226. I² is 71%, and individual study sample sizes range from 4 to 42.

The OECD (2026) survey covers more than 22,000 workers and more than 8,000 employers across 13 OECD countries plus Japan. Keep the worker panel and employer panel separate because the questions and denominators differ.

Lee et al. (2025) analyzes 936 retained examples from 319 knowledge workers. Creation accounts for 374 examples, information for 303, and advice for 259. Participants reported critical-thinking activity for 555 examples. These percentages describe task examples, not all workers, and the measure is self-reported.

De Freitas et al. reports five studies on AI companions and loneliness. The package uses a qualitative evidence map because the verified source does not provide numerical effect sizes in the abstract. Do not invent values.

## Table formatting

The theory comparison table in Chapter 7 should remain a three-column table with compact but readable text. Use a dark navy header row and alternating pale teal rows.

The evidence table in Chapter 8 should remain a four-column table. Give the “Design and sample” and “Limitation” columns enough width to prevent unreadable wrapping. Keep sample sizes, effect sizes, confidence intervals, and study limitations exactly as written.

## Citations and references

Use numbered in-text citations in square brackets, matching the reference list. Keep DOI URLs as clickable hyperlinks where available. Keep direct publication or institutional links for sources without DOIs. Do not convert a conceptual statement into a measured result. Do not merge general-purpose chatbot evidence with purpose-built mental-health intervention evidence.

## Elements that must not be modified or omitted

- The balanced treatment of benefits and risks.
- The distinction between association, experimental evidence, and causal claims.
- The statement that AI chatbots and wellness apps do not replace qualified mental-health providers or emergency services.
- The limitations of the loneliness meta-analysis, including heterogeneity, small study sizes, and possible small-study effects.
- The cognitive-offloading trade-off between immediate performance and later memory or learning.
- The adolescent safeguards and human-relationship recommendations.
- The evidence-quality and ethics limitations in the verification report.
- The bracketed institutional placeholders until verified details are provided.
- The complete reference list and direct source links.
- The visual distinction between original conceptual artwork and quantitative evidence charts.

## Final production checks

Before exporting the PDF, confirm that every chapter appears once, every subsection is present, the two manuscript tables are readable, all new editorial images and five statistical charts are present, figure numbering is sequential, citations match references, URLs are clickable, and no placeholder has been silently filled with invented information. Confirm that every chart remains legible at A4 print size and that its source, denominator, metric, and limitation are visible in the caption or adjacent note.
