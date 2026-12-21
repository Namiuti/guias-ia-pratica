# Testar o modo persistente do GPT-6.3 Astra

O modo persistente do GPT-6.3 Astra, no Codex e na Responses API, dá ao modelo mais tempo para trabalhar em uma solicitação. Ele pode testar uma solução, investigar uma falha e tentar outra abordagem. Isso não substitui uma verificação independente do resultado.

## Áudio e vídeo como contexto

Se o recurso estiver disponível na sua conta, você pode enviar uma gravação curta da tela e pedir que o modelo identifique o clique que veio antes de um erro ou descreva o que ouviu. Evite incluir senhas, códigos ou documentos pessoais na gravação.

## Exemplo: testar uma função pequena

Abra uma pasta de teste vazia no Codex. Confira se o modo persistente está disponível e veja sua cota antes de começar. Cole o prompt abaixo:

```text
Nesta pasta, crie uma função em Python que some os minutos de uma lista e devolva horas e minutos. Escreva e rode testes para [30, 50], [60] e []. Se algum falhar, corrija a função e rode de novo. Pare ao passar nos três testes ou após três tentativas. Mostre o comando, a saída real e o que ficou pendente. Use só a biblioteca padrão e trabalhe apenas nesta pasta.
```

Espere, nessa ordem, `1h20`, `1h00` e `0h00`. Confira o comando e a saída executados. Se passar de primeira, teste também `[75, 50]`; o resultado esperado é `2h05`.

## Quando usar

Uma pergunta rápida pode ser resolvida no modo comum. O modo persistente pode ajudar quando uma falha é difícil de reproduzir e você consegue definir um teste claro para conferir a correção.

A OpenAI descreveu uma avaliação com até 24 horas por problema. Esse período foi uma janela de avaliação, não uma promessa de duração para cada tarefa. A disponibilidade e a cota dependem da conta e das configurações atuais.

## Fonte

[OpenAI, apresentação do GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/).
