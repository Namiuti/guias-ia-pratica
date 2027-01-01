# Pix com desconto ou parcelamento sem juros? Calcule a taxa implícita

Uma parcela anunciada como "sem juros" pode embutir um custo: o preço parcelado pode ser maior que o preço no Pix. Compare as duas opções pelo valor de hoje e considere quando vence a primeira parcela.

O exemplo abaixo usa um produto de R$ 1.200,00, pago em dez parcelas de R$ 120,00, e um rendimento líquido de 0,85% ao mês para o dinheiro que ficaria aplicado. Os números são ilustrativos; substitua-os pelos valores e condições da sua compra.

## O que comparar

1. Preço no Pix: valor pago agora, já com desconto.
2. Valor presente das parcelas: desconte cada pagamento pela taxa mensal líquida que você espera obter. Uma parcela vencida em um mês vale `parcela / (1 + taxa)`. Se a primeira vence no ato, ela não é descontada.
3. Taxa implícita do parcelamento: encontre a taxa mensal que faz o valor presente das parcelas ser igual ao preço no Pix. Ela permite comparar o custo do parcelamento com o rendimento que o dinheiro poderia ter.

Se o valor presente das parcelas for maior que o Pix, pagar no Pix deixa uma economia financeira nas condições escolhidas. Se for menor, parcelar e manter o dinheiro aplicado tem vantagem matemática nesse modelo. Uma diferença pequena pode desaparecer com impostos, taxas ou rendimento menor que o estimado.

## Exemplo em Python com Decimal

O código usa busca binária para encontrar a taxa implícita. Também calcula o valor presente do parcelamento usando a taxa líquida informada. A taxa só é retornada quando há uma solução finita; fluxo constante ou preço fora do intervalo possível gera `ValueError`.

```python
from decimal import Decimal, getcontext

getcontext().prec = 32
D = Decimal


def valor_presente(parcela, quantidade, taxa_mensal, primeira_no_ato=False):
    primeiro_mes = 0 if primeira_no_ato else 1
    return sum(
        parcela / (D(1) + taxa_mensal) ** (primeiro_mes + i)
        for i in range(quantidade)
    )


def taxa_implicita(preco_pix, parcela, quantidade, primeira_no_ato=False):
    """Taxa não negativa que iguala o valor presente ao preço no Pix."""
    if quantidade < 1 or parcela <= 0 or preco_pix <= 0:
        raise ValueError("Use valores positivos e pelo menos uma parcela.")
    vp_zero = parcela * quantidade
    limite_inferior = parcela if primeira_no_ato else D("0")
    if primeira_no_ato and quantidade == 1:
        raise ValueError("Fluxo constante: a taxa não pode ser identificada.")
    if preco_pix <= limite_inferior:
        raise ValueError("Não existe taxa finita não negativa para esse preço.")
    if preco_pix > vp_zero:
        raise ValueError("O preço supera o valor presente das parcelas a 0%. ")
    if preco_pix == vp_zero:
        return D("0")
    baixo, alto = D("0"), D("1")
    while valor_presente(parcela, quantidade, alto, primeira_no_ato) > preco_pix:
        alto *= 2
    for _ in range(300):
        meio = (baixo + alto) / 2
        if valor_presente(parcela, quantidade, meio, primeira_no_ato) > preco_pix:
            baixo = meio
        else:
            alto = meio
    return (baixo + alto) / 2


def percentual(valor):
    return f"{valor * 100:.2f}%"


parcelas = D("120")
quantidade = 10
rendimento_liquido = D("0.0085")  # 0,85% ao mês

for nome, pix, primeira_no_ato in [
    ("Pix com 10% de desconto; primeira em 30 dias", D("1080"), False),
    ("Pix com 10% de desconto; primeira parcela no ato", D("1080"), True),
]:
    vp = valor_presente(parcelas, quantidade, rendimento_liquido, primeira_no_ato)
    taxa = taxa_implicita(pix, parcelas, quantidade, primeira_no_ato)
    anual = (D(1) + taxa) ** 12 - 1
    print(nome)
    print("  vantagem do Pix hoje: R$", f"{vp - pix:.2f}")
    print("  taxa implícita:       ", percentual(taxa), "ao mês")
    print("  equivalente anual:    ", percentual(anual))

# Com desconto de 5%, o Pix custa R$ 1.140. Compare com rendimento de 1% ao mês.
pix_5 = D("1140")
vp_5 = valor_presente(parcelas, quantidade, D("0.01"))
taxa_5 = taxa_implicita(pix_5, parcelas, quantidade)
print("\nPix com 5% de desconto; primeira em 30 dias")
print("  vantagem do parcelamento hoje: R$", f"{pix_5 - vp_5:.2f}")
print("  taxa implícita:                ", percentual(taxa_5), "ao mês")
print("  equivalente anual:             ", percentual((D(1) + taxa_5) ** 12 - 1))

# Casos sem raiz finita ou sem taxa identificável devem falhar explicitamente.
for args in [(D("120"), D("120"), 10, True), (D("1200"), D("120"), 1, True)]:
    try:
        taxa_implicita(*args)
    except ValueError:
        pass
    else:
        raise AssertionError(f"Esperava ValueError para {args}")
assert taxa_implicita(D("1200"), D("120"), 10) == 0
```

