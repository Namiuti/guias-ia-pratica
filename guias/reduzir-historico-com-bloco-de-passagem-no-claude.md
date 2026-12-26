# Reduza o histórico de conversas com um bloco de passagem no Claude

Conversas longas acumulam contexto. Ao trocar de assunto ou iniciar uma etapa nova, você pode pedir um resumo curto, abrir outro chat e levar só as decisões e restrições necessárias.

Essa prática reduz o texto repetido no histórico do chat. Ela não reinicia o limite de uso da conta, que também depende do plano e das regras atuais do Claude.

## Uma simulação de dez trocas

O exemplo abaixo considera dez turnos. Cada turno acrescenta uma pergunta de 200 palavras e uma resposta de 800 palavras. O cálculo soma o histórico reenviado a cada turno, como um modelo simplificado de conversa.

| Cenário | Texto somado na entrada dos dez turnos |
| --- | ---: |
| Manter os dez turnos no mesmo chat | 47.000 palavras |
| Abrir outro chat depois do quinto turno e levar um resumo de 150 palavras | 22.750 palavras |

Nesse modelo, a segunda opção soma 51,6% menos palavras. Com um anexo inicial de 4.000 palavras, os totais simulados são 87.000 e 42.750 palavras, uma redução de 50,9%.

Os valores vêm de uma simulação em Python. Eles medem texto bruto de entrada e não são uma previsão da cota consumida no Claude. O cálculo não inclui cache de prompts, instruções internas, diferenças entre modelos, ferramentas ou anexos além do cenário descrito.

Este código reproduz os dois totais principais:

```python
def sim(turnos=10, por_turno=1000, entrada=200,
        corte=None, resumo=150):
    hist, total = 0, 0
    for t in range(1, turnos + 1):
        if corte and t == corte + 1:
            hist = resumo
        total += hist + entrada
        hist += por_turno
    return total

print(sim())          # 47000
print(sim(corte=5))   # 22750 (-51.6%)
```

## Prompt 1: criar o bloco de passagem

No fim da conversa atual, peça um resumo curto com os dados necessários para continuar:

```text
Crie um BLOCO DE PASSAGEM para eu continuar esta tarefa em um chat novo.

Regras:
1. Use no máximo 150 palavras.
2. Não invente dados nem preencha lacunas. Escreva "NÃO CONFIRMADO" quando faltar informação.
3. Use exatamente estas quatro seções:
   - OBJETIVO: uma frase direta
   - DECIDIDO: decisões fechadas, com números exatos
   - RESTRIÇÕES: tom, formato, limites e itens a evitar
   - PRÓXIMO PASSO: a próxima pergunta ou entrega
4. Não inclua saudação nem explicação fora do bloco.
```

Exemplo fictício:

```text
OBJETIVO: Preparar uma proposta simples de serviço.
DECIDIDO: O preço e o prazo ainda não foram definidos.
RESTRIÇÕES: Escrever em português claro, em uma página, sem jargão jurídico.
PRÓXIMO PASSO: Perguntar qual serviço será oferecido e quais são o preço e o prazo.
```

O limite de palavras ajuda a manter o resumo focado. Se a tarefa precisar de mais contexto, inclua apenas o que muda a próxima resposta.

## Prompt 2: continuar em um chat novo

Abra uma conversa nova, cole o bloco de passagem e depois faça a próxima pergunta:

```text
Use apenas o bloco de passagem abaixo como contexto inicial.
Não presuma informações além do que está escrito. Se faltar um dado necessário, pergunte antes de responder.

[COLE O BLOCO DE PASSAGEM AQUI]

Minha próxima tarefa é: [DESCREVA EM UMA FRASE].
```

Confira datas, valores e nomes antes de seguir. O resumo pode omitir algo que você considera importante.

## Prompt 3: guardar regras recorrentes em Projetos

Use Projetos para instruções e materiais que se repetem em várias conversas. A documentação do Claude informa que usuários do plano gratuito podem criar até cinco projetos. Limites e recursos podem mudar; confira a ajuda oficial antes de organizar seu fluxo.

```text
Papel: [ex.: assistente de revisão comercial].
Público: [ex.: pequenos negócios no Brasil].
Regras fixas:
- Responda em português brasileiro claro e direto.
- Evite introduções longas e frases genéricas.
- Mostre a conta quando houver números, prazos ou cálculos.
- Avise quando faltar informação ou quando não tiver certeza.
Formato padrão: [ex.: até cinco tópicos curtos ou uma tabela simples].
```

Para um documento extenso, considere separar as páginas necessárias antes de anexá-lo a uma conversa. Se o material for estável e usado com frequência, adicione-o ao conhecimento do Projeto.

## O que essa prática pode e não pode fazer

Um bloco de passagem pode diminuir quanto do histórico anterior você leva para um chat novo e deixar a tarefa mais delimitada. Ele não altera o limite global de uso da conta nem garante uma economia específica. O Claude também pode reaproveitar trechos em cache, e o efeito depende do produto, plano, modelo e conteúdo enviado.

A ajuda oficial descreve limites de uso e de tamanho de conversa separadamente. Consulte as regras atuais em [Como funcionam os limites de uso e de tamanho](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) e [Como criar e gerenciar Projetos](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects). Para o funcionamento de cache na API, veja a [documentação de prompt caching da Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
