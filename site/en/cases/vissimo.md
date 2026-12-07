# I taught AI to do the design team's boring work

_Víssimo case study: AI applied to design, multi-brand design system and design to code_

> I built 9 AI plugins, an AI-first design system for Víssimo, Grand Cru and Evino, and a workflow that takes Figma straight to React. Usage analyses alone saved about 60 hours in one month.

- Author: Leandro Monteiro, Product Designer Specialist | UX Designer
- Company: Víssimo
- Role: UX Designer Specialist (consultant)
- Period: May 2026 to Nov 2026
- Team: 
- Platform: Wine e-commerce sites and apps (web, iOS and Android) and internal systems
- Topics: AI applied to design, AI-first design system, Design to code, Automation

## Results in numbers

- **1 design system**: for 3 brands (Víssimo, Grand Cru and Evino), with light and dark themes and WCAG AA accessibility built in
- **9 plugins**: I built for the internal AI skills marketplace: design system, product analysis, benchmarking and product knowledge
- **2 days → 3 h**: per usage and heuristic analysis done with AI. 10 analyses in one month, about 60 hours saved
- **46 components**: production-ready React components, generated straight from Figma, covering all 3 brands

## Context

- I joined Víssimo as a UX consultant with a clear mission: use AI so the design team could ship faster, without losing quality and without dropping research.
- Víssimo is the group behind Grand Cru and Evino. It runs e-commerce sites, apps and internal systems, and each brand had its own component library. Analyses and specs were done by hand.

## The problem

Much of the team's time went into repetitive work: consolidating test findings, documenting components and turning screens into development specs.

## What I did

- One design system for all three brands, built for AI from day one. Four token layers, primitives, brand, theme and dimension, a shadcn/ui component base and WCAG AA contrast in every combination. I switch brand and theme on the root frame and the whole screen adapts, without touching a single component.
- Docs for people and for agents. I wrote a usage guide for designers and developers, plus rules so AI generates screens and code using tokens only, never loose colors or spacing.
- From Figma to code. The library exports a package that a script turns into CSS variables, a Tailwind theme and React components. The same code feeds three Lovable projects, one per brand, that update on their own with every change.
- 9 AI plugins in the internal skills marketplace, which anyone on the team installs with one command in Claude Code. They include the multi-brand design system skill, bench-maker, which builds UX benchmarks in FigJam, a product guru that answers questions only from the product knowledge base and cites the source, and a chain of six analysis skills: usage, usage patterns, heuristics, voice of the customer, A/B tests and improvement insights. They share findings in a common format and have automated tests.
- AI-assisted usability analysis. The skills combine Microsoft Clarity and Google Analytics data with what customers say, and every number in the report comes with its period, sample and source. Automated routines collect data daily and produce a new analysis every two weeks.

## Decisions and trade-offs

- AI speeds up synthesis, but decisions stay human. I kept validating findings myself before any of them became a recommendation.
- Writing the design system for agents demanded much stricter naming than a regular one. That rigor ended up helping the people on the team too.

## Results

- One design system for 3 brands and 2 themes, with 46 production-ready React components generated straight from Figma.
- 9 AI plugins built for the internal skills marketplace.
- 10 usage and heuristic analyses in November 2026, covering Evino and Grand Cru sites, apps and wine clubs. With AI, each one went from about 2 days to 3 hours, around 60 hours saved that month.

## What I bring to the next team

A way of working that combines user research with AI automation, and that adapts to any product. If your team loses hours to repetitive work, that's exactly the kind of problem I like to solve.

Page: https://leandro-monteiro.com/en/cases/vissimo.html
