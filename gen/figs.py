# Imagens dos cases exportadas do Figma ([Personal] Case, frames "Project image").
# Arquivos em ../img/cases/. Chave: slug do case -> título da seção (igual ao de content.py) -> lista de (arquivo, alt, largura, altura).
# Seção que não existir mais em content.py é ignorada sem erro.
FIGS = {
 "vissimo": {
  "Contexto": [
   ("vissimo-frentes.webp", "Víssimo: Grand Cru, Evino e apps e sistemas, com UX e IA para o time entregar mais rápido", 1360, 861),
  ],
  "O problema": [
   ("vissimo-problema.webp", "Tarefas repetitivas: consolidar achados de testes, documentar componentes e traduzir telas em specs", 1388, 520),
  ],
  "O que eu fiz": [
   ("vissimo-design-system.webp", "Um design system para 3 marcas e 2 temas, com tokens em 4 camadas: primitivos, marca, tema e dimensão", 1360, 840, 0),
   ("vissimo-design-to-code.webp", "Design to code: do Figma a um script, depois CSS, Tailwind e React, aplicados nos projetos do Lovable e no código do e-commerce", 1422, 560, 2),
   ("vissimo-relatorio.webp", "Relatório real gerado pela skill de análise de uso para o site da Grand Cru, com os números internos borrados: cada achado traz confiança, impacto e o que mudou desde a análise anterior", 1800, 1200, 4),
  ],
  "Resultados": [
   ("vissimo-ds-marcas.webp", "O mesmo card de produto do Mosto nas marcas Víssimo, Grand Cru e Evino, nos temas claro e escuro", 1800, 1300, 0),
   ("vissimo-ds-pdp.webp", "Preço, selos e perfil de sabor da página de produto do Mosto nas 3 marcas, claro e escuro", 1800, 1040, 0),
   ("vissimo-ds-cart.webp", "Item do carrinho e barra de frete grátis do Mosto nas 3 marcas, claro e escuro", 1800, 1040, 0),
   ("vissimo-ds-nav.webp", "Abas, etapas do checkout e barras do app do Mosto nas 3 marcas, claro e escuro", 1800, 960, 0),
   ("vissimo-ds-feedback.webp", "Alertas e aviso de produto adicionado do Mosto nas 3 marcas, claro e escuro", 1800, 880, 0),
   ("vissimo-ds-btnbadge.webp", "Botões e selos do Mosto nas 3 marcas, claro e escuro", 1800, 760, 0),
   ("vissimo-res-skills.webp", "9 skills: plugins de IA no marketplace interno", 1360, 648, 1),
   ("vissimo-res-analises.webp", "Cada análise caiu de 2 dias para 3 horas, cerca de 60 horas economizadas no mês", 1360, 648, 3),
  ],
 },
 "ticket": {
  "Contexto": [("ticket-publicos.webp", "Os três públicos da Ticket: empresas, estabelecimentos comerciais e usuários do benefício", 1249, 481)],
  "O desafio": [("ticket-objetivos.webp", "Home mobile com entrada por perfil e os dois objetivos: diminuir o CAC e aumentar a venda dos produtos", 1251, 981)],
  "O que descobrimos com os stakeholders": [("ticket-problemas.webp", "Problemas mapeados: variedade de produtos, mesmo produto para vários perfis e alta taxa de abandono", 680, 338)],
  "Decisões": [
   ("ticket-decisoes.webp", "As três decisões: investir em conversão orgânica, categorizar e agrupar produtos, e navegação baseada em perfil", 1360, 1130, 0),
   ("ticket-perfis.webp", "Botões de entrada por perfil: RH/empresa, restaurante e beneficiário", 680, 229, 2),
  ],
  "Resultados": [
   ("ticket-res-aquisicao.webp", "Aquisição de clientes subiu 27%, e 22% vieram de acessos orgânicos", 1360, 664, 0),
   ("ticket-res-organico.webp", "Acessos orgânicos +20% e economia de 32% com CAC", 1360, 580, 1),
   ("ticket-res-avaliacao.webp", "Avaliação média do produto subiu de 3,1 para 4,4", 1360, 648, 2),
  ],
  "Do wireframe ao protótipo": [("ticket-telas.webp", "Telas finais do site da Ticket no desktop e no celular", 1307, 1049)],
 },
 "saude-id": {
  "Contexto": [("saude-objetivos.webp", "Home da Saúde iD no desktop e no celular, com os objetivos: aumentar as vendas e melhorar a experiência do usuário", 1332, 1454)],
  "O desafio": [("saude-obstaculos.webp", "Obstáculos: informação cirúrgica complexa, custo, burocracia e modelo de negócio pouco conhecido", 1169, 898)],
  "Aprendendo com quem já entende": [
   ("saude-workshop.webp", "Workshop com o time separando certezas, dúvidas e suposições", 680, 348, 0),
   ("saude-jornada.webp", "Etapas da jornada do paciente, da busca por opções até a recuperação", 680, 498, 1),
  ],
  "O que construímos": [
   ("saude-design-system.webp", "Componentes do design system Neuron: tipografia, cores, botões e campos", 718, 468, 3),
   ("saude-pagamentos.webp", "Tela de formas de pagamento com Pix, mais de um cartão e boleto", 680, 481, 2),
  ],
 },
 "duosystem": {
  "Contexto": [("duo-teleconsulta.webp", "Tela de teleconsulta da plataforma TeleMed24h", 680, 525)],
  "O desafio": [
   ("duo-desafios.webp", "Desafios: produto complexo, rede pública e privada, dados sensíveis e sobrecarga de atendimento", 680, 491, 0),
   ("duo-perfis.webp", "Os quatro perfis atendidos: médico, enfermeiro, paciente e gestor", 680, 491, 1),
  ],
  "O que desenhei": [
   ("duo-fila.webp", "Fila de atendimento imediato com status, gravidade e linha de cuidado", 1200, 682, 2),
   ("duo-prontuario.webp", "Prontuário de teleconsulta com vídeo e anamnese lado a lado", 1200, 697, 2),
   ("duo-agenda.webp", "Agenda médica com visão por dia", 1200, 695, 2),
   ("duo-quiron.webp", "Quíron, o design system que unificou as plataformas", 680, 556, 3),
  ],
 },
 "sp4ce": {
  "Contexto": [("sp4ce-frentes.webp", "Leandro como UX Lead do Boom Boogers e as três frentes: estruturar e gerenciar o time, definir funcionalidades e roadmap, facilitar a captação de investimento", 1360, 1112)],
  "O desafio": [("sp4ce-desafios.webp", "Os três desafios: prioridades indefinidas, comunicação interna e necessidade de investimento", 1360, 504)],
  "O que eu fiz": [
   ("sp4ce-chapeus.webp", "Vestindo o chapéu: positivo, criativo, emocional, racional, negativo e orientado a processo", 1360, 1054, 0),
   ("sp4ce-matriz.webp", "Matriz de prioridade por velocidade e impacto no negócio: pode esperar, a seguir e prioridade", 1360, 1186, 1),
   ("sp4ce-publicos.webp", "Os públicos do jogo: especuladores, pró-players e fãs", 1360, 504, 2),
  ],
  "Resultados": [
   ("sp4ce-mvp.webp", "MVP entregue no prazo", 1360, 648, 0),
   ("sp4ce-captacao.webp", "Meta de captação de investimento alcançada", 1360, 648, 1),
   ("sp4ce-throughput.webp", "Throughput do time 74% maior", 1360, 648, 2),
  ],
 },
 "compra-certa": {
  "Contexto": [("compra-antiga.webp", "A central de ajuda antiga do Compra Certa, em plataforma separada do e-commerce", 1600, 1401)],
  "Discovery": [("compra-bench-saraiva.webp", "Benchmark: central de dúvidas da Saraiva, com arquitetura clara e resposta a poucos cliques", 1600, 874, 2)],
  "Arquitetura de informação": [
   ("compra-cardsorting.webp", "Card sorting com as categorias e perguntas da central", 1600, 1318, 0),
   ("compra-arquitetura.webp", "Nova arquitetura de informação da central de ajuda", 1600, 924),
  ],
  "Decisões": [
   ("compra-wf-logado.webp", "Wireframe da home da central para o cliente logado, com pedidos e tópicos", 1272, 1619, 0),
   ("compra-wf-subcategoria.webp", "Wireframe de subcategoria com as perguntas do tema", 1272, 749, 0),
   ("compra-wf-resposta.webp", "Wireframe de resposta com o conteúdo e a avaliação", 1266, 1341, 0),
   ("compra-wf-semresultado.webp", "Wireframe da busca sem resultado, com dúvidas frequentes e canais de contato", 1298, 986, 2),
   ("compra-wf-avaliacao.webp", "Wireframe da avaliação da resposta e dos canais de contato", 1286, 846, 3),
  ],
  "Resultados e aprendizados": [
   ("compra-final-logado.webp", "Layout final da central de ajuda para o cliente logado", 1296, 1106, 0),
   ("compra-final-busca.webp", "Layout final da busca sem resultado", 1289, 1116, 0),
   ("compra-final-chat.webp", "Layout final do chat: fila de atendimento, conversa e avaliação", 1524, 864, 0),
   ("compra-final-componentes.webp", "Componentes do design system usados na central: inputs, selects, controles e navegação", 1600, 1284, 0),
  ],
 },
}


