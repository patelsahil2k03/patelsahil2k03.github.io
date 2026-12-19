# U-14 — Projects and case studies have no visuals

| Priority | Status | Area | Owner | Opened | Updated |
|---|---|---|---|---|---|
| P1 | Done 2026-12-20: 10 system figures, 7 Mermaid architecture diagrams, 3 public-repo screenshots, and LinkedIn award/hackathon/certificate photos wired; client-masked production screenshots (B1) await owner | ui | UI agent; Sahil (B1 screenshots) | 2026-11-23 | 2026-12-20 |

## Finding

Only one of ten case studies has a diagram, and no project card has an image. The owner asked for "visual understanding in projects". References that earn trust (Lilian Weng, Maggie Appleton) explain systems with figures.

## Evidence

`caseStudies.ts` (`architectureDiagram` set on one study, `image` on none); `projects.ts` (`image` on none); `Project.image` and `CaseStudy.image` are not rendered at all.

## Done so far

Recorded only.

**2026-11-23:** Four production case studies have pipeline figures drawn from their own text (`figure` in `caseStudies.ts`, `SystemFigure`); articles lead with them; the architecture diagram scrolls on phones.

**2026-11-24:** figures added for the six remaining studies (HealthTech content pipeline, forecasting comparison, Photoshop plugin, ForeSight, question-paper NLP, small-bird detection), each drawn only from its own study's text, no figures inside. All ten articles now lead with Figure 1.

**2026-12-20:** Added Mermaid `architectureDiagram` + `architectureCaption` to six more case studies (`fintech-lambda-scrapers`, `foodtech-meal-chatbot`, `healthtech-ops-platform`, `fitness-microservice-platform`, `foresight-risk-prediction`, `edtech-question-paper-nlp`, bringing Mermaid diagrams to 7 of 10), wired three verified public-repo visual assets (`fruit-detection-app.webp`, `bird-detection-samples.webp`, `kanad-shield-mobile.webp`) into `ProjectsSection`, `ResearchSection`, and `CaseStudyArticle`, and verified all Mermaid SVGs and images render with zero broken images or console errors in headless Chromium.

**2026-12-20 (LinkedIn capture):** Wired public-safe photos and certificates from the owner's LinkedIn posts into recognition: AI Catalyst 2026, Team Star Award, AI-Manthan, Odoo Hackathon 2026 finale, CHARUSAT convocation, ICTIS 2024 and ICRAIC 2024 presentation certificates, and the NPTEL Cloud Computing Elite certificate. The university AWS Academy certificate stays unpublished because its printed wording overstates the course (`F-18`). Verified on the local preview at 1440 and 375: images decode, no horizontal overflow, captions present.

## Next action

Wire owner-supplied client-masked production screenshots (`B1`) when supplied.

**Owner:** UI agent; Sahil (B1 screenshots)  
**Done when:** Every production case study and featured project has a figure that explains it, readable on a phone.

---
*Single source of truth for U-14. Update this file in place; `docs/PENDING_TASKS.md` only indexes it.*
