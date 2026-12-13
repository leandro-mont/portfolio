# English version. Same slugs, images and prototypes as content.py; only text changes.
# Items marked [CONFIRM] still need Leandro's validation.
# Voice: first person, short sentences, no em dashes or semicolons.
import copy
from content import PERSON as _P, CASES as _C, OTHER as _O

PERSON = copy.deepcopy(_P)
PERSON.update({
    "location": "São Paulo, Brazil",
    "work_mode": "100% remote (Brazil and abroad)",
    "languages": "Portuguese (native), English: advanced (fluent reading and listening; advanced speaking and writing)",
    "email": "contato@leandro-monteiro.com",
    "lede": (
        "For 12 years I've turned complex problems into simple products, always measuring the impact. "
        "Results include a product page that sold 28% more, a support response time cut from 2 days to 3 hours "
        "and a design system serving 3 brands. Today I apply AI to help design teams deliver faster without giving up research."
    ),
    "summary": (
        "I'm a senior Product Designer Specialist and UX Designer with 12 years of experience in digital products. "
        "I work across UX research, UI design, design systems and AI applied to design, with deep experience in health, "
        "employee benefits, e-commerce and gaming. Results I've delivered: +28% sales on a health marketplace, support "
        "response time from 2 business days to 3 hours, daily consultations per doctor from 23 to 32, and one design system "
        "for 3 brands with 46 React components generated from Figma."
    ),
    "skills": [
        "UX Research: interviews, usability testing, shadowing and card sorting",
        "Product Design and UI Design, from wireframe to interactive prototype",
        "Multi-brand design systems, from tokens to coded components",
        "Information architecture and user journeys",
        "Product analytics with Hotjar, Google Analytics and Microsoft Clarity",
        "AI applied to design: skills, agents and design to code",
        "Workshop facilitation and stakeholder alignment",
        "Product team leadership as UX Lead",
    ],
    "tech_intro": "I don't work as a developer, but I'm fluent in engineering's language. It makes handoff smoother, prototypes more realistic, and underpins my design-to-code and AI work.",
    "tech": [
        "HTML, CSS and JavaScript",
        "Tailwind CSS",
        "React and React Native (apps)",
        "Next.js",
        "WordPress and PHP (websites, e-commerce stores and blogs)",
        "Arduino (physical prototypes)",
    ],
    "tools": ["Figma", "Miro", "Maze", "Hotjar", "Google Analytics", "Microsoft Clarity", "Notion", "Loom", "Claude and other AI tools"],
    "domains": ["Digital products", "Health", "Web", "Mobile", "SaaS", "E-commerce", "Design systems"],
    "education": [
        "BA in Digital Design, Anhembi Morumbi University (2013–2016)",
        "UX Design program, Mergo (2017)",
        "Technical degree in Design and Visual Communication, ETEC (2011–2012)",
    ],
    "open_to": "I'm open to remote Product Designer Specialist, Senior Product Designer, UX Designer or UX Lead roles, full-time or contractor, in Brazil or abroad.",
})

