# AI in the design workflow, from usability analysis to code

> I built AI skills that automate design steps, an AI-first design system and a design-to-code workflow.

- Author: Leandro Monteiro, Product Designer Specialist | UX Designer
- Company: Víssimo
- Role: UX Designer Specialist (consultant)
- Period: May 2026 to Nov 2026
- Team: 
- Platform: Wine e-commerce sites and apps (web, iOS and Android) and internal systems
- Topics: AI applied to design, AI-first design system, Design to code, Automation

## Results in numbers

- **1 design system**: for 3 brands (Víssimo, Grand Cru and Evino) with light and dark themes and accessibility (WCAG AA) built in from the start
- **9 plugins**: I built for the internal AI skills marketplace: design system, product analysis, benchmarking and product knowledge
- **10 analyses**: of usage and heuristics done with AI in one month, each cut from ~2 days to ~3 hours (~60 hours saved)
- **46 components**: production-ready React components, generated straight from Figma, covering 3 brands

## Context

- At Víssimo I worked as a UX consultant with one clear goal: use AI so the design team could ship faster without losing quality or its research foundation.
- Víssimo is the group behind Grand Cru and Evino, with e-commerce sites, apps and internal systems. Each brand had its own component library, and the design team produced analyses and specs by hand.

## The problem

Much of the team's time went into repetitive work: consolidating test findings, documenting components and turning screens into development specs.

## What I did

- A single, AI-first design system: one system for all three brands, in light and dark themes. Four token layers (primitives, brand, theme and dimension), a shadcn/ui component base and WCAG AA contrast in every combination. Switching brand and theme on the root frame is enough for the whole screen to adapt, without touching components.
- Docs for people and for agents: a usage guide for designers and developers, plus written rules so AI generates screens and code using tokens only, never loose colors or spacing.
- Design to code: the Figma library exports a package that a script turns into CSS variables, a Tailwind theme and React components. The same code feeds three Lovable projects, one per brand, that update on their own with every change.
- AI skills in the internal marketplace (Claude Code plugins anyone on the team installs with one command): I built 9 plugins, including the multi-brand design system skill, bench-maker (UX benchmarks in FigJam), a product guru (answers questions only from the product knowledge base, with sources) and a chain of product analysis skills (usage analysis, usage patterns, heuristics, voice of the customer, A/B tests and improvement insights) that share findings in a common format and have automated tests.
- AI-assisted usability analysis: the skills combine Microsoft Clarity and Google Analytics data with what customers say, and deliver reports where every number is tied to a period, sample and source. Automated routines collect data daily and produce the analysis every two weeks.

## Decisions and trade-offs

- AI speeds up synthesis, but decisions stay human. I kept validating findings myself to avoid wrong conclusions.
- Documenting the design system for agents demanded stricter naming than a traditional one, and that rigor helped the people on the team too.

## Results

- One design system for 3 brands and 2 themes, with 46 production-ready React components generated straight from Figma.
- 9 AI plugins built for the internal skills marketplace.
- 10 usage and heuristic analyses in November 2026, covering Evino and Grand Cru sites, apps and wine clubs. With AI, each one went from ~2 days to ~3 hours, about 60 hours saved that month.

## What I bring to the next team

A design process that combines user research with AI automation, ready to be adapted to another product.

Page: https://leandro-monteiro.com/en/cases/vissimo.html
