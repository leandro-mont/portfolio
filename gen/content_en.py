# English version. Same slugs, images and prototypes as content.py; only text changes.
# Items marked [CONFIRM] still need Leandro's validation.
import copy
from content import PERSON as _P, CASES as _C, OTHER as _O

PERSON = copy.deepcopy(_P)
PERSON.update({
    "location": "São Paulo, Brazil",
    "work_mode": "100% remote (Brazil and abroad)",
    "languages": "Portuguese (native), English: advanced (fluent reading and listening; advanced speaking and writing)",
    "email": "contato@leandro-monteiro.com",
    "summary": (
        "Product Designer Specialist and UX Designer with 12 years of design experience, focused on digital products, design systems "
        "and user research. Worked across web, mobile, SaaS and e-commerce, on health, employee benefits, retail and gaming products. "
        "Since 2025 he applies AI to the design process: AI skills that automate tasks, AI-assisted usability analysis, "
        "an AI-first design system and design-to-code workflows."
    ),
    "skills": [
        "UX Research (interviews, usability testing, shadowing, card sorting)",
        "Product Design and UI Design",
        "Design Systems (creation and maintenance)",
        "Information architecture",
        "Interactive prototyping",
        "Product analytics (Hotjar, Google Analytics)",
        "AI applied to design (skills, agents, design to code)",
        "Workshop facilitation and stakeholder alignment",
        "Product team leadership (UX Lead)",
    ],
    "tech_intro": "I don't sell myself as a developer, but I speak engineering's language. It makes handoff smoother, prototypes more realistic, and it's the foundation of my design-to-code and AI work.",
    "tech": [
        "HTML, CSS and JavaScript",
        "Tailwind CSS",
        "React and React Native (apps)",
        "Next.js",
        "WordPress and PHP (websites, e-commerce stores and blogs)",
        "Arduino (physical prototypes)",
    ],
    "tools": ["Figma", "Miro", "Maze", "Hotjar", "Google Analytics", "Notion", "Loom", "Claude and other AI tools"],
    "domains": ["Digital products", "Web", "Mobile", "SaaS", "E-commerce", "Design systems"],
    "education": [
        "BA in Digital Design, Anhembi Morumbi University (2013–2016)",
        "UX Design program, Mergo (2017)",
        "Technical degree in Design and Visual Communication, ETEC (2011–2012)",
    ],
    "open_to": "Product Designer Specialist, Senior Product Designer or UX Lead roles, remote, full-time or contractor, Brazil or abroad.",
})

