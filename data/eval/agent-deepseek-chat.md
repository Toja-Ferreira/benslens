# Agent check with `deepseek-chat`

Written by `scripts/agent_eval.py`. Do not edit by hand.

| Kind of question | Passed |
|---|---|
| lookup | 8/8 |
| not stated | 2/2 |
| count | 2/2 |
| advice | 3/4 |
| out of scope | 3/3 |

## Failures
- Qual é o melhor plano para uma pequena empresa em Portugal?
  - 'Encontrei 5 planos de grupo em Portugal (de um total de 26 documentos no conjunto de dados):\n\n| Plano | Seguradora |\n|---|---|\n| Allianz Saúde Empresas | Allianz Portugal |\n| CARAVELA Saúde Empresas Médis (Opção A) | Médis / CARAVELA |\n| MAPFRE Saúde – Empresas (Opção A) | MAPFRE Seguros Gerais |\n| '
  - not returned by a tool: []
