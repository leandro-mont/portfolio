# Conteúdo do portfólio (fonte única). O build.py gera HTML, Markdown, llms.txt etc.
# Tudo marcado com [CONFIRMAR] precisa da validação do Leandro antes de publicar.

SITE = "https://leandro-monteiro.com"

PERSON = {
    "name": "Leandro Monteiro",
    "title": "Product Designer Specialist | UX Designer",
    "location": "São Paulo, Brasil",
    "work_mode": "100% remoto (Brasil e exterior)",
    "languages": "Português (nativo), Inglês avançado (fluente em leitura e compreensão; fala e escrita em nível avançado)",
    "email": "contato@leandro-monteiro.com",
    "linkedin": "https://www.linkedin.com/in/leandro-monteiro/",
    "summary": (
        "Product Designer Specialist e UX Designer com 12 anos de experiência em design, com foco em produtos digitais, "
        "design systems e pesquisa com usuários. Trabalhou com web, mobile, SaaS e e-commerce, em produtos "
        "de saúde, benefícios, varejo e games. Desde 2025 aplica IA no processo de design: skills de IA "
        "para automatizar tarefas, análise de usabilidade com IA, design system AI first e design to code."
    ),
    "skills": [
        "UX Research (entrevistas, testes de usabilidade, shadowing, card sorting)",
        "Product Design e UI Design",
        "Design Systems (criação e manutenção)",
        "Arquitetura de informação",
        "Prototipação navegável",
        "Análise de dados de produto (Hotjar, Google Analytics)",
        "IA aplicada a design (skills, agentes, design to code)",
        "Facilitação de workshops e alinhamento com stakeholders",
        "Liderança de time de produto (UX Lead)",
    ],
    "tech_intro": "Não me vendo como dev, mas falo a língua da engenharia. Isso facilita o handoff, deixa os protótipos mais realistas e é a base do meu trabalho com design to code e IA.",
    "tech": [
        "HTML, CSS e JavaScript",
        "Tailwind CSS",
        "React e React Native (apps)",
        "Next.js",
        "WordPress e PHP (sites, e-commerces e blogs)",
        "Arduino (protótipos físicos)",
    ],
    "tools": ["Figma", "Miro", "Maze", "Hotjar", "Google Analytics", "Notion", "Loom", "Claude e outras ferramentas de IA"],
    "domains": ["Produtos digitais", "Web", "Mobile", "SaaS", "E-commerce", "Design systems"],
    "education": [
        "Design Digital, Universidade Anhembi Morumbi (2013–2016)",
        "Formação em UX Design, Mergo (2017)",
        "Técnico em Design e Comunicação Visual, ETEC (2011–2012)",
    ],
    "open_to": "Vagas de Product Designer Specialist, Senior Product Designer ou UX Lead, remotas, CLT ou PJ, Brasil ou exterior.",
}

