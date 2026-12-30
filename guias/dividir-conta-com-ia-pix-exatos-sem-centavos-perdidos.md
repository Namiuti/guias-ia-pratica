# Divida a conta com IA e confira os Pix até o centavo

Uma IA pode organizar gastos de viagem ou churrasco, mas um rateio confiável precisa preservar quem pagou, quem participou de cada despesa e o total em centavos. O método abaixo calcula a cota por pessoa, desconta o que ela já pagou e confere se o saldo líquido fecha em zero antes de sugerir transferências.

## Quatro travas para o rateio

1. Registre cada gasto com o valor exato, quem pagou e quem participou. Uma pessoa que não consumiu ou foi embora antes não entra automaticamente em todas as despesas.
2. Defina como distribuir os centavos que sobram. O valor destinado a cada participante precisa somar exatamente o total do gasto.
3. Calcule o saldo de cada pessoa como valor pago menos cota. A soma dos saldos deve ser R$ 0,00.
4. Só depois consolide os saldos em transferências. Cada Pix precisa ter pagador, recebedor e valor, e a soma dos Pix deve zerar todos os saldos.

## Exemplo ilustrativo de R$ 480,00

Quatro pessoas pagaram quatro despesas:

- Mercado: Ana pagou R$ 120,00; as quatro pessoas participaram.
- Carvão: Bruno pagou R$ 160,00; participaram Ana e Bruno.
- Bebidas: Carla pagou R$ 80,00; participaram Ana, Bruno e Carla.
- Hospedagem: Diego pagou R$ 120,00; as quatro pessoas participaram.

No gasto de R$ 80,00 dividido por três, sobram dois centavos após dividir em partes iguais. Neste exemplo, o primeiro e o segundo nomes da lista de participantes recebem um centavo adicional. A regra é explícita, repetível e mantém o total em R$ 80,00.

As cotas ficam em R$ 166,67 para Ana, R$ 166,67 para Bruno, R$ 86,66 para Carla e R$ 60,00 para Diego. Depois de descontar o que cada pessoa pagou, Ana deve R$ 46,67, Bruno deve R$ 6,67 e Carla deve R$ 6,66. Diego tem R$ 60,00 a receber. O acerto pode ser feito em três Pix para Diego, nos mesmos valores, e os saldos fecham em R$ 0,00.

## Conferência em Python

O código calcula as cotas em centavos inteiros para distribuir qualquer resto sem erro de ponto flutuante. Decimal mantém os valores monetários exatos nas somas e nos saldos.

~~~python
from decimal import Decimal

pessoas = ["Ana", "Bruno", "Carla", "Diego"]
gastos = [
    ("Mercado", "120.00", "Ana", pessoas),
    ("Carvão", "160.00", "Bruno", ["Ana", "Bruno"]),
    ("Bebidas", "80.00", "Carla", ["Ana", "Bruno", "Carla"]),
    ("Hospedagem", "120.00", "Diego", pessoas),
]

pago = {pessoa: Decimal("0.00") for pessoa in pessoas}
cota = {pessoa: Decimal("0.00") for pessoa in pessoas}

for nome, valor_texto, pagador, participantes in gastos:
    valor = Decimal(valor_texto)
    pago[pagador] += valor
    centavos = int(valor * 100)
    base, resto = divmod(centavos, len(participantes))
    for indice, pessoa in enumerate(participantes):
        parte = base + (1 if indice < resto else 0)
        cota[pessoa] += Decimal(parte) / 100

saldo = {p: pago[p] - cota[p] for p in pessoas}
assert sum(pago.values()) == Decimal("480.00")
assert sum(cota.values()) == Decimal("480.00")
assert sum(saldo.values()) == Decimal("0.00")

devedores = [[p, -v] for p, v in saldo.items() if v < 0]
credores = [[p, v] for p, v in saldo.items() if v > 0]
pix = []
while devedores and credores:
    devedor, valor_devido = devedores[0]
    credor, valor_a_receber = credores[0]
    valor = min(valor_devido, valor_a_receber)
    pix.append((devedor, credor, valor))
    devedores[0][1] -= valor
    credores[0][1] -= valor
    if devedores[0][1] == 0:
        devedores.pop(0)
    if credores[0][1] == 0:
        credores.pop(0)

assert len(pix) == 3
assert sum((valor for _, _, valor in pix), Decimal("0.00")) == Decimal("60.00")
for origem, destino, valor in pix:
    print("{} -> {}: R$ {:.2f}".format(origem, destino, valor))
~~~

Com esses dados, a saída é Ana → Diego: R$ 46,67, Bruno → Diego: R$ 6,67 e Carla → Diego: R$ 6,66. O resultado depende da lista e da regra de centavos usadas; confira os valores antes de enviar qualquer Pix.

## Prompt copiável

~~~text
Organize este rateio sem inventar dados.
Para cada despesa, use apenas: descrição, valor em centavos, pagador e participantes.
Não inclua quem não participou de uma despesa.
Distribua os centavos restantes pela ordem dos participantes e mostre essa regra.
Calcule a cota e o saldo de cada pessoa como pago menos cota.
Confira que a soma das cotas bate com as despesas e que a soma dos saldos é R$ 0,00.
Só então proponha transferências com pagador, recebedor e valor.
Se faltar informação, marque como PENDENTE e não calcule o Pix dessa despesa.
Não envie nenhum pagamento. Mostre os cálculos para conferência humana.
~~~

## Antes do Pix

- Confira cada gasto com o comprovante ou com a pessoa que pagou.
- Confirme quem participou de cada item e se a regra dos centavos foi aplicada.
- Refaça a soma total e confira que o saldo líquido é zero.
- Verifique nome, chave e valor no aplicativo do banco antes de confirmar.
- Evite compartilhar chaves Pix, nomes completos ou comprovantes em ferramentas de IA sem necessidade e autorização.

O Pix é uma forma de transferência instantânea; a conferência dos dados do recebedor e do valor continua sendo responsabilidade de quem autoriza a operação.

## Fontes

- [Módulo decimal da documentação Python](https://docs.python.org/3/library/decimal.html)
- [Pix: informações do Banco Central do Brasil](https://www.bcb.gov.br/meiosdepagamento/pix)
- [Orientações da ANPD sobre proteção de dados pessoais](https://www.gov.br/anpd/pt-br)
