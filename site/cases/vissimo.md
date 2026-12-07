# Ensinei a IA a fazer o trabalho chato do time de design

_Case Víssimo: IA aplicada a design, design system multimarca e design to code_

> Criei 9 plugins de IA, um design system AI first para Víssimo, Grand Cru e Evino e um fluxo que leva o Figma direto para React. Só nas análises de uso, foram cerca de 60 horas economizadas em um mês.

- Autor: Leandro Monteiro, Product Designer Specialist | UX Designer
- Empresa: Víssimo
- Papel: UX Designer Specialist (consultor)
- Período: mai/2026 a nov/2026
- Time: 
- Plataforma: E-commerces e apps de vinho (web, iOS e Android) e sistemas internos
- Temas: IA aplicada a design, Design System AI first, Design to code, Automação

## Resultados em números

- **1 design system**: para 3 marcas (Víssimo, Grand Cru e Evino), com temas claro e escuro e acessibilidade WCAG AA desde a base
- **9 plugins**: de IA que criei para o marketplace interno de skills: design system, análise de produto, benchmark e base de produto
- **2 dias → 3 h**: por análise de uso e heurística feita com IA. Foram 10 análises em um mês, cerca de 60 horas economizadas
- **46 componentes**: React prontos para produção, gerados direto do Figma, cobrindo as 3 marcas

## Contexto

- Entrei na Víssimo como consultor de UX com uma missão clara: usar IA para o time de design entregar mais rápido, sem perder qualidade e sem largar a pesquisa.
- A Víssimo é o grupo da Grand Cru e da Evino. São e-commerces, apps e sistemas internos, e cada marca tinha a própria biblioteca de componentes. Análises e especificações eram feitas à mão.

## O problema

Boa parte do tempo do time ia para tarefa repetitiva: juntar achados de testes, documentar componentes e transformar tela em especificação para o desenvolvimento.

## O que eu fiz

- Um design system para as três marcas, pensado para IA desde o início. Tokens em quatro camadas, primitivos, marca, tema e dimensão, base de componentes shadcn/ui e contraste WCAG AA em todas as combinações. Troco a marca e o tema no frame raiz e a tela inteira se adapta, sem mexer em nenhum componente.
- Documentação para pessoas e para agentes. Escrevi um guia de uso para designers e devs e regras para que a IA gere telas e código só com tokens, nunca com cor ou espaçamento solto.
- Do Figma para o código. A biblioteca exporta um pacote que um script converte em variáveis CSS, tema do Tailwind e componentes React. O mesmo código alimenta três projetos no Lovable, um por marca, que se atualizam sozinhos a cada mudança.
- 9 plugins de IA no marketplace interno de skills, que qualquer pessoa do time instala com um comando no Claude Code. Entre eles estão a skill do design system multimarca, o bench-maker, que monta benchmarks de UX no FigJam, o guru de produto, que responde dúvidas só com a base de produto e mostra a fonte, e uma cadeia de seis skills de análise: uso, padrões de uso, heurística, voz do cliente, testes A/B e insights de melhoria. Elas trocam achados num formato comum e têm testes automáticos.
- Análise de usabilidade com IA. As skills cruzam dados do Microsoft Clarity e do Google Analytics com o que os clientes dizem, e cada número do relatório vem com período, amostra e fonte. Rotinas automáticas coletam os dados todo dia e geram uma análise nova a cada quinze dias.

## Decisões e trade-offs

- A IA acelera a síntese, mas a decisão continua humana. Mantive comigo a validação dos achados antes de qualquer um virar recomendação.
- Escrever o design system para agentes exigiu nomes muito mais rigorosos do que num design system comum. Esse rigor acabou ajudando as pessoas do time também.

## Resultados

- Um design system para 3 marcas e 2 temas, com 46 componentes React prontos para produção, gerados direto do Figma.
- 9 plugins de IA criados para o marketplace interno de skills.
- 10 análises de uso e heurísticas em novembro de 2026, cobrindo os sites, os apps e os clubes da Evino e da Grand Cru. Com IA, cada análise caiu de cerca de 2 dias para 3 horas, umas 60 horas economizadas no mês.

## O que levo para o próximo time

Um jeito de trabalhar que junta pesquisa com usuários e automação com IA, e que dá para adaptar a qualquer produto. Se o seu time perde horas com tarefa repetitiva, é exatamente isso que eu gosto de resolver.

Página: https://leandro-monteiro.com/cases/vissimo.html
