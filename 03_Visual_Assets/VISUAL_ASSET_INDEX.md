# Visual asset library and index

## Production direction

The redesigned package uses a premium scientific-editorial system rather than a flowchart-heavy presentation. The new visuals are original project assets created for this publication. The five legacy Mermaid diagrams remain in the package as editable conceptual material and optional appendix figures, but they are no longer the primary visual language.

## Asset inventory and placement

| Asset | Type | Source / license | Intended placement | Caption / scientific treatment |
|---|---|---|---|---|
| `editorial/cover_human_mind_ai.png` | Original editorial image | Generated for this project; original project artwork | Cover | *The human mind in the age of artificial intelligence.* Use as a visual cover image, not as evidence. |
| `neuroscience/brain_cognitive_processes.png` | Original scientific editorial illustration | Generated for this project; original project artwork | Chapter 1 or Chapter 7, after the section introducing attention, memory, decision-making, cognitive control, and emotional processing | *Cognitive processes relevant to human–AI interaction.* Conceptual illustration; it does not localize functions to unsupported brain regions. |
| `emotional_and_social/emotional_attachment_ai_companionship.png` | Original editorial image | Generated for this project; original project artwork | Chapter 4, after the section on companionship, loneliness, and simulated empathy | *Perceived companionship and simulated empathy.* Editorial illustration; not a prevalence estimate. |
| `emotional_and_social/social_relationships_digital_companionship.png` | Original documentary-style image | Generated for this project; original project artwork | Chapter 4, after the section on offline relationships and social substitution | *Digital companionship in the context of real-world relationships.* Use as a conceptual scene, not as a measured outcome. |
| `photography/age_groups_ai_interaction.png` | Original five-panel editorial composition | Generated for this project; original project artwork | Chapter 5 opening | *AI interaction across the life course.* The panels support the chapter structure and do not represent a risk score or representative sample. |
| `neuroscience/ai_mental_health_human_oversight.png` | Original scientific editorial illustration | Generated for this project; original project artwork | Chapter 6, after the section on qualified human oversight and escalation | *AI-supported mental-health tools under qualified human oversight.* Conceptual illustration; not a clinical protocol. |
| `editorial/cognitive_offloading_scaffold.png` | Original conceptual editorial illustration | Generated for this project; original project artwork | Chapter 3 or Chapter 7, after the cognitive-offloading discussion | *Delegating cognition versus using AI as a learning scaffold.* Conceptual comparison; not a measured effect estimate. |
| `statistical_infographics/chart1_ai_conversational_agents_forest.png` | Deterministic forest-style chart | Generated from verified Li et al. (2023) values | Chapter 2 or Chapter 6 evidence section | *AI conversational agents and mental-health outcomes.* 15 studies, 1,744 participants. Report Hedges’ g, 95% CIs, and heterogeneity directly beneath the figure. |
| `statistical_infographics/chart2_relational_agents_loneliness.png` | Deterministic effect-size chart | Generated from verified Sha et al. (2024) values | Chapter 4 evidence section | *Relational agents and loneliness.* 14 studies, 286 participants; individual study samples ranged from 4 to 42; I²=71%. |
| `statistical_infographics/chart3_oecd_ai_job_anxiety.png` | Deterministic two-panel statistical infographic | Generated from OECD (2026) survey values | Chapter 3 section on work, uncertainty, and psychological stress | *AI at work: perceived job-security risk and reported employer headcount change.* Keep worker and employer denominators separate. |
| `statistical_infographics/chart4_genai_critical_thinking.png` | Deterministic donut-chart evidence graphic | Generated from Lee et al. (2025) CHI values | Chapter 3 or Chapter 7 section on cognitive offloading and critical thinking | *How knowledge workers report using GenAI at work.* Percentages refer to 936 retained task examples, not all workers; critical thinking is self-reported. |
| `statistical_infographics/chart5_ai_companions_five_studies.png` | Deterministic five-study evidence map | Generated from De Freitas et al. (2025, issue year 2026) findings | Chapter 4 evidence section | *AI companions and loneliness: five-study evidence map.* This figure intentionally uses no invented effect sizes. |

