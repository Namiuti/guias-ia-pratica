# Orquestrar uma equipe de agentes com evidências

Dividir uma tarefa entre agentes pode ajudar quando cada papel tem uma entrega clara. O orquestrador define o formato e confere o resultado; o especialista extrai informações da fonte. Um prazo sugerido não deve virar compromisso sem confirmação.

## Exemplo ilustrativo

Use estas notas fictícias em duas conversas:

> Lia envia a proposta na sexta. Caio revisa o contrato. Talvez a gente faça uma live.

O objetivo é separar os compromissos confirmados da ideia ainda incerta. A resposta esperada é: Lia envia a proposta na sexta; Caio revisa o contrato, com prazo a definir. A live fica de fora porque aparece apenas como possibilidade.

## Prompt para o orquestrador

```text
Leia as notas e prepare um pedido para o especialista listar as tarefas confirmadas, com responsável e prazo. Aguarde a lista. Quando eu a enviar, compare cada linha com as notas e aponte omissões ou informações inventadas.
```

## Prompt para o especialista

```text
Siga o pedido do orquestrador que colei junto das notas. Liste só compromissos confirmados, um por linha. Use “a definir” quando faltar um dado. Inclua o trecho que comprova cada tarefa.
```

## Prompt para conferir a resposta

```text
Compare a lista com as notas originais. Para cada tarefa, confirme responsável, prazo e trecho de evidência. Marque como “não confirmado” qualquer possibilidade ou detalhe que não apareça nas notas. Não complete dados ausentes; use “a definir”.
```

Teste os papéis com as mesmas notas ao comparar modelos. Se houver troca de nomes ou datas inventadas, ajuste as instruções e confira novamente. Reserve o modelo mais capaz para decisões que realmente exijam esse nível de análise.

## Limites

O exemplo é fictício. A divisão de papéis não garante que uma extração esteja correta: compare cada tarefa com a fonte original e não transforme uma sugestão em prazo ou compromisso.
