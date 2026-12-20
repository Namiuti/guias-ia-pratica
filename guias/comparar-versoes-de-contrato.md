# Compare versões de contrato com atenção aos detalhes

Um preço menor pode vir acompanhado de mudanças no pagamento, no prazo ou nas cláusulas. Peça à IA uma comparação literal das duas versões, com o trecho anterior, o trecho novo e o impacto de cada diferença.

## Exemplo ilustrativo

Neste exemplo fictício, a proposta v1 custa R$ 4.800, com entrada de 50%, prazo de 15 dias úteis, garantia contratual de 12 meses para defeitos de execução e multa de 10% após o início. A v2 custa R$ 4.500, eleva a entrada a 60%, muda o prazo para 30 dias corridos, remove a garantia escrita e altera a multa para 30% em caso de desistência.

### Total e entrada

- V1: R$ 4.800, com entrada de R$ 2.400.
- V2: R$ 4.500, com entrada de R$ 2.700.
- Ponto para conferir: o total cai R$ 300, mas a entrada sobe R$ 300.

### Prazo

- V1: 15 dias úteis.
- V2: 30 dias corridos.
- Ponto para conferir: a diferença real depende da data inicial, fins de semana e feriados locais.

### Garantia

- V1: 12 meses para defeitos de execução.
- V2: cláusula removida.
- Ponto para conferir: a falta de prazo escrito não exclui eventual garantia prevista em lei.

### Multa

- V1: 10% após o início, R$ 480.
- V2: 30% em caso de desistência, R$ 1.350.
- Ponto para conferir: o percentual triplicou e o gatilho mudou. Cobrança e validade dependem do contrato e da lei.

### Reajuste e extras

- V1: preço fixo até a entrega.
- V2: extras ou troca de marca cobrados à parte.
- Ponto para conferir: o custo final pode superar R$ 4.800.

O exemplo foi comparado sobre texto extraído. Diferenças omitidas pelo OCR ou presentes apenas em imagens podem passar despercebidas.

## Prompt de comparação

```text
Compare a VERSÃO 1 e a VERSÃO 2 sem fazer um resumo geral antes.

Entregue quatro partes:
1. Tabela com item ou cláusula, trecho literal da v1, trecho literal da v2 e impacto prático.
2. Cláusulas removidas na v2, citando o texto integral da v1.
3. Cláusulas adicionadas na v2, citando o texto integral da v2.
4. Todos os números alterados, incluindo valores, percentuais, prazos, datas e multas.

Se não tiver certeza, escreva CONFERIR MANUALMENTE. Não invente cláusulas.

VERSÃO 1:
[cole aqui]

VERSÃO 2:
[cole aqui]
```

## Prompt de conferência financeira

```text
Com base apenas nas diferenças encontradas, calcule em reais e dias a mudança do valor total, da entrada e das parcelas. Calcule o valor exato de cada multa, identifique quando pode ser cobrada e liste itens em aberto que podem gerar custo extra. Mostre a conta de cada linha e marque dúvidas como CONFERIR MANUALMENTE.
```

## Prompt para pedir esclarecimentos

```text
Escreva uma mensagem curta e educada ao fornecedor. Faça uma pergunta por linha para cada risco ou remoção, cite o número da cláusula e peça confirmação por escrito. Não conclua se a cláusula é válida ou inválida.
```

## Limites e conferência

Confira cada citação nos documentos originais com a busca do editor. Revise a numeração completa para encontrar cláusulas ausentes. Em arquivos longos, compare blocos menores, como cláusulas 1 a 10 e depois 11 a 20. Ferramentas de diff comparam texto extraído e podem não capturar omissões de OCR ou conteúdo em imagens.

A comparação ajuda a localizar pontos para revisão. Para contratos de valor alto, societários ou trabalhistas, confirme a análise com um advogado. A garantia legal pode existir mesmo sem prazo contratual escrito. A aplicação e os efeitos de uma multa dependem do contrato e da lei aplicável.

## Fonte e crédito

Baseado no guia AVATAR-006 aprovado. Trilha “Cipher”, de Kevin MacLeod, Incompetech, CC BY 4.0.