# Textos alternativos em inglês (usados na versão /en/).
FIG_ALT_EN = {
 "vissimo-frentes.webp": "Víssimo: Grand Cru, Evino and apps and systems, with UX and AI so the team ships faster",
 "vissimo-problema.webp": "Repetitive work: consolidating test findings, documenting components and turning screens into specs",
 "vissimo-design-system.webp": "One design system for 3 brands and 2 themes, with tokens in 4 layers: primitives, brand, theme and dimension",
 "vissimo-design-to-code.webp": "Design to code: from Figma to a script, then CSS, Tailwind and React, applied in the Lovable projects and the e-commerce code",
 "vissimo-relatorio.webp": "Real report generated by the usage analysis skill for the Grand Cru website, with internal numbers blurred: every finding has confidence, impact and what changed since the previous analysis",
 "vissimo-ds-marcas.webp": "The same Mosto product card in the Víssimo, Grand Cru and Evino brands, in light and dark themes",
 "vissimo-ds-pdp.webp": "Mosto product page price, awards and taste profile in the 3 brands, light and dark",
 "vissimo-ds-cart.webp": "Mosto cart item and free shipping bar in the 3 brands, light and dark",
 "vissimo-ds-nav.webp": "Mosto tabs, checkout steps and app bars in the 3 brands, light and dark",
 "vissimo-ds-feedback.webp": "Mosto alerts and added-to-cart notice in the 3 brands, light and dark",
 "vissimo-ds-btnbadge.webp": "Mosto buttons and badges in the 3 brands, light and dark",
 "vissimo-res-skills.webp": "9 skills: AI plugins in the internal marketplace",
 "vissimo-res-analises.webp": "Each analysis went from 2 days to 3 hours, about 60 hours saved per month",
 "sp4ce-frentes.webp": "Leandro as Boom Boogers' UX Lead and his three fronts: structure and manage the team, define features and roadmap, facilitate investment acquisition",
 "sp4ce-desafios.webp": "The three challenges: undefined priorities, internal communication and the need for investment",
 "sp4ce-chapeus.webp": "Wearing the hat of the positive, creative, emotional, rational, negative and process-oriented",
 "sp4ce-matriz.webp": "Priority matrix by speed and business impact: can wait, next in line and priority",
 "sp4ce-publicos.webp": "The game's audiences: speculators, pro-players and fans",
 "sp4ce-mvp.webp": "MVP delivered on schedule",
 "sp4ce-captacao.webp": "Investment acquisition goal achieved",
 "sp4ce-throughput.webp": "Team throughput up 74%",
 "compra-antiga.webp": "Compra Certa's old help center, on a platform separate from the store",
 "compra-bench-saraiva.webp": "Benchmark: Saraiva's help center, with clear architecture and answers in a few clicks",
 "compra-cardsorting.webp": "Card sorting with the help center's categories and questions",
 "compra-arquitetura.webp": "New information architecture for the help center",
 "compra-wf-logado.webp": "Wireframe of the help center home for a signed-in customer, with orders and topics",
 "compra-wf-subcategoria.webp": "Subcategory wireframe with the topic's questions",
 "compra-wf-resposta.webp": "Answer wireframe with content and rating",
 "compra-wf-semresultado.webp": "No-results search wireframe, with frequent questions and contact channels",
 "compra-wf-avaliacao.webp": "Wireframe of the answer rating and contact channels",
 "compra-final-logado.webp": "Final layout of the help center for a signed-in customer",
 "compra-final-busca.webp": "Final layout of the no-results search",
 "compra-final-chat.webp": "Final chat layout: queue, conversation and rating",
 "compra-final-componentes.webp": "Design system components used in the help center: inputs, selects, controls and navigation",
 "ticket-decisoes.webp": "The three decisions: invest in organic conversion, categorize and group products, and profile-based navigation",
 "ticket-res-aquisicao.webp": "Customer acquisition up 27%, with 22% coming from organic traffic",
 "ticket-res-organico.webp": "Organic traffic +20% and 32% savings on CAC",
 "ticket-res-avaliacao.webp": "Average product rating rose from 3.1 to 4.4",
 "ticket-publicos.webp": "Ticket's three audiences: companies, merchants and benefit users",
 "ticket-objetivos.webp": "Mobile home with profile-based entry and the two goals: lower CAC and sell more products",
 "ticket-problemas.webp": "Problems mapped: product variety, one product for many profiles and a high abandonment rate",
 "ticket-perfis.webp": "Profile entry buttons: HR/company, restaurant and benefit user",
 "ticket-telas.webp": "Final Ticket website screens on desktop and mobile",
 "saude-objetivos.webp": "Saúde iD home on desktop and mobile, with the goals: grow sales and improve the user experience",
 "saude-obstaculos.webp": "Obstacles: complex surgical information, cost, bureaucracy and an unfamiliar business model",
 "saude-workshop.webp": "Team workshop sorting certainties, doubts and assumptions",
 "saude-jornada.webp": "Patient journey stages, from searching for options to recovery",
 "saude-design-system.webp": "Neuron design system components: typography, colors, buttons and fields",
 "saude-pagamentos.webp": "Payment options screen with Pix, more than one card and bank slip",
 "duo-teleconsulta.webp": "Teleconsultation screen on the TeleMed24h platform",
 "duo-desafios.webp": "Challenges: complex product, public and private networks, sensitive data and care overload",
 "duo-perfis.webp": "The four profiles served: doctor, nurse, patient and manager",
 "duo-fila.webp": "Immediate care queue with status, severity and care line",
 "duo-prontuario.webp": "Teleconsultation record with video and anamnesis side by side",
 "duo-agenda.webp": "Medical calendar in day view",
 "duo-quiron.webp": "Quíron, the design system that unified the platforms",
}


