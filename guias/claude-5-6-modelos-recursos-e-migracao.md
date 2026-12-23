# Claude 5.6: modelos, recursos e migração

Este guia resume o anúncio da Anthropic de 21 de dezembro de 2026 sobre Claude Opus 5.6 e Sonnet 5.6. Ele cobre preços informados no lançamento, o recurso 3D Builds e mudanças relevantes para quem usa a API. Confira as páginas oficiais antes de tomar decisões, pois preços e condições promocionais podem mudar.

## Opus e Sonnet

O Sonnet 5.6 aparece como modelo padrão do plano gratuito no claude.ai. Na API, o preço informado para um milhão de tokens é US$ 2 de entrada e US$ 10 de saída. O material do lançamento o indica para tarefas diárias, como revisar código, corrigir bugs e analisar relatórios.

O Opus 5.6 custa US$ 4 por milhão de tokens de entrada e US$ 20 por milhão de tokens de saída. O modo rápido no Google Cloud foi anunciado a US$ 8 e US$ 40, respectivamente. O modelo é voltado a tarefas longas, documentos extensos e trabalho visual.

### Limite temporário de uso

O anúncio descreve um limite de até duas vezes para contas elegíveis nos planos Pro, Max, Ultra, Team e Enterprise por assento. As condições informadas foram:

- A conta ou organização precisava ter sido criada antes de 21 de dezembro de 2026, às 15h no horário de Brasília.
- O período promocional terminava em 3 de janeiro de 2027, às 21h no horário de Brasília.
- A maioria dos assinantes elegíveis receberia um reset gratuito até 25 de dezembro de 2026, às 4h59 no horário de Brasília.

O plano gratuito continua sujeito aos limites normais. No Enterprise, os modelos 5.6 começariam desativados até 5 de janeiro de 2027, salvo alteração do administrador. O modo rápido na plataforma Claude foi anunciado como disponível em breve.

## Exemplo trabalhado: criar um suporte no 3D Builds

O Claude 3D Builds gera objetos 3D a partir de texto, permite refiná-los em conversa e exportá-los para montagem ou impressão. Um pedido útil especifica medidas, função e os pontos que precisam de revisão.

1. Peça um suporte para celular com base de 90 × 75 mm, inclinação de 60 graus e borda frontal de 12 mm.
2. Inclua uma abertura central de 14 mm para o cabo e paredes com pelo menos 4 mm.
3. Depois da primeira versão, peça uma única mudança por vez, como arredondar as quinas.
4. Confira encaixes, estabilidade e dimensões no arquivo exportado e no fatiador antes de imprimir.

Prompt para criar o modelo:

```text
Crie um modelo 3D de um suporte de mesa para smartphone.
Use uma base de 90 mm de largura por 75 mm de profundidade, apoio traseiro inclinado a 60 graus e borda frontal de 12 mm.
Inclua uma abertura central de 14 mm na borda frontal para o cabo de carregamento.
Use paredes com pelo menos 4 mm e cantos externos arredondados.
Antes de finalizar, liste as dimensões principais para eu revisar.
```

Valide a geometria e as dimensões no fatiador antes de imprimir. O modelo gerado pode precisar de ajustes para a impressora e o material usados.

## Uso no plano gratuito

Para revisar um documento, peça citações literais e sinalização de campos ilegíveis. Confira os números na fonte e evite enviar dados confidenciais a uma conta pessoal.

Prompt para revisar uma planilha ou PDF:

```text
Analise o texto ou a tabela abaixo e responda em três blocos:
1. O que mudou ou chamou atenção, com citação literal do trecho.
2. Possíveis riscos, prazos ou valores fora do padrão.
3. Perguntas objetivas que devo confirmar antes de decidir.
Se algum número estiver ausente ou ilegível, marque como REVISAR em vez de estimar.
```

O anúncio também menciona passes extras para assinantes Max e Ultra elegíveis há pelo menos 31 dias e que pagam pela web. As condições excluem a União Europeia, o Reino Unido e alguns outros locais; confira os termos atuais da Anthropic.

## Mudanças na API

No Opus 5.6 e no Sonnet 5.6, o thinking fica sempre ativo. Uma solicitação para desligá-lo retorna erro. Para uma migração a partir do Sonnet 5.5 sem thinking, o changelog recomenda definir o esforço como `low` e aumentar `max_tokens`.

```json
{
  "model": "claude-sonnet-5-6",
  "max_tokens": 4096,
  "output_config": { "effort": "low" },
  "messages": [
    { "role": "user", "content": "Resuma em três tópicos." }
  ]
}
```

Revise também estes pontos antes de atualizar uma integração:

- Valide no backend as respostas JSON: structured outputs não garantem aderência exata ao schema.
- Os resumos de thinking não são enviados por streaming.
- A retenção padrão do Opus 5.6 é de 30 dias; a opção ZDR fica limitada a clientes Enterprise elegíveis.
- Salvaguardas mais rígidas em biologia, cibersegurança, pré-treino de LLMs e criptografia podem redirecionar pedidos para modelos anteriores.

Prompt para revisar uma migração:

```text
Revise este código que chama a API da Anthropic e aponte:
1. Flags que tentem desligar thinking.
2. Chamadas em que max_tokens possa ficar curto com thinking ativo.
3. Structured outputs sem validação de JSON no backend.
Devolva somente o checklist. Não reescreva o código.
```

## Checklist

- Confira preços, modelos e termos promocionais nas páginas oficiais antes de migrar.
- Informe medidas reais no 3D Builds e valide o arquivo no fatiador.
- Remova parâmetros que tentem desligar thinking.
- Valide JSON no backend e reveja `max_tokens`.
- Evite inserir dados confidenciais em contas pessoais.

## Fontes oficiais

- [Anúncio da Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
- [Changelog Claude](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)
- [Novidades do Opus 5.6 na Claude Platform](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- [Novidades do Sonnet 5.6 na Claude Platform](https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6)
- [Claude Sonnet](https://www.anthropic.com/claude/sonnet)

As informações de preço e prazo acima refletem o material de lançamento de 21 de dezembro de 2026. A trilha usada no vídeo é “Luminance”, de Scott Buckley, sob licença CC BY 4.0.
