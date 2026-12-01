# Imagens dos cases exportadas do Figma ([Personal] Case, frames "Project image").
# Arquivos em ../img/cases/. Chave: slug do case -> título da seção (igual ao de content.py) -> lista de (arquivo, alt, largura, altura).
# Seção que não existir mais em content.py é ignorada sem erro.
FIGS = {
 "ticket": {
  "Contexto": [("ticket-publicos.webp", "Os três públicos da Ticket: empresas, estabelecimentos comerciais e usuários do benefício", 1249, 481)],
  "O desafio": [("ticket-objetivos.webp", "Home mobile com entrada por perfil e os dois objetivos: diminuir o CAC e aumentar a venda dos produtos", 1251, 981)],
  "O que descobrimos com os stakeholders": [("ticket-problemas.webp", "Problemas mapeados: variedade de produtos, mesmo produto para vários perfis e alta taxa de abandono", 680, 338)],
  "Decisões": [("ticket-perfis.webp", "Botões de entrada por perfil: RH/empresa, restaurante e beneficiário", 680, 229)],
  "Do wireframe ao protótipo": [("ticket-telas.webp", "Telas finais do site da Ticket no desktop e no celular", 1307, 1049)],
 },
 "saude-id": {
  "Contexto": [("saude-objetivos.webp", "Home da Saúde iD no desktop e no celular, com os objetivos: aumentar as vendas e melhorar a experiência do usuário", 1332, 1454)],
  "O desafio": [("saude-obstaculos.webp", "Obstáculos: informação cirúrgica complexa, custo, burocracia e modelo de negócio pouco conhecido", 1169, 898)],
  "Aprendendo com quem já entende": [
   ("saude-workshop.webp", "Workshop com o time separando certezas, dúvidas e suposições", 680, 348),
   ("saude-jornada.webp", "Etapas da jornada do paciente, da busca por opções até a recuperação", 680, 498),
  ],
  "O que construímos": [
   ("saude-design-system.webp", "Componentes do design system Neuron: tipografia, cores, botões e campos", 718, 468),
   ("saude-pagamentos.webp", "Tela de formas de pagamento com Pix, mais de um cartão e boleto", 680, 481),
  ],
 },
 "duosystem": {
  "Contexto": [("duo-teleconsulta.webp", "Tela de teleconsulta da plataforma TeleMed24h", 680, 525)],
  "O desafio": [
   ("duo-desafios.webp", "Desafios: produto complexo, rede pública e privada, dados sensíveis e sobrecarga de atendimento", 680, 491),
   ("duo-perfis.webp", "Os quatro perfis atendidos: médico, enfermeiro, paciente e gestor", 680, 491),
  ],
  "O que desenhei": [
   ("duo-fila.webp", "Fila de atendimento imediato com status, gravidade e linha de cuidado", 1200, 682),
   ("duo-prontuario.webp", "Prontuário de teleconsulta com vídeo e anamnese lado a lado", 1200, 697),
   ("duo-agenda.webp", "Agenda médica com visão por dia", 1200, 695),
   ("duo-quiron.webp", "Quíron, o design system que unificou as plataformas", 680, 556),
  ],
 },
}


# Textos alternativos em inglês (usados na versão /en/).
FIG_ALT_EN = {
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