# Capas dos cards da home (mockups do Figma recortados de img/cases/). Case sem capa usa a ilustração 3D.
COVERS = {
 "vissimo": ("cover-vissimo.webp", 1010, 586),
 "ticket": ("cover-ticket.webp", 1010, 703),
 "saude-id": ("cover-saude.webp", 1010, 746),
 "duosystem": ("cover-duo.webp", 1010, 694),
 "compra-certa": ("cover-compra.webp", 1010, 806),
 "sp4ce": ("cover-sp4ce.webp", 700, 480),
}


# Ilustrações que ficam no tamanho natural do Figma (680px) em vez de ocupar a largura toda.
SMALL_FIGS = {"vissimo-frentes.webp", "vissimo-problema.webp", "vissimo-design-system.webp", "vissimo-design-to-code.webp", "vissimo-analises.webp", "vissimo-res-ds.webp", "vissimo-res-skills.webp", "vissimo-res-analises.webp",
              "ticket-decisoes.webp", "ticket-res-aquisicao.webp", "ticket-res-organico.webp", "ticket-res-avaliacao.webp",
              "sp4ce-frentes.webp", "sp4ce-desafios.webp", "sp4ce-chapeus.webp", "sp4ce-matriz.webp", "sp4ce-publicos.webp",
              "sp4ce-captacao.webp", "sp4ce-throughput.webp", "sp4ce-mvp.webp"}