CASES = [
 {
  "slug": "vissimo",
  "img": "vissimo.png",
  "company": "Víssimo",
  "year": "2026",
  "period": "mai/2026 a nov/2026",
  "role": "UX Designer Specialist (consultor)",
  "team": "[CONFIRMAR tamanho e composição do time]",
  "platform": "E-commerces e apps de vinho (web, iOS e Android) e sistemas internos",
  "tags": ["IA aplicada a design", "Design System AI first", "Design to code", "Automação"],
  "title": "IA no fluxo de design, da análise de usabilidade ao código",
  "one_liner": "Criei skills de IA que automatizam etapas do design, um design system AI first e um fluxo design to code.",
  "proto": None,
  "results": [
    ("1 design system", "para 3 marcas (Víssimo, Grand Cru e Evino) com temas claro e escuro e acessibilidade (WCAG AA) desde a base"),
    ("9 plugins", "de IA que criei para o marketplace interno de skills: design system, análise de produto, benchmark e base de produto"),
    ("10 análises", "de uso e heurísticas feitas com IA em um mês, cada uma de ~2 dias para ~3 horas (~60 horas economizadas)"),
    ("46 componentes", "React prontos para produção, gerados direto do Figma, cobrindo 3 marcas"),
  ],
  "sections": [
    ("Contexto", [
      "Na Víssimo atuei como consultor de UX com um objetivo claro: usar IA para que o time de design entregasse mais rápido, sem perder qualidade nem a base em pesquisa.",
      "A Víssimo é o grupo dono da Grand Cru e da Evino, com e-commerces, apps e sistemas internos. Cada marca tinha sua própria biblioteca de componentes e o time de design produzia análises e especificações à mão.",
    ]),
    ("O problema", [
      "Boa parte do tempo do time ia para tarefas repetitivas: consolidar achados de testes, documentar componentes e traduzir telas para especificações de desenvolvimento.",
    ]),
    ("O que eu fiz", [
      "Design system único e AI first: um só sistema para as três marcas, nos temas claro e escuro. Tokens em quatro camadas (primitivos, marca, tema e dimensão), base de componentes shadcn/ui e contraste WCAG AA em todas as combinações. Trocar a marca e o tema no frame raiz basta para a tela inteira se adaptar, sem mexer nos componentes.",
      "Documentação para pessoas e para agentes: um guia de uso para designers e devs e regras escritas para que a IA gere telas e código usando só tokens, nunca cor ou espaçamento solto.",
      "Design to code: da biblioteca no Figma sai um pacote que um script converte em variáveis CSS, tema do Tailwind e componentes React. Do mesmo código saem três projetos no Lovable, um por marca, que se atualizam sozinhos a cada mudança.",
      "Skills de IA no marketplace interno (plugins do Claude Code que qualquer pessoa do time instala com um comando): criei 9 plugins, entre eles a skill do design system multimarca, o bench-maker (benchmark de UX no FigJam), o guru de produto (responde dúvidas só com a base de produto, com fonte) e uma cadeia de skills de análise de produto (análise de uso, padrões de uso, heurística, voz do cliente, testes A/B e insights de melhorias) que trocam achados num formato comum e têm testes automáticos.",
      "Análises de usabilidade com IA: as skills cruzam dados do Microsoft Clarity e do Google Analytics com o que os clientes dizem, e entregam relatórios com cada número ligado a período, amostra e fonte. Rotinas automáticas coletam os dados todo dia e geram a análise a cada quinze dias.",
    ]),
    ("Decisões e trade-offs", [
      "A IA acelera a síntese, mas a decisão continua humana. Mantive a validação dos achados comigo para evitar conclusões erradas.",
      "Documentar o design system para agentes exigiu mais rigor de nomenclatura do que um design system tradicional, e esse rigor também ajudou as pessoas do time.",
    ]),
    ("Resultados", [
      "Um design system para 3 marcas e 2 temas, com 46 componentes React prontos para produção, gerados direto do Figma.",
      "9 plugins de IA criados para o marketplace interno de skills.",
      "10 análises de uso e heurísticas em novembro de 2026, cobrindo os sites, os apps e os clubes da Evino e da Grand Cru. Com IA, cada análise caiu de ~2 dias para ~3 horas, cerca de 60 horas economizadas no mês.",
    ]),
    ("O que levo para o próximo time", [
      "Um processo de design que combina pesquisa com usuários e automação com IA, pronto para ser adaptado a outro produto.",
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
  "team": "Produto, vendas, atendimento e desenvolvimento [CONFIRMAR]",
  "platform": "Marketplace web (mobile e desktop) e atendimento",
  "tags": ["Marketplace", "UX Research", "Conversão", "Chatbot"],
  "title": "Aumentando as vendas de cirurgias em um marketplace de saúde",
  "one_liner": "Pesquisa, nova página de produto, chatbot e novos meios de pagamento: +32% em vendas e resposta de 2 dias úteis para 3 horas.",
  "proto": "https://www.figma.com/design/SpAaoEYLvPVuB4k8oqfmCq/",
  "results": [
    ("+32%", "aumento de vendas com a nova página de produto"),
    ("2 dias → 3 h", "tempo de resposta ao paciente com chatbot e padronização"),
    ("53%", "redução na desistência da compra"),
    ("+37%", "velocidade de entrega com os novos meios de pagamento"),
  ],
  "sections": [
    ("Contexto", [
      "A Saúde iD é um marketplace de saúde que vende consultas, exames, tratamentos e cirurgias. O foco do projeto foi cirurgias: um produto de alto custo, com muita informação técnica e um modelo de negócio pouco conhecido do público.",
      "Meu papel: coleta e análise de dados (Hotjar, Google Analytics, Notion), testes e pesquisas com usuários (Maze, Loom), design de interfaces e protótipos (Figma) e workshops com o time (Miro).",
    ]),
    ("O desafio", [
      "Dois objetivos de negócio: aumentar as vendas de cirurgias e melhorar a satisfação do usuário com o produto.",
      "Os obstáculos que encontramos: informação cirúrgica complexa, burocracia e excesso de informação, um produto caro para o público-alvo e um modelo de negócio que as pessoas não conheciam.",
    ]),
    ("Aprendendo com quem já entende", [
      "Comecei com um workshop com time, stakeholders e análise de mercado para entender o produto, alinhar o conhecimento do time e achar os pontos cegos. Saímos com hipóteses novas e com as dúvidas do time mapeadas.",
      "Mapeamos as etapas da jornada: usar o site, buscar opções, conversar com vendas, análise de saúde, consulta pré-cirúrgica e cirurgia, e recuperação.",
    ]),
    ("Pesquisa", [
      "Cruzei três fontes: análise de dados (funil de vendas, dados dos usuários, dados da central de suporte e Hotjar), entrevistas com usuários reais que desistiram da compra e testes de usabilidade com navegação assistida.",
      "Nas entrevistas perguntamos o que fez a pessoa desistir, qual a nota de satisfação em cada etapa e qual solução ela usou no lugar. Também fiz shadowing na central de atendimento.",
    ]),
    ("As hipóteses validadas", [
      "O custo de aquisição (CAC) era alto por causa do grande número de leads não qualificados.",
      "O tempo de resposta do atendimento, de dois dias úteis, era lento demais e causava muitas desistências.",
      "Os meios de pagamento não eram adequados para um serviço caro.",
      "Os usuários não tinham a informação de que precisavam para decidir a compra.",
    ]),
    ("O que construímos", [
      "Página de produto: reorganizei as informações para responder as dúvidas do paciente e reduzir a insegurança (quem pode fazer, contraindicações, como funciona a compra do pacote, formas de pagamento). A página foi validada com usuários antes de ir para o ar.",
      "Chatbot e padronização do atendimento: padronizamos respostas, medimos cada etapa, encontramos gargalos no fluxo e automatizamos o que era repetitivo.",
      "Novos meios de pagamento: Pix com desconto e pagamento com mais de um cartão, além de boleto e financiamento.",
    ]),
    ("Resultados", [
      "+32% em vendas com a nova página de produto.",
      "Tempo de resposta caiu de 2 dias úteis para 3 horas, com 53% de redução na desistência.",
      "+37% em velocidade de entrega com os novos meios de pagamento. [CONFIRMAR o que essa métrica mede]",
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
  "img": "sp4ce.png",
  "company": "Sp4ce Games (Boom Boogers)",
  "year": "2022",
  "period": "out/2021 a set/2022",
  "role": "UX Lead",
  "team": "Time de produto e desenvolvimento do jogo",
  "platform": "Jogo blockchain play-to-earn (web)",
  "tags": ["Liderança", "Roadmap", "Priorização", "Games"],
  "title": "Estruturando e liderando o time que criou um jogo blockchain",
  "one_liner": "Estruturei e gerenciei o time do Boom Boogers: roadmap, priorização por impacto e velocidade, e apoio à captação de investimento.",
  "proto": None,
  "results": [
    ("+74%", "de throughput do time"),
    ("MVP", "entregue no prazo"),
    ("Meta", "de captação de investimento alcançada"),
  ],
  "sections": [
    ("Contexto", [
      "A Sp4ce estava criando o Boom Boogers, um jogo blockchain no modelo play-to-earn, em que o jogador ganha recompensas enquanto joga. Entrei como UX Lead com três frentes: estruturar e gerenciar o time, definir funcionalidades e roadmap, e ajudar a empresa a captar investimento.",
    ]),
    ("O desafio", [
      "Prioridades indefinidas: tudo parecia urgente e o time não sabia o que entregar primeiro.",
      "Comunicação interna difícil entre pessoas com perfis e formas de trabalhar bem diferentes.",
      "Necessidade de investimento: o produto precisava mostrar valor rápido para convencer investidores.",
    ]),
    ("O que eu fiz", [
      "Mapeei os perfis do time (mais racionais ou emocionais, mais focados em processo ou mais criativos, mais otimistas ou mais críticos) e usei esse mapa para distribuir papéis e conduzir as discussões, pedindo que cada pessoa vestisse um chapéu diferente em cada momento.",
      "Criei uma matriz de priorização por impacto no negócio e velocidade de entrega, que separou o backlog em prioridade, a seguir e pode esperar, e virou a base do roadmap.",
      "Defini os públicos do jogo (especuladores, pró-players e fãs) para orientar funcionalidades e a narrativa para investidores.",
      "Apoiei a captação com o roadmap e o material de produto usado nas conversas com investidores.",
    ]),
    ("Resultados", [
      "MVP entregue no prazo.",
      "Meta de captação de investimento alcançada.",
      "Throughput do time 74% maior depois da nova priorização e da organização do time.",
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
  "team": "[CONFIRMAR]",
  "platform": "Site institucional e de vendas (mobile first)",
  "tags": ["Benefícios", "Arquitetura de informação", "Conversão orgânica", "Stakeholders"],
  "title": "Aumentando a venda de cartões de benefício com uma navegação por perfil",
  "one_liner": "Nova arquitetura baseada no perfil do visitante: acessos orgânicos e aquisição de clientes em alta, e nota do produto de 3,1 para 4,4.",
  "proto": "https://www.figma.com/design/NQ5R116g1B1UaXXjT0fnhv/",
  "results": [
    ("+27%", "aquisição de clientes, 22% vinda de acesso orgânico [CONFIRMAR]"),
    ("+20%", "acessos orgânicos [CONFIRMAR]"),
    ("+32%", "economia com CAC [CONFIRMAR]"),
    ("3,1 → 4,4", "avaliação média do produto"),
  ],
  "sections": [
    ("Contexto", [
      "A Ticket vende cartões de benefício (alimentação, refeição, saúde e outros) para três públicos muito diferentes: empresas que contratam, estabelecimentos que aceitam e usuários que recebem o benefício. Mais de 7 milhões de usuários.",
    ]),
    ("O desafio", [
      "Diminuir o custo de aquisição de clientes (CAC) e aumentar a venda dos produtos.",
    ]),
    ("O que descobrimos com os stakeholders", [
      "Variedade de produtos grande e difícil de entender.",
      "O mesmo produto falava com vários perfis de cliente ao mesmo tempo, então ninguém se sentia atendido.",
      "Alta taxa de abandono no site.",
    ]),
    ("Decisões", [
      "Investir em conversão orgânica em vez de depender de mídia paga.",
      "Categorizar e agrupar produtos para reduzir a carga de escolha.",
      "Criar uma arquitetura de navegação baseada em perfil: logo na entrada a pessoa escolhe se é empresa, estabelecimento ou usuário, e a partir daí vê menus, conteúdos e chamadas próprios.",
    ]),
    ("Do wireframe ao protótipo", [
      "Desenhei os wireframes e um protótipo navegável mobile com os fluxos de seleção de perfil, menus secundários e páginas de produto para cada público.",
    ]),
    ("Resultados", [
      "Aquisição de clientes subiu 27%, e 22% veio de acessos orgânicos. [CONFIRMAR]",
      "Acessos orgânicos +20% e economia de 32% com CAC. [CONFIRMAR]",
      "Avaliação média do produto subiu de 3,1 para 4,4.",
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
  "team": "[CONFIRMAR]",
  "platform": "Plataformas web de telemedicina (TeleMed24h, TO Saúde, Alô Médico)",
  "tags": ["Telemedicina", "Design System", "Saúde pública"],
  "title": "Tornando a telemedicina acessível e fácil durante a pandemia",
  "one_liner": "Fluxos de atendimento para médicos, enfermeiros e gestores, e o design system Quíron: consultas por médico de 23 para 32 por dia.",
  "proto": None,
  "results": [
    ("23 → 32", "consultas diárias por médico (+39%)"),
    ("+48%", "throughput do time"),
    ("+37%", "melhora no lead time [CONFIRMAR]"),
    ("7 → 9", "avaliação média do produto"),
  ],
  "sections": [
    ("Contexto", [
      "Na pandemia de covid, a Duosystem precisou levar telemedicina para redes públicas e privadas, com produtos como TeleMed24h, TO Saúde e Alô Médico.",
    ]),
    ("O desafio", [
      "Produto complexo, regras diferentes entre rede pública e privada, sobrecarga de atendimento e dados sensíveis de pacientes.",
      "Quatro perfis com necessidades distintas: médico, enfermeiro, gestor e paciente.",
    ]),
    ("O que desenhei", [
      "Fila de atendimentos com status (aberto, assumido, finalizado), classificação por gravidade e linhas de cuidado como TEA, hipertensão, HIV e AVC.",
      "Prontuário de teleconsulta: anamnese, hipótese diagnóstica, conduta clínica, prescrições, exames e anexos, com os dados clínicos do paciente sempre visíveis.",
      "Agenda médica com bloqueio de períodos e chat entre profissionais e pacientes.",
      "O Quíron, design system que unificou os componentes das várias plataformas.",
    ]),
    ("Decisões e trade-offs", [
      "Priorizei a velocidade do médico: as informações clínicas ficam em painéis laterais para que ele não perca o contexto durante a consulta.",
      "Um design system único para vários produtos exigiu componentes flexíveis, mas acelerou muito as entregas seguintes.",
    ]),
    ("Resultados", [
      "Consultas diárias por médico subiram de 23 para 32 (+39%), e o throughput do time cresceu 48%.",
      "Lead time do time melhorou 37%. [CONFIRMAR]",
      "Avaliação média do produto subiu de 7 para 9.",
    ]),
  ],
 },
 {
  "slug": "compra-certa",
  "img": "compra.png",
  "company": "Compra Certa (Whirlpool), via Jussi",
  "year": "2019",
  "period": "nov/2018 a 2019 [CONFIRMAR]",
  "role": "Product Designer Sênior (UX/UI)",
  "team": "UX e desenvolvimento",
  "platform": "Central de ajuda do e-commerce (mobile e desktop)",
  "tags": ["E-commerce", "Self-service", "Arquitetura de informação", "Card sorting"],
  "title": "Redesenhando a central de ajuda para reduzir chamados",
  "one_liner": "Nova central de ajuda integrada ao e-commerce, contextual ao momento do cliente e com respostas a até 3 cliques.",
  "proto": None,
  "results": [
    ("3 cliques", "distância máxima até qualquer resposta"),
    ("Top 10", "motivos de chamado mapeados em 30 mil contatos de chat e e-mail"),
  ],
  "sections": [
    ("Contexto", [
      "A central de ajuda do Compra Certa ficava em outra plataforma: o cliente precisava fazer login duas vezes para tirar uma dúvida, e o custo da ferramenta era alto. A mudança de plataforma abriu espaço para redesenhar a central e reduzir chamados por telefone, chat e e-mail.",
    ]),
    ("Restrições", [
      "Prazo curto e sem negociação, porque o contrato da plataforma antiga ia vencer.",
      "Nenhum dado da central antiga (sem Analytics ou Hotjar).",
      "Sem personas definidas e sem verba para testes com usuários reais.",
    ]),
    ("Discovery", [
      "Sem métricas da central, fui atrás das do atendimento: chamados de chat e e-mail entre novembro de 2018 e janeiro de 2019, período de Black Friday, e os 10 principais motivos de contato (prazo de entrega, cancelamento, problemas com entrega, troca, status do pedido e outros).",
      "Fizemos shadowing na central de atendimento, ouvindo dúvidas e reclamações ao lado dos atendentes.",
      "Benchmark com Saraiva e eBay (arquitetura clara, resposta a 3 cliques) e Google Play e Rede (busca inteligente com resposta no autocomplete).",
    ]),
    ("Arquitetura de informação", [
      "Recategorizei todas as perguntas existentes e testei a taxonomia com card sorting. Sem acesso a usuários reais, usei pessoas próximas: não é o ideal, mas é melhor do que decidir no achismo.",
      "Como a central passou a viver dentro do e-commerce, ela pode saber em que momento o cliente está: não logado, pesquisando ou comprando, ou aguardando o pedido. A ajuda rápida mostra as respostas certas para cada momento.",
    ]),
    ("Decisões", [
      "Wireframes de média fidelidade para o desenvolvimento adiantar o front, já que o prazo era curto.",
      "Validação com o time de desenvolvimento como marco do processo, para evitar retrabalho.",
      "Busca à prova de falha: se não encontra nada, mostra as dúvidas mais frequentes do momento do cliente e os canais de contato.",
      "Avaliação de cada resposta de 1 a 5, traduzida em sentimentos de odiei a adorei, para medir a qualidade do conteúdo, que estava fora do escopo.",
    ]),
    ("Resultados e aprendizados", [
      "Central entregue no prazo, com o design system do e-commerce e protótipo navegável testado com usuários.",
      "A pesquisa mostrou problemas maiores de logística e de informação técnica dos produtos, que viraram recomendações para o negócio. [CONFIRMAR resultados numéricos, se houver]",
    ]),
  ],
 },
]

OTHER = []