T = {
 "vissimo": dict(
  period="May 2026 to Nov 2026", role="UX Designer Specialist (consultant)", team="Sole designer, with product and engineering", platform="Wine e-commerce sites and apps (web, iOS and Android) and internal systems",
  tags=["AI applied to design", "AI-first design system", "Design to code", "Automation"],
  title="AI in the design workflow, from usability analysis to code", seo_title="Víssimo case study: AI applied to design, multi-brand design system and design to code",
  one_liner="I developed 9 AI plugins, an AI-first design system for Víssimo, Grand Cru and Evino, and a design-to-code workflow from Figma to React. Usage analyses alone saved about 60 hours in one month.",
  results=[("1 design system", "for 3 brands (Víssimo, Grand Cru and Evino), with light and dark themes and WCAG AA accessibility built in"),
           ("9 plugins", "I built for the internal AI skills marketplace: design system, product analysis, benchmarking and product knowledge"),
           ("2 days → 3 h", "per usage and heuristic analysis done with AI. 10 analyses in one month, about 60 hours saved"),
           ("46 components", "production-ready React components, generated straight from Figma, covering all 3 brands")],
  sections=[
   ("Context", ["I joined Víssimo as a UX consultant with a clear goal: apply AI so the design team could deliver faster without losing quality or its research foundation.",
                "Víssimo is the group behind Grand Cru and Evino. It runs e-commerce sites, apps and internal systems, and each brand had its own component library. Analyses and specs were produced manually."]),
   ("The problem", ["Much of the team's time was consumed by repetitive tasks: consolidating test findings, documenting components and turning screens into development specs."]),
   ("What I did", ["One design system for all three brands, built for AI from day one. Four token layers, primitives, brand, theme and dimension, a shadcn/ui component base and WCAG AA contrast in every combination. Switching brand and theme on the root frame is enough for the whole screen to adapt, without changing any component.",
                   "Docs for people and for agents. I wrote a usage guide for designers and developers, plus rules so AI generates screens and code using tokens only, never loose colors or spacing.",
                   "From Figma to code. The library exports a package that a script turns into CSS variables, a Tailwind theme and React components. The same code feeds three Lovable projects, one per brand, that update automatically with every change, and it was also applied in the e-commerce code.",
                   "9 AI plugins in the internal skills marketplace, which anyone on the team installs with one command in Claude Code. They include the multi-brand design system skill, bench-maker, which builds UX benchmarks in FigJam, a product guru that answers questions only from the product knowledge base and cites the source, and a chain of six analysis skills: usage, usage patterns, heuristics, voice of the customer, A/B tests and improvement insights. They share findings in a common format and have automated tests.",
                   "AI-assisted usability analysis. The skills combine Microsoft Clarity and Google Analytics data with what customers say, and every number in the report comes with its period, sample and source. Automated routines collect data daily and produce a new analysis every two weeks."]),
   ("Decisions and trade-offs", ["I started with the design system, not the plugins. Without well-named tokens, AI produced inconsistent screens, so the foundation had to come first.",
                                 "One design system for all three brands instead of one library per brand. Four-layer tokens took more work up front, but any change now applies to all three at once.",
                                 "I used shadcn/ui as the base instead of building components from scratch. I gave up a little visual identity and gained speed and code that AI already knows well.",
                                 "AI speeds up synthesis, but decisions stay human. I remained responsible for validating findings before any recommendation.",
                                 "Documenting the design system for agents required stricter naming than a traditional one, and that rigor benefited the people on the team as well."]),
   ("Results", ["One design system for 3 brands and 2 themes, with 46 production-ready React components generated straight from Figma.",
                "9 AI plugins built for the internal skills marketplace. They became part of the design team's daily work, speeding up new layouts and idea testing while the product was being redefined.",
                "The website was fully redesigned and the new version is live. Many of its ideas came from rapid layout explorations and benchmarks made with the plugins.",
                "10 usage and heuristic analyses in November 2026, covering Evino and Grand Cru sites, apps and wine clubs. With AI, each one went from about 2 days to 3 hours, around 60 hours saved that month."]),
   ("What I would do differently", ["I would involve engineers earlier in token naming, so the package exported from Figma would already match the format the code uses."]),
   ("What I bring to the next team", ["A design process that combines user research with AI automation, ready to be adapted to other products. Reducing repetitive work so the team can focus on product decisions is the kind of challenge that motivates me most."]),
  ]),
 "saude-id": dict(
  period="Jun 2022 to Nov 2023", role="Senior Product Designer (UX/UI)", team="Sole designer, with product, sales, support and engineering", platform="Web marketplace (mobile and desktop) and customer service",
  tags=["Marketplace", "UX Research", "Conversion", "Chatbot"],
  title="Designing the experience of a health marketplace and improving sales", seo_title="Saúde iD case study: UX research and +28% sales on a health marketplace",
  one_liner="I led research with users who abandoned the purchase, redesigned the product page and helped create the chatbot and new payment methods. Sales grew 28% and response time dropped from 2 business days to 3 hours.",
  results=[("+28%", "sales with the new product page"), ("2 days → 3 h", "patient response time, with a chatbot and standardized service"), ("-36%", "purchase drop-offs"), ("+37%", "delivery speed for new layouts with the new design system, measured by sprint throughput")],
  sections=[
   ("Context", ["Saúde iD is a marketplace selling appointments, exams, treatments and surgeries. My focus was surgery, the most challenging product: high cost, heavy technical information and a business model few people knew.",
                "I worked end to end: data analysis with Hotjar, Google Analytics and Notion, user research and testing with Maze and Loom, interfaces and prototypes in Figma and team workshops in Miro."]),
   ("The challenge", ["There were two business goals: increase surgery sales and improve user satisfaction with the product.",
                      "The main obstacles were: complex surgical information, bureaucracy and information overload, a high price for the audience and an unfamiliar business model."]),
   ("Learning from those who know", ["I started with a workshop with the team and stakeholders, alongside a market analysis. The goal was to align what everyone knew and find blind spots. We left with new hypotheses and the team's open questions mapped.",
                                     "Then we mapped the whole journey: using the website, searching for options, talking to sales, health analysis, pre-surgical consultation and surgery, and recovery."]),
   ("Research", ["I combined three sources: data, such as the sales funnel, user profiles, support center records and Hotjar, interviews with real people who gave up on the purchase, and assisted-navigation usability tests.",
                 "In the interviews, I explored why people gave up, their satisfaction at each step and which alternative they chose. I also shadowed the customer service team."]),
   ("Validated hypotheses", ["Customer acquisition cost (CAC) was high because too many unqualified leads came in.", "A two-business-day response time was too slow and caused many drop-offs.", "The payment methods were not suited to a high-cost service.", "Patients didn't have the information they needed to decide."]),
   ("What we built", ["Product page. I reorganized everything around patients' questions: who can have the surgery, contraindications, how the package works and how to pay. I validated the page with users before launch.",
                      "Chatbot and standardized service. We standardized replies, measured each step, found the bottlenecks and automated what was repetitive.",
                      "New payment methods: Pix with a discount and paying with more than one card, on top of bank slip and financing.",
                      "Neuron design system: typography, colors and components that sped up the creation of new layouts."]),
   ("Decisions and trade-offs", ["Fix customer service together with the page. Drop-offs happened after the click, while people waited for an answer, so improving the interface alone would not solve it.",
                                 "A product page with more content instead of a lean one. There was a risk of overwhelming patients, so I organized everything around the real questions that came up in the interviews."]),
   ("Results", ["+28% sales with the new product page.", "Response time dropped from 2 business days to 3 hours, and drop-offs fell 36%.", "+37% delivery speed for new layouts with the Neuron design system, measured by sprint throughput."]),
   ("What I would do differently", ["I would look at lead quality from the start. The high CAC came from unqualified leads, and that ended up being left for later.", "I would measure patient satisfaction at each step of the journey from the beginning, for a fuller before and after."]),
   ("Next steps I mapped", ["Improve lead quality, with SEO for organic leads.", "Automate more of the sales funnel and expand financing options.", "Improve load speed and invest in accessibility."]),
  ]),
 "ticket": dict(
  period="2020", role="Senior Product Designer (UX/UI)", team="Sole designer, with product and engineering", platform="Marketing and sales website (mobile first)",
  tags=["Employee benefits", "Information architecture", "Organic conversion", "Stakeholders"],
  title="Increasing benefit card sales through deep stakeholder understanding", seo_title="Ticket case study: profile-based information architecture for a benefits website",
  one_liner="Three distinct audiences shared a single portal. We created a home page that works as a gateway and a dedicated portal for each profile: +20% organic traffic, +27% new customers, 32% CAC savings and a rating from 3.1 to 4.4.",
  results=[("+27%", "new customer acquisition, 22% from organic traffic"), ("+20%", "organic traffic"), ("+32%", "savings on customer acquisition cost (CAC)"), ("3.1 → 4.4", "average product rating")],
  sections=[
   ("Context", ["Ticket sells benefit cards, such as meal, food and health, to three very different audiences: companies that buy them, merchants that accept them and people who receive them. More than 7 million users."]),
   ("The challenge", ["Lower customer acquisition cost (CAC) and sell more by growing organic traffic and new customers. Until then, every audience was mixed into a single portal."]),
   ("What we learned from stakeholders", ["A large product range that was hard to understand.", "The same product spoke to several profiles at once, so nobody felt addressed.", "A high abandonment rate on the website."]),
   ("Decisions", ["Bet on organic conversion instead of relying on paid media.", "Group products into categories to make choosing easier.", "Split the website by profile. The home page became a gateway: visitors say whether they're a company, a merchant or a cardholder and enter their own portal, with menus, content and a clearer tone of voice for their profile. It adds one click before the content, but everyone lands in the right place.", "Start with the mobile prototype, because most visits came from phones."]),
   ("From wireframe to prototype", ["I designed the wireframes and a mobile interactive prototype with profile selection, secondary menus and product pages for each audience.", "SEO and content were involved from the wireframes onward, which was key to the organic growth."]),
   ("Results", ["New customer acquisition rose 27%, with 22% coming from organic traffic.", "Organic traffic grew 20%, with 32% savings on CAC.", "Average product rating rose from 3.1 to 4.4."]),
   ("What I would do differently", ["I would test with users from all three profiles, not only with stakeholders.", "I would measure drop-off for each profile right after the gateway, to know which portal needed more work."]),
  ]),
 "duosystem": dict(
  period="Oct 2020 to Oct 2021", role="Senior Product Designer (UX/UI)", team="Sole designer, with product and engineering", platform="Telemedicine web platforms (TeleMed24h, TO Saúde, Alô Médico)",
  tags=["Telemedicine", "Design System", "Public health"],
  title="Making telemedicine accessible and easy during the covid pandemic", seo_title="Duosystem case study: telemedicine and design system, +39% consultations per doctor",
  one_liner="I designed the care flows for doctors, nurses and managers and created Quíron, the design system that unified the platforms. Daily consultations per doctor increased 39%.",
  results=[("23 → 32", "daily consultations per doctor (+39%)"), ("+48%", "team throughput"), ("7 → 9", "average product rating")],
  sections=[
   ("Context", ["During the covid pandemic, Duosystem had to bring telemedicine to public and private health networks, with products such as TeleMed24h, TO Saúde and Alô Médico."]),
   ("The challenge", ["A complex product, with different rules for public and private networks, overloaded care teams and sensitive patient data.", "Four profiles with very different needs: doctor, nurse, manager and patient."]),
   ("What I designed", ["A care queue with open, assigned and finished statuses, severity triage and care lines such as autism, hypertension, HIV and stroke.",
                        "The teleconsultation record: anamnesis, diagnostic hypothesis, clinical conduct, prescriptions, exams and attachments, with the patient's clinical data always in view.",
                        "A medical calendar with blocked periods and chat between professionals and patients.",
                        "Quíron, the design system that unified the components of every platform, documented from the very first component."]),
   ("Decisions and trade-offs", ["I prioritized the doctor's speed: clinical information sits in side panels so they never lose context during the consultation.", "One design system for several products required more flexible components, but significantly sped up every delivery that followed.", "One interface per profile, doctor, nurse, manager and patient, instead of a single screen with permissions. More screens to maintain, but each person sees only what they need.", "A queue sorted by severity instead of arrival order, because during the pandemic urgency mattered more than time of arrival."]),
   ("Results", ["Daily consultations per doctor rose from 23 to 32 (+39%), and team throughput grew 48%.", "Average product rating rose from 7 to 9."]),
   ("What I would do differently", ["I would run more observation sessions with doctors in real consultations, even remotely."]),
  ]),
 "sp4ce": dict(
  period="Oct 2021 to Sep 2022", role="UX Lead", team="Leading the game's product and engineering team", platform="Play-to-earn blockchain game (web)",
  tags=["Leadership", "Roadmap", "Prioritization", "Games"],
  title="Structuring and managing a team to develop a blockchain game", seo_title="Sp4ce Games case study: UX Lead, roadmap and prioritization for a blockchain game",
  one_liner="As UX Lead, I structured the team, created the prioritization matrix that shaped the roadmap and supported the company in reaching its fundraising goal.",
  results=[("+74%", "team throughput"), ("MVP", "delivered on schedule"), ("Goal", "investment target reached")],
  sections=[
   ("Context", ["Sp4ce was building Boom Boogers, a play-to-earn blockchain game where players earn rewards while they play. I joined as UX Lead with three fronts: structure and lead the team, define features and roadmap, and help the company raise investment."]),
   ("The challenge", ["Undefined priorities: everything felt urgent and the team didn't know what to ship first.", "Difficult internal communication between people with very different profiles and ways of working.", "The product had to show value fast to convince investors."]),
   ("What I did", ["I mapped each person's profile: more rational or emotional, more process-driven or creative, more optimistic or critical. I used that map to assign roles and run discussions, asking each person to wear a different hat at each moment.",
                   "I created a prioritization matrix by business impact and delivery speed. It split the backlog into priority, next and can wait, and became the foundation of the roadmap.",
                   "I defined the game's audiences, speculators, pro players and fans, to guide features and the investor narrative.",
                   "I prepared the roadmap and product materials used in investor conversations."]),
   ("Results", ["MVP delivered on schedule.", "Investment goal reached.", "Team throughput up 74% after the new prioritization and team setup."]),
  ]),
 "compra-certa": dict(
  period="Nov 2018 to 2019 [CONFIRM]", role="Senior Product Designer (UX/UI)", team="Sole designer, with engineering", platform="E-commerce help center (mobile and desktop)",
  tags=["E-commerce", "Self-service", "Information architecture", "Card sorting"],
  title="Reducing costs and improving the customer experience through a Self-Service Help Center", seo_title="Compra Certa case study: self-service help center and information architecture",
  one_liner="With no data from the previous help center and a tight deadline, I analyzed more than 30k chat and e-mail tickets to understand customer questions. The result was a help center tailored to each stage of the purchase, with every answer within 3 clicks.",
  results=[("-28%", "support tickets"), ("3 clicks", "maximum distance to any answer"), ("30k+", "chat and e-mail tickets analyzed to find the top 10 contact reasons")],
  sections=[
   ("Context", ["Compra Certa's help center lived on a separate platform. Customers had to log in twice to ask a question, and the tool was costly. Moving platforms opened the opportunity to redesign it and reduce phone, chat and e-mail tickets."]),
   ("Constraints", ["A short, non-negotiable deadline, because the old platform's contract was ending.", "No data from the old help center, no Analytics and no Hotjar.", "No personas and no budget to test with real users."]),
   ("Discovery", ["With no help-center metrics, I turned to support data instead: more than 30k chat and e-mail tickets from November 2018 to January 2019, the Black Friday peak, and the top 10 contact reasons, such as delivery time, cancellation, exchanges and order status.",
                  "We shadowed the customer service team, listening to questions and complaints next to the agents.",
                  "I benchmarked Saraiva and eBay, which have clear architecture and answers within 3 clicks, and Google Play and Rede, which answer right in the search autocomplete."]),
   ("Information architecture", ["I recategorized every question and tested the new taxonomy with card sorting. Without access to real users, I tested with people close to us, a limited alternative but better than deciding without evidence.",
                                 "Since the help center now lived inside the e-commerce, it knows the customer's moment: logged out, browsing or buying, or waiting for an order. Quick help shows the right answers for each moment."]),
   ("Decisions", ["Mid-fidelity wireframes so engineering could start the front end early, given the deadline.", "Validation with engineering as a process milestone, to avoid rework.", "Fail-safe search: when nothing is found, it shows the most frequent questions for the customer's moment and the contact channels.", "Each answer can be rated 1 to 5, shown as feelings from hated it to loved it, to measure content quality, which was out of scope."]),
   ("Results and learnings", ["Help center delivered on time, using the e-commerce design system, with an interactive prototype tested with users.",
                              "Support tickets dropped 28%.",
                              "The research surfaced bigger logistics and product-information problems, which became recommendations for the business.",
                              "One of those findings led to a quick win: many customers didn't know they could pay with more than one card. We added “pay with more than one card” next to the Mercado Pago option and conversion in that payment method went up, without taking sales from the others."]),
   ("What I would do differently", ["I would install Analytics and Hotjar on day one, to have a before and after.", "I would push for a test with real customers, even a small one, instead of testing only with people close to us.", "I would treat answer content as part of the scope, because that is what actually solves the customer's question."]),
  ]),
}

CASES = []
for c in _C:
    n = copy.deepcopy(c)
    n.update(T[c["slug"]])
    n["company"] = c["company"].replace("via OSBR", "through OSBR").replace("via Jussi", "through Jussi")
    CASES.append(n)

OTHER = []
