# Transformar uma transcrição em ata sem inventar decisões

Resumos livres podem transformar uma sugestão em compromisso, atribuir uma tarefa a “todos” ou converter um prazo relativo em data fechada. Separe o conteúdo em três blocos e exija citação literal para cada item.

## Exemplo trabalhado

O diálogo abaixo é fictício e serve apenas para demonstrar a revisão. Ele tem oito falas.

```text
09:02 Ana: Pessoal, o orçamento de R$ 4.800 da nova landing page está aprovado. Pode fechar com a gráfica digital.
09:05 Bruno: Legal. Eu mando o briefing atualizado pro Lucas até quarta, dia 30/12.
09:08 Carla: A gente bem que podia colocar um vídeo de depoimento na capa, né?
09:10 Bruno: Boa ideia, mas vamos ver se dá tempo em janeiro.
09:13 Ana: Também precisamos trocar as fotos antigas da home.
09:15 Carla: Verdade, quem sabe a gente contrata um fotógrafo depois do feriado.
09:18 Ana: Outra coisa: fica definido que o atendimento pelo WhatsApp segue das 8h às 18h.
09:21 Bruno: Fechado. Ah, eu aviso os pacientes da mudança do link antes do lançamento.
```

**Decidido**

- Aprovar o orçamento de R$ 4.800 para a landing page. Evidência: “o orçamento de R$ 4.800 da nova landing page está aprovado” (09:02, Ana).
- Manter o atendimento pelo WhatsApp das 8h às 18h. Evidência: “fica definido que o atendimento pelo WhatsApp segue das 8h às 18h” (09:18, Ana).

**Tarefas**

- Enviar o briefing atualizado a Lucas. Dono: Bruno. Prazo: 30/12/2026, quarta-feira. A fala diz “até quarta, dia 30/12”.
- Trocar as fotos antigas da página inicial. Dono: SEM DONO. Prazo: SEM PRAZO.
- Avisar sobre a mudança do link antes do lançamento. Dono: Bruno. Prazo: SEM PRAZO; “antes do lançamento” é um marco relativo, sem data fechada.

**Em aberto**

- Vídeo de depoimento na capa: foi sugerido e ficou para avaliar em janeiro.
- Contratar fotógrafo depois do feriado: foi uma possibilidade, sem decisão.

A auditoria em Python cobriu 8/8 falas, encontrou 2 decisões, 3 tarefas e 2 itens em aberto. Uma tarefa não tinha dono; duas não tinham prazo fechado. A data de quarta-feira, 30/12/2026, foi conferida no calendário. Isso valida apenas o exemplo fictício: não houve teste de uma ferramenta de transcrição ou de uma reunião real.

## Prompt 1: gerar uma ata em três blocos

```text
Aja como secretário de reunião rigoroso. Leia a transcrição e separe tudo em exatamente três blocos:
1. DECIDIDO: somente o que foi explicitamente aprovado.
2. TAREFA: ação concreta, com dono e prazo. Se o dono não estiver explícito, escreva SEM DONO. Se não houver data fechada, escreva SEM PRAZO e registre o marco relativo em observação.
3. EM ABERTO: sugestões, ideias e dúvidas sem decisão. Não transforme esses itens em tarefas.

Cada item deve incluir horário, nome de quem falou e uma citação literal exata. Não use “Equipe” ou “Todos” como dono se isso não estiver na fala. No final, conte as falas analisadas e liste trechos ambíguos ou sem identificação de falante.

Transcrição:
[COLE A TRANSCRIÇÃO]
```

## Prompt 2: auditar uma ata pronta

```text
Compare a ATA PRONTA com a TRANSCRIÇÃO ORIGINAL. Liste problemas nestas categorias:
1. Tarefas criadas a partir de uma ideia ou de “vamos ver”.
2. Donos atribuídos sem confirmação explícita.
3. Prazos ou datas ausentes da transcrição.
4. Decisões ou números que foram omitidos ou alterados.

Para cada problema, inclua a fala literal que serve de evidência. Se não houver suporte, escreva SEM SUPORTE NA TRANSCRIÇÃO.

TRANSCRIÇÃO:
[COLE A TRANSCRIÇÃO]
ATA PRONTA:
[COLE A ATA]
```

## Prompt 3: confirmar pendências

```text
Com base nos itens SEM DONO, SEM PRAZO e EM ABERTO abaixo, escreva uma mensagem curta em português do Brasil, com no máximo oito linhas.
Pergunte quem assume cada item SEM DONO, qual é a data de cada item SEM PRAZO e se cada item EM ABERTO vira tarefa agora ou fica para a próxima reunião. Use linguagem direta, sem jargão corporativo.

Itens:
[COLE OS ITENS]
```

## Revisão antes de compartilhar

A transcrição automática pode trocar nomes quando as pessoas falam juntas, errar números ou cortar palavras. Confira falante, valores e datas no áudio antes de circular a ata. Revise também todas as sugestões, itens sem dono e prazos relativos. Remova informações confidenciais antes de usar ferramentas externas.
