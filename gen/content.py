# Conteúdo do portfólio (fonte única). O build.py gera HTML, Markdown, llms.txt etc.
# Tudo marcado com [CONFIRMAR] precisa da validação do Leandro antes de publicar.
# Voz: primeira pessoa, frases curtas, sem travessão e sem ponto e vírgula (skill my-writing-style).

SITE = "https://leandro-monteiro.com"

PERSON = {
    "name": "Leandro Monteiro",
    "title": "Product Designer Specialist | UX Designer",
    "location": "São Paulo, Brasil",
    "work_mode": "100% remoto (Brasil e exterior)",
    "languages": "Português (nativo), Inglês avançado (fluente em leitura e compreensão; fala e escrita em nível avançado)",
    "email": "contato@leandro-monteiro.com",
    "linkedin": "https://www.linkedin.com/in/leandro-monteiro/",
    # Texto de abertura da home (pessoas). O summary abaixo vai para meta description, JSON-LD, llms.txt e currículo em Markdown (robôs e IA).
    "lede": (
        "Há 12 anos transformo problemas complexos em produtos simples, sempre medindo o impacto. "
        "Entre os resultados estão uma página de produto que vendeu 28% mais, um atendimento que passou de 2 dias para 3 horas "
        "e um design system que atende 3 marcas. Hoje aplico IA para que times de design entreguem mais rápido, sem abrir mão da pesquisa."
    ),
    "summary": (
        "Sou Product Designer Specialist e UX Designer sênior, com 12 anos de experiência em produtos digitais. "
        "Trabalho com UX research, UI design, design systems e IA aplicada a design, com experiência forte em saúde, "
        "benefícios, e-commerce e games. Resultados que entreguei: +28% em vendas num marketplace de saúde, atendimento "
        "de 2 dias úteis para 3 horas, consultas por médico de 23 para 32 por dia e um design system para 3 marcas com "
        "46 componentes React gerados do Figma."
    ),
    "skills": [
        "UX Research: entrevistas, testes de usabilidade, shadowing e card sorting",
        "Product Design e UI Design, do wireframe ao protótipo navegável",
        "Design systems multimarca, do token ao componente em código",
        "Arquitetura de informação e jornadas do usuário",
        "Análise de dados de produto com Hotjar, Google Analytics e Microsoft Clarity",
        "IA aplicada a design: skills, agentes e design to code",
        "Workshops e alinhamento com stakeholders",
        "Liderança de time de produto como UX Lead",
    ],
    "tech_intro": "Não atuo como desenvolvedor, mas domino a linguagem da engenharia. Isso torna o handoff mais fluido, os protótipos mais realistas e sustenta meu trabalho com design to code e IA.",
    "tech": [
        "HTML, CSS e JavaScript",
        "Tailwind CSS",
        "React e React Native (apps)",
        "Next.js",
        "WordPress e PHP (sites, e-commerces e blogs)",
        "Arduino (protótipos físicos)",
    ],
    "tools": ["Figma", "Miro", "Maze", "Hotjar", "Google Analytics", "Microsoft Clarity", "Notion", "Loom", "Claude e outras ferramentas de IA"],
    "domains": ["Produtos digitais", "Saúde", "Web", "Mobile", "SaaS", "E-commerce", "Design systems"],
    "education": [
        "Design Digital, Universidade Anhembi Morumbi (2013–2016)",
        "Formação em UX Design, Mergo (2017)",
        "Técnico em Design e Comunicação Visual, ETEC (2011–2012)",
    ],
    "open_to": "Estou aberto a vagas remotas de Product Designer Specialist, Senior Product Designer, UX Designer ou UX Lead, CLT ou PJ, no Brasil ou no exterior.",
}

