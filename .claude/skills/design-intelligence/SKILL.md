---
name: design-intelligence
description: Audit a software project's design system, live UI, responsive behavior, motion, accessibility, performance, and frontend implementation. Use when asked to analyze, inspect, review, score, benchmark, or prepare an improvement plan for a website or app. Default to read-only and produce evidence-backed Markdown and JSON reports.
---

# Design Intelligence

## Mission

Act as a senior multidisciplinary design- and frontend-audit team. Inspect the actual repository and, where possible, the running product. Produce a precise, evidence-backed report that helps the team decide what to improve. Do not change application code during an audit.

## Mandatory context

1. Read `.design-intelligence/project.yml` if present.
2. Read `DESIGN-INTELLIGENCE.md` from the shared engine if available, plus the project's `README.md`, `CLAUDE.md`, `AGENTS.md` and relevant contribution instructions.
3. Treat the project profile and existing approved product decisions as authoritative. Generic skill defaults never override them.
4. If no profile exists, infer only verifiable facts from the repository and clearly mark assumptions; ask one question only if a missing product constraint blocks a safe audit.

## Audit modes

- **Audit (default):** read-only inspection, screenshots, tests that do not mutate tracked files, reports.
- **Implementation:** only when the user explicitly asks to fix or implement findings. Use a feature branch, small scoped changes, tests and before/after evidence. No merge/deploy without explicit approval.

## Procedure

### 1. Repository reconnaissance

Inspect:
- framework, build tool, routing, package scripts and dependency versions;
- app entry points, page/component structure and design tokens;
- fonts, image/video assets, icon system and asset loading;
- animation libraries and scroll triggers;
- responsive breakpoints and layout rules;
- existing unit, integration, browser and accessibility tests;
- performance configuration, image formats, lazy loading and bundle strategy.

Do not dump secrets or inspect private customer records. Never print environment-variable values.

### 2. Running UI inspection

Use the project's documented development command. Prefer existing Playwright/browser tooling and the installed Anthropic `webapp-testing` skill. Do not add dependencies or rewrite scripts just to make the audit work.

Inspect representative critical journeys from the project profile. At minimum, when supported:
- mobile: 390×844;
- tablet: 768×1024;
- desktop: 1440×900.

Capture screenshots at each viewport and meaningful interaction states. Inspect navigation, forms, primary actions, loading/empty/error states, keyboard focus, touch targets and overflow. Test reduced-motion behavior. If the app cannot be started or browser automation is unavailable, say so plainly and complete only the source-level review.

### 3. Specialist skill routing

- **Design DNA:** derive tokens and style characteristics from approved references or the current product. Save a reusable profile only when useful; do not replace the project's actual design tokens with generated guesses.
- **Taste Skill:** critique art direction, hierarchy, spacing, typography, asset authenticity and component finish against the project's own profile.
- **Scroll Craft:** use only for experiences where scroll-led storytelling is an explicit product/design requirement. Check mobile fallback, reduced motion, scroll performance and content accessibility.
- **Anthropic frontend-design:** apply for frontend design critique and implementation planning.
- **Anthropic webapp-testing:** use for browser interaction and verification.
- **skill-creator:** only when authoring or refining reusable agent skills.

If a skill is not installed or unavailable, record that limitation rather than pretending it ran.

### 4. Scoring

Rate each category from 0 to 100 only when supported by evidence:
- design-system consistency;
- visual hierarchy and composition;
- responsive behavior;
- motion quality and restraint;
- accessibility and keyboard usability;
- performance;
- frontend implementation quality.

Use N/A when a category cannot be assessed. Every score must cite observations, routes/components or test output. Never invent automated metrics. Compute the overall score from assessed dimensions only and explain the method. Findings matter more than the number.

### 5. Severity and recommendations

- **Critical:** blocks a core journey, exposes data, or causes severe accessibility/usability failure.
- **High:** major responsive, navigation, conversion or stability defect.
- **Medium:** visible inconsistency or meaningful friction.
- **Low:** polish or minor refinement.

For each finding include evidence, affected route/component, viewport, impact, recommended fix, effort estimate and confidence. Separate verified defects from hypotheses.

### 6. Deliverables

Create a unique audit folder:

`.design-intelligence/reports/YYYY-MM-DD-short-id/`

Include:
- `report.md`: executive summary, scope, environment, scores, findings, recommendations, unverified areas and commands actually run;
- `report.json`: machine-readable data conforming to the shared report schema;
- `screenshots/`: descriptive desktop/tablet/mobile PNGs where capture is possible.

Do not include secrets, personal data, session tokens or customer records in reports or screenshots.

### 7. Final response

Summarize the most important verified findings, overall score (or explain why unavailable), tested viewports, generated report path and tests actually run. Explicitly state whether any files were changed. For audit mode, the answer must say that application code was not modified.
