# Como revisar lançamentos do cartão com ajuda de IA

Uma comparação entre dois meses pode revelar cobranças que merecem conferência: duplicatas prováveis, reajustes, assinaturas cobradas por intermediários e parcelas aparentemente fora de ordem. Um alerta é um motivo para verificar, não uma prova de fraude nem uma garantia de estorno.

## Remova dados pessoais primeiro

Para procurar padrões, geralmente bastam data, descrição e valor. Não cole nome completo, CPF, endereço, número do cartão, CVV, últimos quatro dígitos, código de autorização, NSU, PDF bruto ou link que exponha dados bancários. Substitua dados reais por marcadores como `[DADO_OCULTO]`, `[TITULAR_OCULTO]`, `[CARTAO_OCULTO]` e `[REF_OCULTA]`.

Este exemplo simples ajuda a limpar texto copiado. Ele não identifica todos os tipos de dado pessoal, então revise o resultado antes de compartilhar:

```python
import re

def anonimizar(texto: str) -> str:
    texto = re.sub(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b", "[DADO_OCULTO]", texto)
    texto = re.sub(r"\b(?:\d{4}[ -]?){3}\d{4}\b", "[DADO_OCULTO]", texto)
    texto = re.sub(r"(?i)(final|cart[aã]o)\s+\d{4}", r"\1 [DADO_OCULTO]", texto)
    return texto
```

## Exemplo fictício: novembro e dezembro de 2026

Os nomes e lançamentos são ilustrativos. O total passou de R$ 826,60 em novembro para R$ 872,60 em dezembro, uma diferença de R$ 46,00. Como outros gastos variáveis diminuíram, olhar apenas o total não mostra os quatro pontos que precisam de conferência.

- `STREAMING NUVEM`: R$ 39,90 em novembro e R$ 54,90 em dezembro. Reajuste de R$ 15,00, ou 37,6%.
- `CAFE ESTACAO SUL`: duas ocorrências de R$ 42,90 em 9 e 10 de dezembro. Duplicata provável; confira no aplicativo.
- `MP*CLUBE LEITURA`: R$ 49,90 nos dois meses. O intermediário recorrente soma R$ 598,80 ao ano se mantido por 12 meses.
- `LOJA ELETRONICOS`: R$ 150,00 identificado como parcela 02/06 em novembro e 04/06 em dezembro. A sequência pulou uma parcela; mantenha esse valor separado dos três alertas mensais até confirmar se houve antecipação ou erro de contagem.

Os três alertas mensais somam R$ 107,80: R$ 42,90 + R$ 15,00 + R$ 49,90. A parcela de R$ 150,00 não entra nessa soma porque pode ter uma explicação diferente.

## Prompt para comparar dois meses

Cole somente os lançamentos já anonimizados. Peça citações literais das linhas comparadas e use `REVISAR` para alertas; não peça à IA que declare fraude ou garanta estorno.

```text
Você é um revisor de lançamentos de cartão.
Analise apenas os lançamentos anonimizados dos Meses A e B.

Regras:
1. Não invente compras nem complete valores ilegíveis. Se faltar dado, escreva NAO_INFORMADO.
2. Para cada alerta, cite literalmente as linhas dos dois meses ou as duas ocorrências no mesmo mês.
3. Use o status REVISAR. Não acuse fraude e não prometa estorno.

Procure estes quatro sinais:
- DUPLICATA: mesmo estabelecimento normalizado, mesmo valor, até um dia de diferença e sem indicação de parcela.
- REAJUSTE: serviço recorrente presente nos dois meses com valor maior no Mês B; calcule diferença em reais e percentual.
- PARCELA_FORA_DA_ORDEM: parcela que não avançou exatamente uma posição, total de parcelas diferente ou valor divergente.
- INTERMEDIARIO_RECORRENTE: cobrança recorrente com prefixos como MP*, PAG*, DL*, EBN* ou HOTMART*; informe o custo anual estimado usando o valor mensal vezes 12.

Mostre cada tipo de alerta, estabelecimento, citação literal, diferença em reais e status REVISAR. Ao final, separe a soma mensal dos alertas diretos das parcelas fora de ordem.

Lançamentos do Mês A:
[COLE AQUI]

Lançamentos do Mês B:
[COLE AQUI]
```