Resultado com esses valores, arredondado para centavos e duas casas:

- 10% de desconto (R$ 1.080,00), primeira parcela em 30 dias, rendimento de 0,85% ao mês: taxa implícita de 1,96% a.m. (26,27% a.a.); Pix fica R$ 65,76 melhor em valor presente.
- 10% de desconto (R$ 1.080,00), primeira parcela no ato, rendimento de 0,85% ao mês: taxa implícita de 2,42% a.m. (33,28% a.a.); Pix fica R$ 75,49 melhor em valor presente.
- 5% de desconto (R$ 1.140,00), primeira parcela em 30 dias, rendimento de 1,00% ao mês: taxa implícita de 0,94% a.m. (11,93% a.a.); parcelar fica R$ 3,44 melhor em valor presente.

A taxa anual exibida é efetiva: `(1 + taxa mensal) ** 12 - 1`. Ela não é doze vezes a taxa mensal.

## Como usar IA sem terceirizar a conta

Peça à IA que organize a comparação e gere um programa em Python, mas informe as datas e valores explicitamente. Confira se o código considera a primeira parcela no ato ou em 30 dias, se usa rendimento líquido e se compara valores presentes na mesma data. Recalcule os resultados com `Decimal` e valide pelo fluxo de caixa antes de tomar a decisão.

Prompt copiável:

```text
Compare o preço à vista e o parcelamento pelo valor presente. Use estes dados: preço no Pix = R$ 1.080; dez parcelas de R$ 120; primeira parcela em 30 dias; rendimento líquido esperado = 0,85% ao mês. Escreva Python com Decimal, mostre a taxa mensal implícita que iguala o valor presente das parcelas ao Pix e a taxa efetiva anual. Explique cada premissa e não arredonde antes do resultado final.
```

## Antes de decidir

- Confirme se a parcela vence no ato ou depois de 30 dias e se há tarifa, seguro ou condição para obter o desconto.
- Use o rendimento líquido que você realmente conseguiria manter durante o período.
- Preserve a reserva de emergência. Uma vantagem matemática não compensa ficar sem dinheiro para despesas necessárias.
- Trate a taxa implícita como comparação financeira, não como recomendação de crédito.

## Fontes oficiais

- [Calculadora do Cidadão — Banco Central do Brasil](https://www.bcb.gov.br/estabilidadefinanceira/calculadoracidadao)
- [Pix — Banco Central do Brasil](https://www.bcb.gov.br/meiosdepagamento/pix)
- [Módulo decimal — documentação Python 3](https://docs.python.org/3/library/decimal.html)