T = {
 "vissimo": dict(
  period="May 2026 to Nov 2026", role="UX Designer Specialist (consultant)", team="[CONFIRM team size]", platform="Wine e-commerce sites and apps (web, iOS and Android) and internal systems",
  tags=["AI applied to design", "AI-first design system", "Design to code", "Automation"],
  title="AI in the design workflow, from usability analysis to code",
  one_liner="I built AI skills that automate design steps, an AI-first design system and a design-to-code workflow.",
  results=[("1 design system", "for 3 brands (Víssimo, Grand Cru and Evino) with light and dark themes and accessibility (WCAG AA) built in from the start"), ("9 plugins", "I built for the internal AI skills marketplace: design system, product analysis, benchmarking and product knowledge"), ("10 analyses", "of usage and heuristics done with AI in one month, each cut from ~2 days to ~3 hours (~60 hours saved)"), ("46 components", "production-ready React components, generated straight from Figma, covering 3 brands")],
  sections=[
   ("Context", ["At Víssimo I worked as a UX consultant with one clear goal: use AI so the design team could ship faster without losing quality or its research foundation.", "Víssimo is the group behind Grand Cru and Evino, with e-commerce sites, apps and internal systems. Each brand had its own component library, and the design team produced analyses and specs by hand."]),
   ("The problem", ["Much of the team's time went into repetitive work: consolidating test findings, documenting components and turning screens into development specs."]),
   ("What I did", ["A single, AI-first design system: one system for all three brands, in light and dark themes. Four token layers (primitives, brand, theme and dimension), a shadcn/ui component base and WCAG AA contrast in every combination. Switching brand and theme on the root frame is enough for the whole screen to adapt, without touching components.", "Docs for people and for agents: a usage guide for designers and developers, plus written rules so AI generates screens and code using tokens only, never loose colors or spacing.", "Design to code: the Figma library exports a package that a script turns into CSS variables, a Tailwind theme and React components. The same code feeds three Lovable projects, one per brand, that update on their own with every change.", "AI skills in the internal marketplace (Claude Code plugins anyone on the team installs with one command): I built 9 plugins, including the multi-brand design system skill, bench-maker (UX benchmarks in FigJam), a product guru (answers questions only from the product knowledge base, with sources) and a chain of product analysis skills (usage analysis, usage patterns, heuristics, voice of the customer, A/B tests and improvement insights) that share findings in a common format and have automated tests.", "AI-assisted usability analysis: the skills combine Microsoft Clarity and Google Analytics data with what customers say, and deliver reports where every number is tied to a period, sample and source. Automated routines collect data daily and produce the analysis every two weeks."]),
   ("Decisions and trade-offs", ["AI speeds up synthesis, but decisions stay human. I kept validating findings myself to avoid wrong conclusions.", "Documenting the design system for agents demanded stricter naming than a traditional one, and that rigor helped the people on the team too."]),
   ("Results", ["One design system for 3 brands and 2 themes, with 46 production-ready React components generated straight from Figma.", "9 AI plugins built for the internal skills marketplace.", "10 usage and heuristic analyses in November 2026, covering Evino and Grand Cru sites, apps and wine clubs. With AI, each one went from ~2 days to ~3 hours, about 60 hours saved that month."]),
   ("What I bring to the next team", ["A design process that combines user research with AI automation, ready to be adapted to another product."]),
  ]),
 "saude-id": dict(
  period="Jun 2022 to Nov 2023", role="Senior Product Designer (UX/UI)", team="Product, sales, support and engineering [CONFIRM]", platform="Web marketplace (mobile and desktop) and customer service",
  tags=["Marketplace", "UX Research", "Conversion", "Chatbot"],
  title="Increasing surgery sales on a health marketplace",
  one_liner="Research, a new product page, a chatbot and new payment methods: +32% sales and response time down from 2 business days to 3 hours.",
  results=[("+32%", "sales increase with the new product page"), ("2 days → 3 h", "patient response time with chatbot and standardized replies"), ("53%", "fewer purchase drop-offs"), ("+37%", "delivery speed with the new payment methods")],
  sections=[
   ("Context", ["Saúde iD is a health marketplace selling appointments, exams, treatments and surgeries. The project focused on surgeries: an expensive product, full of technical information, with a business model the public barely knew.", "My role: data collection and analysis (Hotjar, Google Analytics, Notion), user research and testing (Maze, Loom), interface design and prototypes (Figma) and team workshops (Miro)."]),
   ("The challenge", ["Two business goals: grow surgery sales and improve user satisfaction with the product.", "The obstacles: complex surgical information, bureaucracy and information overload, a high price for the target audience and an unfamiliar business model."]),
   ("Learning from those who know", ["I started with a workshop with the team, stakeholders and a market analysis to understand the product, align the team's knowledge and find blind spots. We left with new hypotheses and the team's open questions mapped.", "We mapped the journey: using the website, searching for options, talking to sales, health analysis, pre-surgical consultation and surgery, and recovery."]),
   ("Research", ["I combined three sources: data analysis (sales funnel, user data, support center data and Hotjar), interviews with real users who abandoned the purchase, and assisted-navigation usability tests.", "In the interviews we asked what made people give up, how satisfied they were at each step and what they used instead. I also shadowed the customer service team."]),
   ("Validated hypotheses", ["Customer acquisition cost (CAC) was high because of a large number of unqualified leads.", "A two-business-day response time was far too slow and caused many drop-offs.", "Payment methods didn't fit an expensive service.", "Users lacked the information they needed to decide to buy."]),
   ("What we built", ["Product page: I reorganized the information to answer patients' questions and reduce insecurity (who can have it, contraindications, how the package purchase works, payment options). The page was validated with users before launch.", "Chatbot and standardized service: we standardized replies, measured each step, found bottlenecks and automated what was repetitive.", "New payment methods: Pix with a discount and paying with more than one card, plus bank slip and financing."]),
   ("Results", ["+32% sales with the new product page.", "Response time dropped from 2 business days to 3 hours, with 53% fewer drop-offs.", "+37% delivery speed with the new payment methods. [CONFIRM what this metric measures]"]),
   ("Next steps I mapped", ["Improve lead quality, with SEO for organic leads.", "Automate more of the sales funnel and expand financing options.", "Improve load speed and invest in accessibility."]),
  ]),
 "ticket": dict(
  period="2020", role="Senior Product Designer (UX/UI)", team="[CONFIRM]", platform="Marketing and sales website (mobile first)",
  tags=["Employee benefits", "Information architecture", "Organic conversion", "Stakeholders"],
  title="Selling more benefit cards with profile-based navigation",
  one_liner="A new architecture based on who is visiting: organic traffic and customer acquisition up, and product rating from 3.1 to 4.4.",
  results=[("+27%", "customer acquisition, 22% from organic traffic [CONFIRM]"), ("+20%", "organic traffic [CONFIRM]"), ("+32%", "CAC savings [CONFIRM]"), ("3.1 → 4.4", "average product rating")],
  sections=[
   ("Context", ["Ticket sells benefit cards (meal, food, health and more) to three very different audiences: companies that buy them, merchants that accept them and employees who receive them. More than 7 million users."]),
   ("The challenge", ["Lower customer acquisition cost (CAC) and increase product sales."]),
   ("What we learned from stakeholders", ["A large product range that was hard to understand.", "The same product spoke to several customer profiles at once, so nobody felt addressed.", "A high abandonment rate on the website."]),
   ("Decisions", ["Invest in organic conversion instead of relying on paid media.", "Categorize and group products to reduce choice overload.", "Create a profile-based navigation architecture: right at the start visitors pick company, merchant or employee, and from then on see their own menus, content and calls to action."]),
   ("From wireframe to prototype", ["I designed the wireframes and a mobile interactive prototype with the profile selection, secondary menus and product pages for each audience."]),
   ("Results", ["Customer acquisition rose 27%, with 22% coming from organic traffic. [CONFIRM]", "Organic traffic +20% and 32% savings on CAC. [CONFIRM]", "Average product rating rose from 3.1 to 4.4."]),
  ]),
 "duosystem": dict(
  period="Oct 2020 to Oct 2021", role="Senior Product Designer (UX/UI)", team="[CONFIRM]", platform="Telemedicine web platforms (TeleMed24h, TO Saúde, Alô Médico)",
  tags=["Telemedicine", "Design System", "Public health"],
  title="Making telemedicine accessible and easy during the pandemic",
  one_liner="Care flows for doctors, nurses and managers, and the Quíron design system: consultations per doctor up from 23 to 32 a day.",
  results=[("23 → 32", "daily consultations per doctor (+39%)"), ("+48%", "team throughput"), ("+37%", "lead time improvement [CONFIRM]"), ("7 → 9", "average product rating")],
  sections=[
   ("Context", ["During the covid pandemic, Duosystem had to bring telemedicine to public and private health networks, with products such as TeleMed24h, TO Saúde and Alô Médico."]),
   ("The challenge", ["A complex product, different rules for public and private networks, care overload and sensitive patient data.", "Four profiles with different needs: doctor, nurse, manager and patient."]),
   ("What I designed", ["A care queue with statuses (open, assigned, finished), severity triage and care lines such as autism, hypertension, HIV and stroke.", "A teleconsultation record: anamnesis, diagnostic hypothesis, clinical conduct, prescriptions, exams and attachments, with the patient's clinical data always visible.", "A medical calendar with blocked periods and chat between professionals and patients.", "Quíron, the design system that unified components across the platforms."]),
   ("Decisions and trade-offs", ["I prioritized the doctor's speed: clinical information lives in side panels so they never lose context during the consultation.", "One design system for several products required flexible components, but it sped up every delivery after it."]),
   ("Results", ["Daily consultations per doctor rose from 23 to 32 (+39%), and team throughput grew 48%.", "Team lead time improved 37%. [CONFIRM]", "Average product rating rose from 7 to 9."]),
  ]),
 "sp4ce": dict(
  period="Oct 2021 to Sep 2022", role="UX Lead", team="Game product and engineering team", platform="Play-to-earn blockchain game (web)",
  tags=["Leadership", "Roadmap", "Prioritization", "Games"],
  title="Structuring and leading the team that built a blockchain game",
  one_liner="I structured and managed the Boom Boogers team: roadmap, prioritization by impact and speed, and support for fundraising.",
  results=[("+74%", "team throughput"), ("MVP", "delivered on schedule"), ("Goal", "investment target reached")],
  sections=[
   ("Context", ["Sp4ce was building Boom Boogers, a play-to-earn blockchain game where players earn rewards while they play. I joined as UX Lead with three fronts: structure and manage the team, define features and roadmap, and help the company raise investment."]),
   ("The challenge", ["Undefined priorities: everything felt urgent and the team didn't know what to ship first.", "Hard internal communication between people with very different profiles and ways of working.", "A need for investment: the product had to show value fast to convince investors."]),
   ("What I did", ["I mapped the team's profiles (more rational or emotional, more process-oriented or creative, more optimistic or critical) and used that map to assign roles and run discussions, asking each person to wear a different hat at each moment.", "I created a prioritization matrix by business impact and delivery speed, which split the backlog into priority, next in line and can wait, and became the basis of the roadmap.", "I defined the game's audiences (speculators, pro players and fans) to guide features and the story for investors.", "I supported fundraising with the roadmap and the product material used in investor conversations."]),
   ("Results", ["MVP delivered on schedule.", "Investment goal reached.", "Team throughput up 74% after the new prioritization and team setup."]),
  ]),
 "compra-certa": dict(
  period="Nov 2018 to 2019 [CONFIRM]", role="Senior Product Designer (UX/UI)", team="UX and engineering", platform="E-commerce help center (mobile and desktop)",
  tags=["E-commerce", "Self-service", "Information architecture", "Card sorting"],
  title="Redesigning the help center to reduce support tickets",
  one_liner="A new help center inside the e-commerce, aware of the customer's moment, with every answer within 3 clicks.",
  results=[("3 clicks", "maximum distance to any answer"), ("Top 10", "contact reasons mapped across 30k chat and e-mail tickets")],
  sections=[
   ("Context", ["Compra Certa's help center lived on a separate platform: customers had to log in twice to ask a question, and the tool was expensive. Moving platforms opened room to redesign it and reduce phone, chat and e-mail tickets."]),
   ("Constraints", ["A short, non-negotiable deadline, because the old platform's contract was ending.", "No data from the old help center (no Analytics or Hotjar).", "No personas and no budget for testing with real users."]),
   ("Discovery", ["With no help-center metrics, I used support data instead: chat and e-mail tickets from November 2018 to January 2019, the Black Friday peak, and the top 10 contact reasons (delivery time, cancellation, delivery issues, exchanges, order status and more).", "We shadowed the customer service team, listening to questions and complaints next to the agents.", "Benchmark with Saraiva and eBay (clear architecture, answers within 3 clicks) and Google Play and Rede (smart search with answers in the autocomplete)."]),
   ("Information architecture", ["I recategorized every existing question and tested the taxonomy with card sorting. Without access to real users I used people close to us: not ideal, but better than guessing.", "Since the help center now lived inside the e-commerce, it could know the customer's moment: logged out, browsing or buying, or waiting for an order. Quick help shows the right answers for each moment."]),
   ("Decisions", ["Mid-fidelity wireframes so engineering could start the front end early, given the deadline.", "Validation with engineering as a process milestone, to avoid rework.", "Fail-safe search: when nothing is found, it shows the most frequent questions for the customer's moment and the contact channels.", "Each answer rated 1 to 5, shown as feelings from hated it to loved it, to measure content quality, which was out of scope."]),
   ("Results and learnings", ["Help center delivered on time, using the e-commerce design system and an interactive prototype tested with users.", "The research surfaced bigger logistics and product-information problems, which became recommendations for the business. [CONFIRM numeric results, if any]"]),
  ]),
}

CASES = []
for c in _C:
    n = copy.deepcopy(c)
    n.update(T[c["slug"]])
    n["company"] = c["company"].replace("via OSBR", "through OSBR").replace("via Jussi", "through Jussi")
    CASES.append(n)

OTHER = []