Se o PDF tiver duas colunas, confira se a extração não misturou uma data com o valor da outra coluna. Converter o conteúdo para CSV simples antes da análise pode facilitar a conferência.

## Trechos de referência para uma auditoria em Python

O bloco a seguir mostra os critérios determinísticos de comparação. É uma referência de lógica, não um programa pronto para executar: as listas e variáveis de entrada (`dez`, `valor_dez`, `valor_nov`, `nome`, `parcela_nov`, `parcela_dez`) precisam ser carregadas com os lançamentos já revisados. Use `Decimal` para valores monetários.

```python
from decimal import Decimal, ROUND_HALF_UP
from datetime import date
import re
import unicodedata

PREFIXOS = ("MP*", "PAG*", "DL*", "PGS*", "EBN*", "HOTMART*")

def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", texto.upper()).strip()

# Formato de lançamento: (data_iso, descrição, valor_str, parcela_ou_None)
# 1. Duplicata provável, até um dia de diferença
for i in range(len(dez)):
    for j in range(i + 1, len(dez)):
        d1, nome1, valor1, parcela1 = dez[i]
        d2, nome2, valor2, parcela2 = dez[j]
        if nome1 == nome2 and valor1 == valor2 and not parcela1 and not parcela2:
            if abs((d2 - d1).days) <= 1:
                print("REVISAR_DUPLICATA", nome1, valor1, d1, d2)

# 2. Reajuste percentual de serviço recorrente
if valor_dez > valor_nov:
    diferenca = valor_dez - valor_nov
    percentual = (diferenca / valor_nov * Decimal("100")).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    )
    print("REVISAR_REAJUSTE", nome, diferenca, f"+{percentual}%")

# 3. Parcela fora da sequência
numero_nov, total_nov = map(int, parcela_nov.split("/"))
numero_dez, total_dez = map(int, parcela_dez.split("/"))
if (numero_dez != numero_nov + 1 or total_dez != total_nov
        or valor_dez != valor_nov):
    print("REVISAR_PARCELA", nome, parcela_nov, "->", parcela_dez)
```

`Decimal` preserva os centavos na aritmética. Ainda assim, confira se os valores e datas foram extraídos corretamente antes de interpretar o resultado.

## Antes de contestar uma cobrança

- Abra o aplicativo oficial do emissor. Não use links de SMS ou e-mail para cancelar uma cobrança.
- Confira data e hora exatas. Cafés, aplicativos de entrega e pedágios podem gerar duas compras legítimas de mesmo valor.
- Para cobranças com `MP*` ou `PAG*`, confira o comprovante no e-mail e o histórico de assinaturas antes de cancelar.
- Se confirmar uma cobrança indevida, conteste pelo canal oficial e guarde protocolo e capturas de tela.
- Prazos e regras de contestação variam conforme contrato, emissor e bandeira.

OCR e extração de PDF podem trocar 6 por 8 ou perder linhas em tabelas complexas. Nomes fantasia também podem mudar de um mês para outro. Esta técnica ajuda a organizar a conferência; não substitui orientação financeira ou jurídica. Um alerta não prova fraude, e erro de leitura precisa ser conferido no aplicativo oficial do emissor.

## Fontes

- [Documentação do módulo Decimal do Python](https://docs.python.org/3/library/decimal.html)
- [ANPD: proteção de dados](https://www.gov.br/anpd/pt-br)
- [Banco Central: cartão de crédito](https://www.bcb.gov.br/estabilidadefinanceira/cartaocredito)
- [CERT.br: golpes](https://cartilha.cert.br/fasciculos/golpes/fasciculo-golpes.pdf)
