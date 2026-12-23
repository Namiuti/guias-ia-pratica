# Auditar uma soma que ignora células no Excel e no Google Sheets

Uma soma por categoria pode deixar valores de fora sem mostrar erro. Espaços comuns, espaços inseparáveis copiados da web (NBSP, código 160) e números armazenados como texto são causas possíveis.

## Exemplo trabalhado

A tabela abaixo é fictícia. A revisão do exemplo foi feita com simulação independente em Python e consulta à documentação oficial. Não houve execução real no Excel 365 nem no Google Sheets.

| Nome | Valor | Observação |
| --- | ---: | --- |
| Ana Souza | 1000 | Número válido |
| `Ana Souza ` | 800 | Espaço comum no fim |
| `Ana Souza ` | 700 | NBSP no fim |
| Ana Souza | `1.250,00` | Texto numérico |
| Bruno Lima | 900 | Outra categoria |
| Ana Souza | (vazio) | Célula vazia |

A fórmula comum `=SOMASE(A2:A7;"Ana Souza";B2:B7)` soma R$ 1.000,00. Ela deixa de fora R$ 2.750,00 sem gerar `#N/D` ou `#VALOR!`. A limpeza com `ARRUMAR` recupera o valor com espaço comum e chega a R$ 1.800,00; essa função não remove o NBSP. A fórmula abaixo converte os valores e soma R$ 3.750,00 na simulação.

## Fórmulas

No Excel em português (pt-BR):

```excel
=SOMARPRODUTO(
  (ARRUMAR(SUBSTITUIR(A2:A7;CARACT(160);" "))="Ana Souza")
  * SEERRO(VALOR(B2:B7); 0)
)
```

No Google Sheets, use a fórmula com nomes em inglês e separador pt-BR:

```text
=SUMPRODUCT(
  (TRIM(SUBSTITUTE(A2:A7;CHAR(160);" "))="Ana Souza")
  * IFERROR(VALUE(B2:B7); 0)
)
```

No Sheets configurado para inglês, troque `;` por `,`. Se a planilha usar nomes de função localizados, use `SOMARPRODUTO`, `ARRUMAR`, `SUBSTITUIR`, `CARACT`, `SEERRO` e `VALOR`.

No Excel 365, a fórmula funciona com Enter. Em versões antigas, fórmulas matriciais com `SEERRO` sobre intervalos podem exigir `Ctrl+Shift+Enter` ou uma coluna auxiliar.

`VALOR("1.250,00")` depende do locale: pt-BR usa ponto para milhar e vírgula decimal; en-US usa vírgula para milhar e ponto decimal. Se o dado incluir o texto `R$ `, remova esse trecho com `SUBSTITUIR` antes de usar `VALOR`.

`SEERRO` pode ocultar texto inválido, como `12O0` com a letra O. Use um contador de alerta para localizar células preenchidas que não converteram:

```excel
=SOMARPRODUTO(
  (ARRUMAR(SUBSTITUIR(A2:A7;CARACT(160);" "))="Ana Souza")
  * (B2:B7<>"")
  * ÉERROS(VALOR(B2:B7))
)
```

Resultado acima de zero indica valores preenchidos que precisam de revisão manual. No Excel antigo, use uma coluna auxiliar se a fórmula matricial falhar.

## Prompts para copiar

### 1. Auditar uma fórmula

```text
Atue como auditor de planilhas no Excel 365 e Google Sheets, locale pt-BR.
Fórmula atual:
[COLE SUA FÓRMULA]

Amostra fictícia de 3 a 6 linhas, com o mesmo formato da tabela:
[COLE A AMOSTRA]

Sem inventar dados:
1. Aponte causas possíveis, como espaço comum, CARACT(160)/NBSP, número como texto e separador decimal.
2. Reescreva a fórmula em pt-BR e en-US para limpar o texto e tratar células vazias.
3. Sugira uma fórmula para contar células preenchidas que não converteram em número.
```

### 2. Testar casos de borda

```text
Gere três linhas de teste para esta fórmula:
[COLE A FÓRMULA]

Inclua um nome com espaço comum e outro com CARACT(160), o texto numérico brasileiro "1.250,00", uma célula vazia e o texto inválido "abc". Mostre o resultado esperado de cada caso e diga se uma versão antiga do Excel pode exigir coluna auxiliar.
```

### 3. Limpar a base

```text
Com base nesta amostra fictícia, explique como limpar a base uma vez no Excel e no Google Sheets:
[COLE A AMOSTRA]

Mostre como remover espaços extras e CARACT(160) dos nomes, converter valores de texto em números e conferir a soma antes e depois. Não invente valores ausentes.
```

Sempre que possível, limpe os dados na entrada ou use Power Query e a ferramenta de limpeza de espaços do Sheets. Isso reduz a dependência de fórmulas longas.

## Privacidade e conferência

Não cole planilhas reais com CPF, telefone, e-mail ou faturamento confidencial em uma conta pessoal de IA. Use poucas linhas fictícias com o mesmo formato. Confira os valores sinalizados e a soma no próprio Excel ou Sheets antes de usar o resultado, sobretudo em planilhas financeiras ou fiscais.

## Fontes

- [Microsoft: ARRUMAR](https://support.microsoft.com/pt-br/excel/functions/trim-function)
- [Microsoft: SUBSTITUTE](https://support.microsoft.com/en-us/excel/functions/substitute-function)
- [Microsoft: SUMPRODUCT](https://support.microsoft.com/en-us/excel/functions/sumproduct-function)
- [Microsoft: VALUE](https://support.microsoft.com/en-us/excel/functions/value-function)
- [Google Planilhas: SOMARPRODUTO](https://support.google.com/docs/answer/3094294?hl=pt-BR)
- [Google Planilhas: ARRUMAR](https://support.google.com/docs/answer/3094140?hl=pt-BR)
- [Google Planilhas: SEERRO](https://support.google.com/docs/answer/3093304?hl=pt-BR)

A simulação em Python independente registrou `SOMASE=1000`, `TRIM_ONLY=1800`, `FULL=3750` e `ALERT=0`. Os resultados não foram testados no Excel nem no Google Sheets. Funções, separadores e comportamento podem variar por versão e locale.