CASES = [
 {
  "slug": "vissimo",
  "img": "vissimo.png",
  "company": "Víssimo",
  "year": "2026",
  "period": "mai/2026 a nov/2026",
  "role": "UX Designer Specialist (consultor)",
  "team": "Único designer, com produto e desenvolvimento",
  "platform": "E-commerces e apps de vinho (web, iOS e Android) e sistemas internos",
  "tags": ["IA aplicada a design", "Design System AI first", "Design to code", "Automação"],
  "title": "IA no fluxo de design, da análise de usabilidade ao código",
  "seo_title": "Case Víssimo: IA aplicada a design, design system multimarca e design to code",
  "one_liner": "Desenvolvi 9 plugins de IA, um design system AI first para Víssimo, Grand Cru e Evino e um fluxo de design to code do Figma para React. Somente nas análises de uso, a economia foi de cerca de 60 horas em um mês.",
  "proto": None,
  "results": [
    ("1 design system", "para 3 marcas (Víssimo, Grand Cru e Evino), com temas claro e escuro e acessibilidade WCAG AA desde a base"),
    ("9 plugins", "de IA que criei para o marketplace interno de skills: design system, análise de produto, benchmark e base de produto"),
    ("2 dias → 3 h", "por análise de uso e heurística feita com IA. Foram 10 análises em um mês, cerca de 60 horas economizadas"),
    ("46 componentes", "React prontos para produção, gerados direto do Figma, cobrindo as 3 marcas"),
  ],
  "sections": [
    ("Contexto", [
      "Entrei na Víssimo como consultor de UX com um objetivo claro: aplicar IA para que o time de design entregasse mais rápido, sem perder qualidade nem a base em pesquisa.",
      "A Víssimo é o grupo da Grand Cru e da Evino. São e-commerces, apps e sistemas internos, e cada marca tinha a própria biblioteca de componentes. Análises e especificações eram produzidas manualmente.",
    ]),
    ("O problema", [
      "Grande parte do tempo do time era consumida por tarefas repetitivas: consolidar achados de testes, documentar componentes e traduzir telas em especificações para o desenvolvimento.",
    ]),
    ("O que eu fiz", [
      "Um design system para as três marcas, pensado para IA desde o início. Tokens em quatro camadas, primitivos, marca, tema e dimensão, base de componentes shadcn/ui e contraste WCAG AA em todas as combinações. Basta trocar a marca e o tema no frame raiz para a tela inteira se adaptar, sem alterar nenhum componente.",
      "Documentação para pessoas e para agentes. Escrevi um guia de uso para designers e devs e regras para que a IA gere telas e código apenas com tokens, nunca com valores soltos de cor ou espaçamento.",
      "Do Figma para o código. A biblioteca exporta um pacote que um script converte em variáveis CSS, tema do Tailwind e componentes React. O mesmo código alimenta três projetos no Lovable, um por marca, que se atualizam automaticamente a cada mudança, e também foi aplicado no código do e-commerce.",
      "9 plugins de IA no marketplace interno de skills, que qualquer pessoa do time instala com um comando no Claude Code. Entre eles estão a skill do design system multimarca, o bench-maker, que monta benchmarks de UX no FigJam, o guru de produto, que responde dúvidas apenas com base na documentação de produto e cita a fonte, e uma cadeia de seis skills de análise: uso, padrões de uso, heurística, voz do cliente, testes A/B e insights de melhoria. Elas trocam achados num formato comum e têm testes automáticos.",
      "Análise de usabilidade com IA. As skills cruzam dados do Microsoft Clarity e do Google Analytics com o que os clientes dizem, e cada número do relatório vem com período, amostra e fonte. Rotinas automáticas coletam os dados todo dia e geram uma análise nova a cada quinze dias.",
    ]),
    ("Decisões e trade-offs", [
      "Comecei pelo design system e não pelos plugins. Sem tokens bem nomeados, a IA gerava telas inconsistentes, então a base precisava vir primeiro.",
      "Um design system único para as três marcas em vez de uma biblioteca por marca. Os tokens em quatro camadas deram mais trabalho no começo, mas qualquer ajuste passou a valer para as três de uma vez.",
      "Usei o shadcn/ui como base em vez de criar componentes do zero. Abri mão de um pouco de identidade própria e ganhei velocidade e um código que a IA já conhece bem.",
      "A IA acelera a síntese, mas a decisão continua humana. Mantive sob minha responsabilidade a validação dos achados antes de qualquer recomendação.",
      "Documentar o design system para agentes exigiu uma nomenclatura mais rigorosa do que a de um design system tradicional, e esse rigor também beneficiou as pessoas do time.",
    ]),
    ("Resultados", [
      "Um design system para 3 marcas e 2 temas, com 46 componentes React prontos para produção, gerados direto do Figma.",
      "9 plugins de IA criados para o marketplace interno de skills. Eles entraram no dia a dia do design para acelerar novos layouts e testar ideias num momento de redefinir a cara do produto.",
      "O site foi totalmente redesenhado e a nova versão está no ar. Muitas das ideias vieram das explorações rápidas de layout e dos benchmarks feitos com os plugins.",
      "10 análises de uso e heurísticas em novembro de 2026, cobrindo os sites, os apps e os clubes da Evino e da Grand Cru. Com IA, cada análise passou de cerca de 2 dias para 3 horas, uma economia de aproximadamente 60 horas no mês.",
    ]),
    ("O que eu faria diferente", [
      "Envolveria os devs mais cedo na nomenclatura dos tokens, para o pacote exportado do Figma já nascer no formato que o código usa.",
    ]),
    ("O que levo para o próximo time", [
      "Um processo de design que combina pesquisa com usuários e automação com IA, pronto para ser adaptado a outros produtos. Reduzir o trabalho repetitivo para que o time foque em decisões de produto é o tipo de desafio que mais me motiva.",
    ]),
  ],
 },
 {
  "slug": "saude-id",
  "img": "saude.png",
  "company": "Saúde iD",
  "year": "2023",
  "period": "jun/2022 a nov/2023",
  "role": "Product Designer Sênior (UX/UI)",
  "team": "Único designer, com produto, vendas, atendimento e desenvolvimento",
  "platform": "Marketplace web (mobile e desktop) e atendimento",
  "tags": ["Marketplace", "UX Research", "Conversão", "Chatbot"],
  "title": "Aumentando as vendas de cirurgias em um marketplace de saúde",
  "seo_title": "Case Saúde iD: UX research e +28% em vendas num marketplace de saúde",
  "one_liner": "Conduzi a pesquisa com usuários que desistiram da compra, redesenhei a página de produto e participei da criação do chatbot e dos novos meios de pagamento. As vendas cresceram 28% e o tempo de resposta caiu de 2 dias úteis para 3 horas.",
  "proto": "https://www.figma.com/design/SpAaoEYLvPVuB4k8oqfmCq/",
  "results": [
    ("+28%", "em vendas com a nova página de produto"),
    ("2 dias → 3 h", "no tempo de resposta ao paciente, com chatbot e atendimento padronizado"),
    ("-36%", "na desistência da compra"),
    ("+37%", "na velocidade de entrega de novos layouts com o novo design system, medida pelo throughput das sprints"),
  ],
  "sections": [
    ("Contexto", [
      "A Saúde iD é um marketplace que vende consultas, exames, tratamentos e cirurgias. Meu foco foi cirurgia, o produto mais desafiador: alto custo, muita informação técnica e um modelo de negócio pouco conhecido pelo público.",
      "Atuei de ponta a ponta: análise de dados com Hotjar, Google Analytics e Notion, pesquisas e testes com usuários no Maze e no Loom, interfaces e protótipos no Figma e workshops com o time no Miro.",
    ]),
    ("O desafio", [
      "Eram dois objetivos de negócio: aumentar as vendas de cirurgias e elevar a satisfação do usuário com o produto.",
      "Os principais obstáculos eram: informação cirúrgica complexa, burocracia e excesso de informação, um preço alto para o público e um modelo de negócio desconhecido.",
    ]),
    ("Aprendendo com quem já entende", [
      "Comecei com um workshop com o time e os stakeholders, junto com uma análise de mercado. O objetivo era alinhar o conhecimento do time e identificar pontos cegos. Saímos com hipóteses novas e com as dúvidas do time mapeadas.",
      "Depois desenhamos a jornada inteira: usar o site, buscar opções, conversar com vendas, análise de saúde, consulta pré-cirúrgica e cirurgia, e recuperação.",
    ]),
    ("Pesquisa", [
      "Cruzei três fontes: dados quantitativos, como funil de vendas, perfil dos usuários, central de suporte e Hotjar, entrevistas com pessoas reais que desistiram da compra e testes de usabilidade com navegação assistida.",
      "Nas entrevistas, investiguei o motivo da desistência, a satisfação em cada etapa e qual alternativa a pessoa escolheu. Também fiz shadowing na central de atendimento.",
    ]),
    ("As hipóteses validadas", [
      "O custo de aquisição (CAC) era alto devido ao grande volume de leads não qualificados.",
      "O tempo de resposta de dois dias úteis era lento e causava muitas desistências.",
      "Os meios de pagamento não eram adequados a um serviço de alto custo.",
      "O paciente não tinha a informação de que precisava para decidir a compra.",
    ]),
    ("O que construímos", [
      "Página de produto. Reorganizei o conteúdo em torno das dúvidas do paciente: quem pode fazer, contraindicações, como funciona o pacote e como pagar. Validei a página com usuários antes de ela ir para o ar.",
      "Chatbot e atendimento padronizado. Padronizamos as respostas, medimos cada etapa, identificamos gargalos e automatizamos o que era repetitivo.",
      "Novos meios de pagamento: Pix com desconto e pagamento com mais de um cartão, além de boleto e financiamento.",
      "Design system Neuron: tipografia, cores e componentes que aceleraram a criação de novos layouts.",
    ]),
    ("Decisões e trade-offs", [
      "Atacar o atendimento junto com a página. A desistência acontecia depois do clique, na espera pela resposta, então melhorar só a interface não resolveria.",
      "Uma página de produto com mais conteúdo em vez de uma página enxuta. Havia o risco de sobrecarregar o paciente, então organizei tudo pelas dúvidas reais que apareceram nas entrevistas.",
    ]),
    ("Resultados", [
      "+28% em vendas com a nova página de produto.",
      "O tempo de resposta caiu de 2 dias úteis para 3 horas, e a desistência foi reduzida em 36%.",
      "+37% na velocidade de entrega de novos layouts com o design system Neuron, medida pelo throughput das sprints.",
    ]),
    ("O que eu faria diferente", [
      "Olharia a qualidade dos leads desde o começo. O CAC alto vinha de leads não qualificados, e esse ponto acabou ficando para depois.",
      "Mediria a satisfação do paciente em cada etapa da jornada desde o início, para ter um antes e depois mais completo.",
    ]),
    ("Próximos passos que deixei mapeados", [
      "Melhorar a qualidade dos leads, com foco em SEO para leads orgânicos.",
      "Automatizar mais o funil de venda e ampliar as opções de financiamento.",
      "Ganhar velocidade de carregamento e investir em acessibilidade.",
    ]),
  ],
 },
 {
  "slug": "sp4ce",
  "featured": False,
  "img": "sp4ce.png",
  "company": "Sp4ce Games (Boom Boogers)",
  "year": "2022",
  "period": "out/2021 a set/2022",
  "role": "UX Lead",
  "team": "Liderança do time de produto e desenvolvimento do jogo",
  "platform": "Jogo blockchain play-to-earn (web)",
  "tags": ["Liderança", "Roadmap", "Priorização", "Games"],
  "title": "Estruturando e gerenciando um time para desenvolver um jogo blockchain",
  "seo_title": "Case Sp4ce Games: UX Lead, roadmap e priorização num jogo blockchain",
  "one_liner": "Como UX Lead, estruturei o time, criei a matriz de priorização que deu origem ao roadmap e apoiei a empresa a atingir a meta de captação de investimento.",
  "proto": None,
  "results": [
    ("+74%", "de throughput do time"),
    ("MVP", "entregue no prazo"),
    ("Meta", "de captação de investimento alcançada"),
  ],
  "sections": [
    ("Contexto", [
      "A Sp4ce estava criando o Boom Boogers, um jogo blockchain play-to-earn, em que o jogador ganha recompensas enquanto joga. Entrei como UX Lead com três frentes: estruturar e liderar o time, definir funcionalidades e roadmap, e ajudar a empresa a captar investimento.",
    ]),
    ("O desafio", [
      "Prioridades indefinidas: tudo parecia urgente e o time não sabia o que entregar primeiro.",
      "Comunicação interna difícil entre pessoas com perfis e formas de trabalhar muito diferentes.",
      "O produto precisava mostrar valor rápido para convencer investidores.",
    ]),
    ("O que eu fiz", [
      "Mapeei o perfil de cada pessoa do time: mais racional ou emocional, mais de processo ou mais criativa, mais otimista ou mais crítica. Usei esse mapa para distribuir papéis e conduzir as discussões, pedindo que cada um vestisse um chapéu diferente em cada momento.",
      "Criei uma matriz de priorização por impacto no negócio e velocidade de entrega. Ela organizou o backlog em prioridade, a seguir e pode esperar, e se tornou a base do roadmap.",
      "Defini os públicos do jogo, especuladores, pró-players e fãs, para orientar as funcionalidades e a narrativa para investidores.",
      "Preparei o roadmap e o material de produto usados nas conversas com investidores.",
    ]),
    ("Resultados", [
      "MVP entregue no prazo.",
      "Meta de captação de investimento alcançada.",
      "Throughput do time 74% maior depois da nova priorização e da nova organização do time.",
    ]),
  ],
 },
 {
  "slug": "ticket",
  "img": "ticket.png",
  "company": "Ticket (Edenred), via OSBR",
  "year": "2020",
  "period": "2020",
  "role": "Product Designer Sênior (UX/UI)",
  "team": "Único designer, com produto e desenvolvimento",
  "platform": "Site institucional e de vendas (mobile first)",
  "tags": ["Benefícios", "Arquitetura de informação", "Conversão orgânica", "Stakeholders"],
  "title": "Aumentando a venda de cartões de benefício com um entendimento profundo dos stakeholders",
  "seo_title": "Case Ticket: arquitetura de informação por perfil num site de benefícios",
  "one_liner": "Três públicos distintos dividiam um único portal. Criamos uma página inicial que funciona como porteira e um portal para cada perfil: +20% em acessos orgânicos, +27% em novos clientes, 32% de economia com CAC e avaliação de 3,1 para 4,4.",
  "proto": "https://www.figma.com/design/NQ5R116g1B1UaXXjT0fnhv/",
  "results": [
    ("+27%", "na aquisição de novos clientes, 22% vinda de acessos orgânicos"),
    ("+20%", "em acessos orgânicos"),
    ("+32%", "de economia no custo de aquisição de clientes (CAC)"),
    ("3,1 → 4,4", "na avaliação média do produto"),
  ],
  "sections": [
    ("Contexto", [
      "A Ticket vende cartões de benefício, como alimentação, refeição e saúde, para três públicos bem diferentes: empresas que contratam, estabelecimentos que aceitam e pessoas que recebem o benefício. São mais de 7 milhões de usuários.",
    ]),
    ("O desafio", [
      "Reduzir o custo de aquisição de clientes (CAC) e vender mais, aumentando os acessos orgânicos e o número de novos clientes. Até então, todos os públicos se misturavam em um único portal.",
    ]),
    ("O que descobrimos com os stakeholders", [
      "Um portfólio de produtos extenso e difícil de entender.",
      "O mesmo produto falava com vários perfis ao mesmo tempo, então ninguém se sentia atendido.",
      "Alta taxa de abandono no site.",
    ]),
    ("Decisões", [
      "Apostar em conversão orgânica em vez de depender de mídia paga.",
      "Agrupar os produtos em categorias para facilitar a escolha.",
      "Separar o site por perfil. A página inicial passou a funcionar como uma porteira: o visitante indica se é empresa, estabelecimento ou usuário e entra em um portal próprio, com menus, conteúdos e um tom de comunicação mais claro para o seu perfil. Isso acrescenta um clique antes do conteúdo, mas cada pessoa chega ao lugar certo.",
      "Começar pelo protótipo mobile, porque a maior parte dos acessos vinha do celular.",
    ]),
    ("Do wireframe ao protótipo", [
      "Desenhei os wireframes e um protótipo navegável mobile com a escolha de perfil, os menus secundários e as páginas de produto de cada público.",
      "SEO e conteúdo participaram desde os wireframes, o que foi muito importante para o crescimento orgânico.",
    ]),
    ("Resultados", [
      "A aquisição de novos clientes subiu 27%, e 22% veio de acessos orgânicos.",
      "Os acessos orgânicos cresceram 20%, com economia de 32% no CAC.",
      "A avaliação média do produto subiu de 3,1 para 4,4.",
    ]),
    ("O que eu faria diferente", [
      "Testaria com usuários dos três perfis, e não só com stakeholders.",
      "Mediria o abandono de cada perfil logo depois da porteira, para saber qual portal precisava de mais ajuste.",
    ]),
  ],
 },
 {
  "slug": "duosystem",
  "img": "duo.png",
  "company": "Duosystem",
  "year": "2021",
  "period": "out/2020 a out/2021",
  "role": "Product Designer Sênior (UX/UI)",
  "team": "Único designer, com produto e desenvolvimento",
  "platform": "Plataformas web de telemedicina (TeleMed24h, TO Saúde, Alô Médico)",
  "tags": ["Telemedicina", "Design System", "Saúde pública"],
  "title": "Tornando a telemedicina acessível e fácil durante a pandemia de covid",
  "seo_title": "Case Duosystem: telemedicina e design system, +39% de consultas por médico",
  "one_liner": "Desenhei os fluxos de atendimento de médicos, enfermeiros e gestores e criei o Quíron, design system que unificou as plataformas. As consultas diárias por médico aumentaram 39%.",
  "proto": None,
  "results": [
    ("23 → 32", "consultas diárias por médico (+39%)"),
    ("+48%", "de throughput do time"),
    ("7 → 9", "na avaliação média do produto"),
  ],
  "sections": [
    ("Contexto", [
      "Na pandemia de covid, a Duosystem precisou levar telemedicina para redes públicas e privadas, com produtos como TeleMed24h, TO Saúde e Alô Médico.",
    ]),
    ("O desafio", [
      "Um produto complexo, com regras diferentes para rede pública e privada, atendimento sobrecarregado e dados sensíveis de pacientes.",
      "Quatro perfis com necessidades bem diferentes: médico, enfermeiro, gestor e paciente.",
    ]),
    ("O que desenhei", [
      "Uma fila de atendimentos com status de aberto, assumido e finalizado, classificação por gravidade e linhas de cuidado como TEA, hipertensão, HIV e AVC.",
      "O prontuário da teleconsulta: anamnese, hipótese diagnóstica, conduta clínica, prescrições, exames e anexos, com os dados clínicos do paciente sempre à vista.",
      "Agenda médica com bloqueio de períodos e chat entre profissionais e pacientes.",
      "O Quíron, design system que unificou os componentes de todas as plataformas, documentado desde o primeiro componente.",
    ]),
    ("Decisões e trade-offs", [
      "Priorizei a agilidade do médico: as informações clínicas ficam em painéis laterais para que ele não perca o contexto durante a consulta.",
      "Um design system para vários produtos exigiu componentes mais flexíveis, mas acelerou significativamente as entregas seguintes.",
      "Uma interface por perfil, médico, enfermeiro, gestor e paciente, em vez de uma tela única com permissões. São mais telas para manter, mas cada pessoa vê só o que precisa.",
      "Fila ordenada por gravidade em vez de ordem de chegada, porque na pandemia a urgência importava mais do que o horário.",
    ]),
    ("Resultados", [
      "As consultas diárias por médico subiram de 23 para 32 (+39%), e o throughput do time cresceu 48%.",
      "A avaliação média do produto subiu de 7 para 9.",
    ]),
    ("O que eu faria diferente", [
      "Faria mais sessões de observação com médicos em consultas reais, mesmo remotas.",
    ]),
  ],
 },
 {
  "slug": "compra-certa",
  "featured": False,
  "img": "compra.png",
  "company": "Compra Certa (Whirlpool), via Jussi",
  "year": "2019",
  "period": "nov/2018 a 2019 [CONFIRMAR]",
  "role": "Product Designer Sênior (UX/UI)",
  "team": "Único designer, com desenvolvimento",
  "platform": "Central de ajuda do e-commerce (mobile e desktop)",
  "tags": ["E-commerce", "Self-service", "Arquitetura de informação", "Card sorting"],
  "title": "Reduzindo custos e melhorando a experiência do cliente com uma central de ajuda self-service",
  "seo_title": "Case Compra Certa: central de ajuda self-service e arquitetura de informação",
  "one_liner": "Sem dados da central anterior e com prazo curto, analisei mais de 30 mil chamados de chat e e-mail para entender as dúvidas dos clientes. O resultado foi uma central contextual ao momento da compra, com qualquer resposta a até 3 cliques.",
  "proto": None,
  "results": [
    ("-28%", "de chamados no atendimento"),
    ("3 cliques", "de distância máxima até qualquer resposta"),
    ("30 mil+", "chamados de chat e e-mail analisados para achar os 10 principais motivos de contato"),
  ],
  "sections": [
    ("Contexto", [
      "A central de ajuda do Compra Certa ficava em outra plataforma. O cliente precisava fazer login duas vezes para tirar uma dúvida, e a ferramenta tinha custo alto. A mudança de plataforma abriu a oportunidade de redesenhar a central e reduzir chamados por telefone, chat e e-mail.",
    ]),
    ("Restrições", [
      "Prazo curto e sem negociação, porque o contrato da plataforma antiga ia vencer.",
      "Nenhum dado da central antiga, nem Analytics, nem Hotjar.",
      "Sem personas e sem verba para testar com usuários reais.",
    ]),
    ("Discovery", [
      "Sem métricas da central, recorri aos dados do atendimento: mais de 30 mil chamados de chat e e-mail entre novembro de 2018 e janeiro de 2019, pico de Black Friday, e os 10 principais motivos de contato, como prazo de entrega, cancelamento, troca e status do pedido.",
      "Fizemos shadowing na central de atendimento, ouvindo dúvidas e reclamações ao lado dos atendentes.",
      "Fiz benchmark com Saraiva e eBay, que têm arquitetura clara e respostas a 3 cliques, e com Google Play e Rede, que respondem já no autocomplete da busca.",
    ]),
    ("Arquitetura de informação", [
      "Recategorizei todas as perguntas e testei a nova taxonomia com card sorting. Sem acesso a usuários reais, conduzi o teste com pessoas próximas, uma alternativa limitada, mas melhor do que decidir sem evidências.",
      "Como a central passou a viver dentro do e-commerce, ela sabe em que momento o cliente está: não logado, pesquisando ou comprando, ou aguardando o pedido. A ajuda rápida mostra as respostas certas para cada momento.",
    ]),
    ("Decisões", [
      "Wireframes de média fidelidade para o desenvolvimento adiantar o front, já que o prazo era curto.",
      "Validação com o time de desenvolvimento como marco do processo, para evitar retrabalho.",
      "Busca à prova de falha: quando não encontra nada, mostra as dúvidas mais frequentes do momento do cliente e os canais de contato.",
      "Cada resposta pode ser avaliada de 1 a 5, com sentimentos de odiei a adorei, para medir a qualidade do conteúdo, que estava fora do escopo.",
    ]),
    ("Resultados e aprendizados", [
      "Central entregue no prazo, usando o design system do e-commerce, com protótipo navegável testado com usuários.",
      "Os chamados no atendimento caíram 28%.",
      "A pesquisa revelou problemas maiores de logística e de informação técnica dos produtos, que se tornaram recomendações para o negócio.",
      "Um desses achados gerou um ganho rápido: muitos clientes não sabiam que era possível pagar com mais de um cartão. Incluímos a frase “pague com mais de um cartão” ao lado da opção do Mercado Pago e a conversão nessa modalidade subiu, sem tirar venda das outras formas de pagamento.",
    ]),
    ("O que eu faria diferente", [
      "Instalaria Analytics e Hotjar no primeiro dia, para ter um antes e depois.",
      "Defenderia um teste com clientes reais, mesmo pequeno, em vez de testar só com pessoas próximas.",
      "Trataria o conteúdo das respostas como parte do escopo, porque é ele que resolve a dúvida do cliente.",
    ]),
  ],
 },
]

OTHER = []
