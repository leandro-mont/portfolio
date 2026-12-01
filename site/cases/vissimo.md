# IA no fluxo de design, da análise de usabilidade ao código

> Criei skills de IA que automatizam etapas do design, um design system AI first e um fluxo design to code.

- Autor: Leandro Monteiro, Product Designer Specialist | UX Designer
- Empresa: Víssimo
- Papel: UX Designer Specialist (consultor)
- Período: mai/2026 a nov/2026
- Time: 
- Plataforma: E-commerces e apps de vinho (web, iOS e Android) e sistemas internos
- Temas: IA aplicada a design, Design System AI first, Design to code, Automação

## Resultados em números

- **1 design system**: para 3 marcas (Víssimo, Grand Cru e Evino) com temas claro e escuro e acessibilidade (WCAG AA) desde a base
- **9 plugins**: de IA que criei para o marketplace interno de skills: design system, análise de produto, benchmark e base de produto
- **10 análises**: de uso e heurísticas feitas com IA em um mês, cada uma de ~2 dias para ~3 horas (~60 horas economizadas)
- **46 componentes**: React prontos para produção, gerados direto do Figma, cobrindo 3 marcas

## Contexto

- Na Víssimo atuei como consultor de UX com um objetivo claro: usar IA para que o time de design entregasse mais rápido, sem perder qualidade nem a base em pesquisa.
- A Víssimo é o grupo dono da Grand Cru e da Evino, com e-commerces, apps e sistemas internos. Cada marca tinha sua própria biblioteca de componentes e o time de design produzia análises e especificações à mão.

## O problema

Boa parte do tempo do time ia para tarefas repetitivas: consolidar achados de testes, documentar componentes e traduzir telas para especificações de desenvolvimento.

## O que eu fiz

- Design system único e AI first: um só sistema para as três marcas, nos temas claro e escuro. Tokens em quatro camadas (primitivos, marca, tema e dimensão), base de componentes shadcn/ui e contraste WCAG AA em todas as combinações. Trocar a marca e o tema no frame raiz basta para a tela inteira se adaptar, sem mexer nos componentes.
- Documentação para pessoas e para agentes: um guia de uso para designers e devs e regras escritas para que a IA gere telas e código usando só tokens, nunca cor ou espaçamento solto.
- Design to code: da biblioteca no Figma sai um pacote que um script converte em variáveis CSS, tema do Tailwind e componentes React. Do mesmo código saem três projetos no Lovable, um por marca, que se atualizam sozinhos a cada mudança.
- Skills de IA no marketplace interno (plugins do Claude Code que qualquer pessoa do time instala com um comando): criei 9 plugins, entre eles a skill do design system multimarca, o bench-maker (benchmark de UX no FigJam), o guru de produto (responde dúvidas só com a base de produto, com fonte) e uma cadeia de skills de análise de produto (análise de uso, padrões de uso, heurística, voz do cliente, testes A/B e insights de melhorias) que trocam achados num formato comum e têm testes automáticos.
- Análises de usabilidade com IA: as skills cruzam dados do Microsoft Clarity e do Google Analytics com o que os clientes dizem, e entregam relatórios com cada número ligado a período, amostra e fonte. Rotinas automáticas coletam os dados todo dia e geram a análise a cada quinze dias.

## Decisões e trade-offs

- A IA acelera a síntese, mas a decisão continua humana. Mantive a validação dos achados comigo para evitar conclusões erradas.
- Documentar o design system para agentes exigiu mais rigor de nomenclatura do que um design system tradicional, e esse rigor também ajudou as pessoas do time.

## Resultados

- Um design system para 3 marcas e 2 temas, com 46 componentes React prontos para produção, gerados direto do Figma.
- 9 plugins de IA criados para o marketplace interno de skills.
- 10 análises de uso e heurísticas em novembro de 2026, cobrindo os sites, os apps e os clubes da Evino e da Grand Cru. Com IA, cada análise caiu de ~2 dias para ~3 horas, cerca de 60 horas economizadas no mês.

## O que levo para o próximo time

Um processo de design que combina pesquisa com usuários e automação com IA, pronto para ser adaptado a outro produto.

Página: https://leandro-monteiro.com/cases/vissimo.html