## Editable and data sources

- `source_data/create_charts.py` contains the reproducible plotting code.
- `source_data/chart1_li_2023.csv` contains the Li et al. (2023) pooled outcomes.
- `source_data/chart2_sha_2024.csv` contains the Sha et al. (2024) pooled estimate, confidence interval, heterogeneity, and sample-size range.
- `source_data/chart3_oecd_workers.csv` and `source_data/chart3_oecd_employers.csv` contain the separate OECD worker and employer panels.
- `source_data/chart4_lee_2025_task_examples.csv` contains the task-example counts and percentages.
- The five legacy conceptual diagrams and their editable Mermaid sources remain in the top-level asset and original-diagram folders. Use at most one process flowchart in the main body, preferably the mental-health governance figure if a process view is needed.

## Verified source citations for statistical figures

1. **Li et al. (2023).** *The effectiveness of artificial intelligence conversational agents in improving mental health: systematic review and meta-analysis.* npj Digital Medicine. DOI: https://doi.org/10.1038/s41746-023-00979-5. Verified values: 15 studies, 1,744 participants; depression g=0.644 (95% CI 0.17–1.12); distress g=0.70 (95% CI 0.18–1.22); well-being g=0.32 (95% CI −0.13–0.78); I²=95.3% for distress and 91.3% for well-being.
2. **Sha et al. (2024).** *Efficacy of relational agents for loneliness across age groups: a systematic review and meta-analysis.* BMC Public Health. DOI: https://doi.org/10.1186/s12889-024-19153-x. Verified values: 14 studies, 286 participants, individual study n=4–42; Hedges’ g=−0.552; 95% Knapp–Hartung CI −0.877 to −0.226; I²=71%.
3. **OECD (2026).** *The employment impact of AI: evidence from the 2026 OECD AI surveys of employers and workers.* DOI: https://doi.org/10.1787/2d7de510-en. Verified scope: more than 22,000 workers and more than 8,000 employers across 13 OECD countries plus Japan. Worker panel: 16% extremely/very worried, 39% moderately/slightly worried, 43% not worried, 8% knew of AI-related job losses. Employer panel: 39% reported increased headcount, 11% decreased headcount, and 1% said AI was a major factor in headcount reductions.
4. **Lee et al. (2025).** *The effects of generative AI on critical thinking: self-reported reductions in cognitive effort and confidence effects.* CHI Conference. DOI: https://doi.org/10.1145/3706598.3713778. Verified scope: 319 knowledge workers, 936 retained examples; Creation 374, Information 303, Advice 259; 555 examples (59.29%) were reported as involving critical-thinking activity.
5. **De Freitas et al. (2025; issue year 2026).** *AI Companions Reduce Loneliness.* Journal of Consumer Research. DOI: https://doi.org/10.1093/jcr/ucaf040. The abstract reports five studies covering user reviews, an experimental comparison with human interaction and YouTube viewing, a one-week longitudinal design, feeling heard as a mechanism, and a robustness check. No effect sizes or percentages are added to the chart because they were not reported in the verified abstract.

## Licensing and attribution policy

The seven editorial and conceptual images are original project artwork generated for this package. The five quantitative charts are original deterministic plots generated from the cited sources. Cite the original studies directly below every statistical figure. Do not reuse third-party article screenshots or publisher figures without checking the article license and credit line. Do not add institutional logos until the university identity and authorization are verified.

## Print and accessibility requirements

All new raster assets are PNG files with large pixel dimensions suitable for A4 placement at approximately 300 DPI after final sizing. Keep captions outside the image where possible. Do not place paragraphs of tiny text inside illustrations. Preserve strong contrast, provide descriptive alt text, and keep the navy/teal/amber/burgundy color semantics consistent across chapters.
