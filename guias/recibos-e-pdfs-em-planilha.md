# Organizar recibos e PDFs em uma planilha

Uma extração de recibos funciona melhor quando a tabela tem colunas definidas antes do envio. Use ponto e vírgula entre campos e peça à IA para marcar como `REVISAR` qualquer dado que não esteja legível. Assim, valores duvidosos ficam visíveis para conferência.

## Exemplo de saída

Exemplo fictício, com valores apenas para demonstrar o formato:

```csv
data;descricao;valor;forma_pagamento;status
2026-12-01;Papelaria;18,90;Cartão;OK
2026-12-02;Transporte;REVISAR;Cartão;REVISAR
2026-12-03;Alimentação;32,50;Pix;OK
```

Na segunda linha, o valor estava ilegível no comprovante. Confira esse lançamento na imagem antes de substituir `REVISAR` por um número. Não some nem use valores marcados para revisão.

## Prompt para recibos e notas

```text
Leia os recibos e notas anexados e devolva somente CSV em UTF-8. Use ponto e vírgula como separador e mantenha exatamente estas colunas nesta ordem: data;descricao;valor;forma_pagamento;status.

Use a data no formato AAAA-MM-DD e o valor com vírgula decimal, sem símbolo de moeda. Não deduza informações. Se um campo estiver ausente ou ilegível, escreva REVISAR nesse campo e também em status. Use OK em status apenas quando todos os campos estiverem legíveis. Preserve cada documento como uma linha e não invente linhas.
```

## Prompt para faturas ou extratos em PDF

```text
Extraia as transações do PDF anexado para CSV em UTF-8, separado por ponto e vírgula. Use exatamente estas colunas: data;descricao;valor;tipo;status.

Mantenha a ordem original das transações. Escreva a data como AAAA-MM-DD e use vírgula decimal nos valores. Em tipo, use entrada ou saída somente quando o documento indicar isso claramente. Não calcule saldo nem complete dados por inferência. Se uma data, descrição ou valor estiver ausente ou ilegível, escreva REVISAR no campo e no status; caso contrário, use OK.
```

## Prompt para comparar orçamentos

```text
Compare os orçamentos anexados. Devolva somente CSV em UTF-8, usando ponto e vírgula e estas colunas nesta ordem: fornecedor;item;quantidade;preco_unitario;frete;total;status.

Copie os valores e descrições como aparecem nos documentos. Use vírgula decimal. Não estime frete nem calcule um total que não esteja informado. Marque com REVISAR qualquer campo ausente, ilegível ou que exija cálculo; use OK apenas quando os dados estiverem claros. Não recomende um fornecedor.
```

## Conferência antes de importar

1. Abra o CSV em um editor de texto e confirme que cada linha tem a mesma quantidade de separadores.
2. Confira na imagem original todos os campos com `REVISAR` e também alguns valores marcados como `OK`.
3. Importe no Excel (`Dados > De Texto/CSV`, codificação UTF-8 e delimitador ponto e vírgula) ou cole no Google Planilhas e use "Dividir texto em colunas" com ponto e vírgula. Verifique se datas e valores ficaram em colunas próprias.
4. Só use os dados depois de corrigir os campos que precisam de revisão.
