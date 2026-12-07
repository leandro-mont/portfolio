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
        "Há 12 anos eu transformo problemas complicados em produtos simples, e meço se deu certo. "
        "Já fiz uma página de produto vender 32% mais, um atendimento responder em 3 horas em vez de 2 dias "
        "e um único design system atender 3 marcas. Hoje uso IA para o time de design entregar mais rápido, sem largar a pesquisa."
    ),
    "summary": (
        "Sou Product Designer Specialist e UX Designer sênior, com 12 anos de experiência em produtos digitais. "
        "Trabalho com UX research, UI design, design systems e IA aplicada a design, com experiência forte em saúde, "
        "benefícios, e-commerce e games. Resultados que entreguei: +32% em vendas num marketplace de saúde, atendimento "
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
    "tech_intro": "Não sou dev, mas falo a língua da engenharia. Isso deixa o handoff mais tranquilo, os protótipos mais realistas e é o que me permite levar o design direto para o código com IA.",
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
  "team": "[CONFIRMAR tamanho e composição do time]",
  "platform": "E-commerces e apps de vinho (web, iOS e Android) e sistemas internos",
  "tags": ["IA aplicada a design", "Design System AI first", "Design to code", "Automação"],
  "title": "Ensinei a IA a fazer o trabalho chato do time de design",
  "seo_title": "Case Víssimo: IA aplicada a design, design system multimarca e design to code",
  "one_liner": "Criei 9 plugins de IA, um design system AI first para Víssimo, Grand Cru e Evino e um fluxo que leva o Figma direto para React. Só nas análises de uso, foram cerca de 60 horas economizadas em um mês.",
  "proto": None,
  "results": [
    ("1 design system", "para 3 marcas (Víssimo, Grand Cru e Evino), com temas claro e escuro e acessibilidade WCAG AA desde a base"),
    ("9 plugins", "de IA que criei para o marketplace interno de skills: design system, análise de produto, benchmark e base de produto"),
    ("2 dias → 3 h", "por análise de uso e heurística feita com IA. Foram 10 análises em um mês, cerca de 60 horas economizadas"),
    ("46 componentes", "React prontos para produção, gerados direto do Figma, cobrindo as 3 marcas"),
  ],
  "sections": [
    ("Contexto", [
      "Entrei na Víssimo como consultor de UX com uma missão clara: usar IA para o time de design entregar mais rápido, sem perder qualidade e sem largar a pesquisa.",
      "A Víssimo é o grupo da Grand Cru e da Evino. São e-commerces, apps e sistemas internos, e cada marca tinha a própria biblioteca de componentes. Análises e especificações eram feitas à mão.",
    ]),
    ("O problema", [
      "Boa parte do tempo do time ia para tarefa repetitiva: juntar achados de testes, documentar componentes e transformar tela em especificação para o desenvolvimento.",
    ]),
    ("O que eu fiz", [
      "Um design system para as três marcas, pensado para IA desde o início. Tokens em quatro camadas, primitivos, marca, tema e dimensão, base de componentes shadcn/ui e contraste WCAG AA em todas as combinações. Troco a marca e o tema no frame raiz e a tela inteira se adapta, sem mexer em nenhum componente.",
      "Documentação para pessoas e para agentes. Escrevi um guia de uso para designers e devs e regras para que a IA gere telas e código só com tokens, nunca com cor ou espaçamento solto.",
      "Do Figma para o código. A biblioteca exporta um pacote que um script converte em variáveis CSS, tema do Tailwind e componentes React. O mesmo código alimenta três projetos no Lovable, um por marca, que se atualizam sozinhos a cada mudança.",
      "9 plugins de IA no marketplace interno de skills, que qualquer pessoa do time instala com um comando no Claude Code. Entre eles estão a skill do design system multimarca, o bench-maker, que monta benchmarks de UX no FigJam, o guru de produto, que responde dúvidas só com a base de produto e mostra a fonte, e uma cadeia de seis skills de análise: uso, padrões de uso, heurística, voz do cliente, testes A/B e insights de melhoria. Elas trocam achados num formato comum e têm testes automáticos.",
      "Análise de usabilidade com IA. As skills cruzam dados do Microsoft Clarity e do Google Analytics com o que os clientes dizem, e cada número do relatório vem com período, amostra e fonte. Rotinas automáticas coletam os dados todo dia e geram uma análise nova a cada quinze dias.",
    ]),
    ("Decisões e trade-offs", [
      "A IA acelera a síntese, mas a decisão continua humana. Mantive comigo a validação dos achados antes de qualquer um virar recomendação.",
      "Escrever o design system para agentes exigiu nomes muito mais rigorosos do que num design system comum. Esse rigor acabou ajudando as pessoas do time também.",
    ]),
    ("Resultados", [
      "Um design system para 3 marcas e 2 temas, com 46 componentes React prontos para produção, gerados direto do Figma.",
      "9 plugins de IA criados para o marketplace interno de skills.",
      "10 análises de uso e heurísticas em novembro de 2026, cobrindo os sites, os apps e os clubes da Evino e da Grand Cru. Com IA, cada análise caiu de cerca de 2 dias para 3 horas, umas 60 horas economizadas no mês.",
    ]),
    ("O que levo para o próximo time", [
      "Um jeito de trabalhar que junta pesquisa com usuários e automação com IA, e que dá para adaptar a qualquer produto. Se o seu time perde horas com tarefa repetitiva, é exatamente isso que eu gosto de resolver.",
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
  "title": "Ninguém compra uma cirurgia por impulso",
  "seo_title": "Case Saúde iD: UX research e +32% em vendas num marketplace de saúde",
  "one_liner": "Ouvi quem desistiu da compra, redesenhei a página de produto e ajudei a criar o chatbot e os novos pagamentos. As vendas subiram 32% e o atendimento passou a responder em 3 horas, não em 2 dias úteis.",
  "proto": "https://www.figma.com/design/SpAaoEYLvPVuB4k8oqfmCq/",
  "results": [
    ("+32%", "em vendas com a nova página de produto"),
    ("2 dias → 3 h", "no tempo de resposta ao paciente, com chatbot e atendimento padronizado"),
    ("-53%", "na desistência da compra"),
    ("+37%", "na velocidade de entrega de novos layouts com o novo design system, medida pelo throughput das sprints"),
  ],
  "sections": [
    ("Contexto", [
      "A Saúde iD é um marketplace que vende consultas, exames, tratamentos e cirurgias. Meu foco foi cirurgia, o produto mais difícil de vender: caro, cheio de informação técnica e com um modelo de negócio que pouca gente conhecia.",
      "Meu papel foi de ponta a ponta: análise de dados com Hotjar, Google Analytics e Notion, pesquisas e testes com usuários no Maze e no Loom, interfaces e protótipos no Figma e workshops com o time no Miro.",
    ]),
    ("O desafio", [
      "O negócio queria duas coisas: vender mais cirurgias e deixar o usuário mais satisfeito com o produto.",
      "No caminho havia quatro obstáculos: informação cirúrgica complexa, burocracia e excesso de informação, um preço alto para o público e um modelo de negócio desconhecido.",
    ]),
    ("Aprendendo com quem já entende", [
      "Comecei com um workshop com o time e os stakeholders, junto com uma análise de mercado. O objetivo era alinhar o que cada um sabia e achar os pontos cegos. Saímos com hipóteses novas e com as dúvidas do time mapeadas.",
      "Depois desenhamos a jornada inteira: usar o site, buscar opções, conversar com vendas, análise de saúde, consulta pré-cirúrgica e cirurgia, e recuperação.",
    ]),
    ("Pesquisa", [
      "Cruzei três fontes: os dados, como funil de vendas, perfil dos usuários, central de suporte e Hotjar, entrevistas com pessoas reais que desistiram da compra e testes de usabilidade com navegação assistida.",
      "Nas entrevistas eu queria entender o que fez cada pessoa desistir, quanto ela estava satisfeita em cada etapa e o que ela usou no lugar. Também fiz shadowing na central de atendimento.",
    ]),
    ("As hipóteses validadas", [
      "O custo de aquisição (CAC) era alto porque chegavam muitos leads não qualificados.",
      "Responder em dois dias úteis era lento demais e fazia muita gente desistir.",
      "Os meios de pagamento não combinavam com um serviço caro.",
      "O paciente não tinha a informação de que precisava para decidir a compra.",
    ]),
    ("O que construímos", [
      "Página de produto. Reorganizei tudo em torno das dúvidas do paciente: quem pode fazer, contraindicações, como funciona o pacote e como pagar. Validei a página com usuários antes de ela ir para o ar.",
      "Chatbot e atendimento padronizado. Padronizamos as respostas, medimos cada etapa, achamos os gargalos e automatizamos o que era repetitivo.",
      "Novos meios de pagamento: Pix com desconto e pagamento com mais de um cartão, além de boleto e financiamento.",
      "Design system novo, o Neuron, com tipografia, cores e componentes prontos para o time montar layouts novos bem mais rápido.",
    ]),
    ("Resultados", [
      "+32% em vendas com a nova página de produto.",
      "O tempo de resposta caiu de 2 dias úteis para 3 horas, e a desistência caiu 53%.",
      "Novos layouts saindo 37% mais rápido com o design system Neuron, medido pelo throughput das sprints.",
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
  "title": "Quando tudo é urgente, nada é",
  "seo_title": "Case Sp4ce Games: UX Lead, roadmap e priorização num jogo blockchain",
  "one_liner": "Entrei como UX Lead num time em que tudo era urgente. Organizei as pessoas, criei a matriz de priorização que virou o roadmap e ajudei a empresa a bater a meta de captação.",
  "proto": None,
  "results": [
    ("+74%", "de throughput do time"),
    ("MVP", "entregue no prazo"),
    ("Meta", "de captação de investimento alcançada"),
  ],
  "sections": [
    ("Contexto", [
      "A Sp4ce estava criando o Boom Boogers, um jogo blockchain play-to-earn, em que o jogador ganha recompensas enquanto joga. Entrei como UX Lead com três missões: estruturar e liderar o time, definir funcionalidades e roadmap, e ajudar a empresa a captar investimento.",
    ]),
    ("O desafio", [
      "Tudo parecia urgente e o time não sabia o que entregar primeiro.",
      "Pessoas com perfis e jeitos de trabalhar muito diferentes, e uma comunicação que travava.",
      "O produto precisava mostrar valor rápido para convencer investidores.",
    ]),
    ("O que eu fiz", [
      "Mapeei o perfil de cada pessoa do time: mais racional ou emocional, mais de processo ou mais criativa, mais otimista ou mais crítica. Usei esse mapa para distribuir papéis e conduzir as discussões, pedindo que cada um vestisse um chapéu diferente em cada momento.",
      "Criei uma matriz de priorização por impacto no negócio e velocidade de entrega. Ela separou o backlog em prioridade, a seguir e pode esperar, e virou a base do roadmap.",
      "Defini os públicos do jogo, especuladores, pró-players e fãs, para guiar as funcionalidades e a história contada aos investidores.",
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
  "team": "[CONFIRMAR]",
  "platform": "Site institucional e de vendas (mobile first)",
  "tags": ["Benefícios", "Arquitetura de informação", "Conversão orgânica", "Stakeholders"],
  "title": "Um site para três públicos, e nenhum se sentia em casa",
  "seo_title": "Case Ticket: arquitetura de informação por perfil num site de benefícios",
  "one_liner": "Três públicos disputavam o mesmo site. Separei a navegação por perfil logo na entrada, os acessos orgânicos e a aquisição de clientes subiram e a avaliação do produto foi de 3,1 para 4,4.",
  "proto": "https://www.figma.com/design/NQ5R116g1B1UaXXjT0fnhv/",
  "results": [
    ("+27%", "na aquisição de clientes, 22% vinda de acesso orgânico [CONFIRMAR]"),
    ("+20%", "em acessos orgânicos [CONFIRMAR]"),
    ("+32%", "de economia com CAC [CONFIRMAR]"),
    ("3,1 → 4,4", "na avaliação média do produto"),
  ],
  "sections": [
    ("Contexto", [
      "A Ticket vende cartões de benefício, como alimentação, refeição e saúde, para três públicos bem diferentes: empresas que contratam, estabelecimentos que aceitam e pessoas que recebem o benefício. São mais de 7 milhões de usuários.",
    ]),
    ("O desafio", [
      "Reduzir o custo de aquisição de clientes (CAC) e vender mais.",
    ]),
    ("O que descobrimos com os stakeholders", [
      "Muitos produtos, e difíceis de entender.",
      "O mesmo produto falava com vários perfis ao mesmo tempo, então ninguém se sentia atendido.",
      "Muita gente abandonava o site.",
    ]),
    ("Decisões", [
      "Apostar em conversão orgânica em vez de depender de mídia paga.",
      "Agrupar os produtos em categorias para facilitar a escolha.",
      "Criar uma navegação baseada em perfil. Logo na entrada a pessoa diz se é empresa, estabelecimento ou usuário, e a partir daí vê menus, conteúdos e chamadas feitos para ela.",
    ]),
    ("Do wireframe ao protótipo", [
      "Desenhei os wireframes e um protótipo navegável mobile com a escolha de perfil, os menus secundários e as páginas de produto de cada público.",
    ]),
    ("Resultados", [
      "A aquisição de clientes subiu 27%, e 22% veio de acessos orgânicos. [CONFIRMAR]",
      "Acessos orgânicos +20% e economia de 32% com CAC. [CONFIRMAR]",
      "A avaliação média do produto subiu de 3,1 para 4,4.",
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
  "title": "O médico tem que olhar para o paciente, não para o sistema",
  "seo_title": "Case Duosystem: telemedicina e design system, +39% de consultas por médico",
  "one_liner": "Desenhei os fluxos de atendimento de médicos, enfermeiros e gestores e criei o Quíron, design system que unificou as plataformas. Cada médico passou a fazer 39% mais consultas por dia.",
  "proto": None,
  "results": [
    ("23 → 32", "consultas diárias por médico (+39%)"),
    ("+48%", "de throughput do time"),
    ("+37%", "de melhora no lead time [CONFIRMAR]"),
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
      "O Quíron, design system que unificou os componentes de todas as plataformas.",
    ]),
    ("Decisões e trade-offs", [
      "A velocidade do médico veio primeiro. As informações clínicas ficam em painéis laterais para ele não perder o contexto no meio da consulta.",
      "Um design system para vários produtos pediu componentes mais flexíveis, mas deixou todas as entregas seguintes muito mais rápidas.",
    ]),
    ("Resultados", [
      "As consultas diárias por médico subiram de 23 para 32 (+39%), e o throughput do time cresceu 48%.",
      "O lead time do time melhorou 37%. [CONFIRMAR]",
      "A avaliação média do produto subiu de 7 para 9.",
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
  "title": "Redesenhar uma central de ajuda sem nenhum dado e com prazo para ontem",
  "seo_title": "Case Compra Certa: central de ajuda self-service e arquitetura de informação",
  "one_liner": "Sem dados da central antiga e com prazo apertado, fui atrás de mais de 30 mil chamados de chat e e-mail para descobrir o que o cliente perguntava. Daí saiu uma central que entende o momento da compra e responde em até 3 cliques.",
  "proto": None,
  "results": [
    ("3 cliques", "de distância máxima até qualquer resposta"),
    ("30 mil+", "chamados de chat e e-mail analisados para achar os 10 principais motivos de contato"),
  ],
  "sections": [
    ("Contexto", [
      "A central de ajuda do Compra Certa morava em outra plataforma. O cliente fazia login duas vezes só para tirar uma dúvida, e a ferramenta ainda era cara. A troca de plataforma virou a chance de redesenhar a central e reduzir chamados por telefone, chat e e-mail.",
    ]),
    ("Restrições", [
      "Prazo curto e sem negociação, porque o contrato da plataforma antiga ia vencer.",
      "Nenhum dado da central antiga, nem Analytics, nem Hotjar.",
      "Sem personas e sem verba para testar com usuários reais.",
    ]),
    ("Discovery", [
      "Sem métricas da central, fui atrás das do atendimento: mais de 30 mil chamados de chat e e-mail entre novembro de 2018 e janeiro de 2019, pico de Black Friday, e os 10 principais motivos de contato, como prazo de entrega, cancelamento, troca e status do pedido.",
      "Fizemos shadowing na central de atendimento, ouvindo dúvidas e reclamações ao lado dos atendentes.",
      "Fiz benchmark com Saraiva e eBay, que têm arquitetura clara e respostas a 3 cliques, e com Google Play e Rede, que respondem já no autocomplete da busca.",
    ]),
    ("Arquitetura de informação", [
      "Recategorizei todas as perguntas e testei a nova taxonomia com card sorting. Sem acesso a usuários reais, testei com pessoas próximas. Não é o ideal, mas é melhor do que decidir no achismo.",
      "Como a central passou a viver dentro do e-commerce, ela sabe em que momento o cliente está: não logado, pesquisando ou comprando, ou esperando o pedido. A ajuda rápida mostra as respostas certas para cada momento.",
    ]),
    ("Decisões", [
      "Wireframes de média fidelidade para o desenvolvimento adiantar o front, já que o prazo era curto.",
      "Validação com o time de desenvolvimento como marco do processo, para evitar retrabalho.",
      "Busca à prova de falha: quando não encontra nada, mostra as dúvidas mais frequentes do momento do cliente e os canais de contato.",
      "Cada resposta pode ser avaliada de 1 a 5, com sentimentos de odiei a adorei, para medir a qualidade do conteúdo, que estava fora do escopo.",
    ]),
    ("Resultados e aprendizados", [
      "Central entregue no prazo, usando o design system do e-commerce, com protótipo navegável testado com usuários.",
      "A pesquisa revelou problemas maiores de logística e de informação técnica dos produtos, que viraram recomendações para o negócio.",
      "Um desses achados virou ganho rápido: muita gente não sabia que dava para pagar com mais de um cartão. Colocamos a frase “pague com mais de um cartão” ao lado da opção do Mercado Pago e a conversão nessa modalidade subiu, sem tirar venda das outras formas de pagamento.",
    ]),
  ],
 },
]

OTHER = []
