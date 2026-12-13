# IA no fluxo de design, da análise de usabilidade ao código

_Case Víssimo: IA aplicada a design, design system multimarca e design to code_

> Desenvolvi 9 plugins de IA, um design system AI first para Víssimo, Grand Cru e Evino e um fluxo de design to code do Figma para React. Somente nas análises de uso, a economia foi de cerca de 60 horas em um mês.

- Autor: Leandro Monteiro, Product Designer Specialist | UX Designer
- Empresa: Víssimo
- Papel: UX Designer Specialist (consultor)
- Período: mai/2026 a nov/2026
- Time: Único designer, com produto e desenvolvimento
- Plataforma: E-commerces e apps de vinho (web, iOS e Android) e sistemas internos
- Temas: IA aplicada a design, Design System AI first, Design to code, Automação

## Resultados em números

- **1 design system**: para 3 marcas (Víssimo, Grand Cru e Evino), com temas claro e escuro e acessibilidade WCAG AA desde a base
- **9 plugins**: de IA que criei para o marketplace interno de skills: design system, análise de produto, benchmark e base de produto
- **2 dias → 3 h**: por análise de uso e heurística feita com IA. Foram 10 análises em um mês, cerca de 60 horas economizadas
- **46 componentes**: React prontos para produção, gerados direto do Figma, cobrindo as 3 marcas

## Contexto

- Entrei na Víssimo como consultor de UX com um objetivo claro: aplicar IA para que o time de design entregasse mais rápido, sem perder qualidade nem a base em pesquisa.
- A Víssimo é o grupo da Grand Cru e da Evino. São e-commerces, apps e sistemas internos, e cada marca tinha a própria biblioteca de componentes. Análises e especificações eram produzidas manualmente.

## O problema

Grande parte do tempo do time era consumida por tarefas repetitivas: consolidar achados de testes, documentar componentes e traduzir telas em especificações para o desenvolvimento.

## O que eu fiz

- Um design system para as três marcas, pensado para IA desde o início. Tokens em quatro camadas, primitivos, marca, tema e dimensão, base de componentes shadcn/ui e contraste WCAG AA em todas as combinações. Basta trocar a marca e o tema no frame raiz para a tela inteira se adaptar, sem alterar nenhum componente.
- Documentação para pessoas e para agentes. Escrevi um guia de uso para designers e devs e regras para que a IA gere telas e código apenas com tokens, nunca com valores soltos de cor ou espaçamento.
- Do Figma para o código. A biblioteca exporta um pacote que um script converte em variáveis CSS, tema do Tailwind e componentes React. O mesmo código alimenta três projetos no Lovable, um por marca, que se atualizam automaticamente a cada mudança, e também foi aplicado no código do e-commerce.
- 9 plugins de IA no marketplace interno de skills, que qualquer pessoa do time instala com um comando no Claude Code. Entre eles estão a skill do design system multimarca, o bench-maker, que monta benchmarks de UX no FigJam, o guru de produto, que responde dúvidas apenas com base na documentação de produto e cita a fonte, e uma cadeia de seis skills de análise: uso, padrões de uso, heurística, voz do cliente, testes A/B e insights de melhoria. Elas trocam achados num formato comum e têm testes automáticos.
- Análise de usabilidade com IA. As skills cruzam dados do Microsoft Clarity e do Google Analytics com o que os clientes dizem, e cada número do relatório vem com período, amostra e fonte. Rotinas automáticas coletam os dados todo dia e geram uma análise nova a cada quinze dias.

## Decisões e trade-offs

- Comecei pelo design system e não pelos plugins. Sem tokens bem nomeados, a IA gerava telas inconsistentes, então a base precisava vir primeiro.
- Um design system único para as três marcas em vez de uma biblioteca por marca. Os tokens em quatro camadas deram mais trabalho no começo, mas qualquer ajuste passou a valer para as três de uma vez.
- Usei o shadcn/ui como base em vez de criar componentes do zero. Abri mão de um pouco de identidade própria e ganhei velocidade e um código que a IA já conhece bem.
- A IA acelera a síntese, mas a decisão continua humana. Mantive sob minha responsabilidade a validação dos achados antes de qualquer recomendação.
- Documentar o design system para agentes exigiu uma nomenclatura mais rigorosa do que a de um design system tradicional, e esse rigor também beneficiou as pessoas do time.

## Resultados

- Um design system para 3 marcas e 2 temas, com 46 componentes React prontos para produção, gerados direto do Figma.
- 9 plugins de IA criados para o marketplace interno de skills. Eles entraram no dia a dia do design para acelerar novos layouts e testar ideias num momento de redefinir a cara do produto.
- O site foi totalmente redesenhado e a nova versão está no ar. Muitas das ideias vieram das explorações rápidas de layout e dos benchmarks feitos com os plugins.
- 10 análises de uso e heurísticas em novembro de 2026, cobrindo os sites, os apps e os clubes da Evino e da Grand Cru. Com IA, cada análise passou de cerca de 2 dias para 3 horas, uma economia de aproximadamente 60 horas no mês.

## O que eu faria diferente

Envolveria os devs mais cedo na nomenclatura dos tokens, para o pacote exportado do Figma já nascer no formato que o código usa.

## O que levo para o próximo time

Um processo de design que combina pesquisa com usuários e automação com IA, pronto para ser adaptado a outros produtos. Reduzir o trabalho repetitivo para que o time foque em decisões de produto é o tipo de desafio que mais me motiva.

Página: https://leandro-monteiro.com/cases/vissimo.html
