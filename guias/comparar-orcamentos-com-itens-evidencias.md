# Compare orçamentos com a mesma base de itens

Propostas em PDF, e-mail e mensagens podem destacar preços que não incluem os mesmos serviços. Para comparar três fornecedores, extraia os mesmos cinco itens de cada proposta e guarde a citação literal que comprova cada valor:

1. Serviço.
2. Material.
3. Frete ou deslocamento.
4. Descarte.
5. Garantia por escrito.

Se a proposta não disser claramente que um item está incluído ou quanto custa, registre `NAO_INFORMADO`. A ausência de cobrança explícita não quer dizer que o item seja grátis. Marque a proposta como incompleta e peça a confirmação por escrito antes de comparar totais.

## Exemplo ilustrativo

Os nomes, valores e textos abaixo são fictícios e servem somente para demonstrar o método.

### Proposta A

O serviço custa R$ 4.200. O material foi estimado em R$ 950, o frete e deslocamento em R$ 180, e o descarte e a limpeza final em R$ 120. A garantia escrita é de seis meses.

- Serviço: R$ 4.200,00, com base em “Pintura completa R$ 4.200”.
- Material: R$ 950,00, com base em “estimado em R$ 950”. Como é estimativa, peça um teto fechado.
- Frete: R$ 180,00, com base em “Frete e deslocamento: R$ 180”.
- Descarte: R$ 120,00, com base em “Descarte e limpeza final: R$ 120”.
- Garantia escrita: seis meses.
- Total comparável: R$ 5.450,00, R$ 1.250,00 acima do valor de capa.

### Proposta B

A proposta informa valor fechado de R$ 4.800,00, com materiais, deslocamento e descarte incluídos. A garantia escrita é de 12 meses. Os itens incluídos têm custo extra de R$ 0,00, e o total comparável fica em R$ 4.800,00.

### Proposta C

A mensagem informa R$ 4.500 pelo serviço e diz que material e frete serão definidos depois. Material, frete, descarte e garantia ficam como `NAO_INFORMADO`. A proposta está incompleta e deve ser complementada antes de entrar na comparação de preço.

## Prompt para extrair os cinco itens

```text
Você vai organizar propostas de fornecedores. Use somente estes cinco itens:
servico, material, frete, descarte e garantia_escrita.

Para cada item, informe o valor em reais, o prazo exato ou NAO_INFORMADO, conforme couber, e copie a citação literal que comprova a informação.
Use R$ 0,00 para material, frete ou descarte somente quando o texto disser claramente que o item está incluído.
Se um item não estiver mencionado, escreva NAO_INFORMADO. Não estime, não suponha inclusão e não complete lacunas.
Marque como INCOMPLETO qualquer proposta que tenha pelo menos um NAO_INFORMADO. Não escolha uma proposta incompleta como vencedora. Sinalize valores estimados ou variáveis.

Propostas:
[COLE AQUI OS TEXTOS, DEPOIS DE REMOVER DADOS PESSOAIS]
```

## Prompt para pedir complementação

```text
Com base nos itens marcados como NAO_INFORMADO e nos valores classificados como estimados, escreva uma mensagem curta e educada para cada fornecedor.
Peça confirmação por escrito do custo fechado de cada item pendente, da validade da proposta e da forma de pagamento, separando preço à vista de parcelamento e juros quando houver.
Não invente valores nem condições.
```

## Confira a soma com Decimal

A conta pode ser conferida fora do assistente com o módulo padrão `decimal` do Python. Este exemplo fictício sinaliza as lacunas antes de somar:

```python
from decimal import Decimal

propostas = [
    {"id": "A", "capa": Decimal("4200.00"), "itens": {
        "servico": Decimal("4200.00"),
        "material": Decimal("950.00"),
        "frete": Decimal("180.00"),
        "descarte": Decimal("120.00"),
        "garantia_escrita": "6 meses"}},
    {"id": "B", "capa": Decimal("4800.00"), "itens": {
        "servico": Decimal("4800.00"),
        "material": Decimal("0.00"),
        "frete": Decimal("0.00"),
        "descarte": Decimal("0.00"),
        "garantia_escrita": "12 meses"}},
    {"id": "C", "capa": Decimal("4500.00"), "itens": {
        "servico": Decimal("4500.00"),
        "material": "NAO_INFORMADO",
        "frete": "NAO_INFORMADO",
        "descarte": "NAO_INFORMADO",
        "garantia_escrita": "NAO_INFORMADO"}},
]

for proposta in propostas:
    faltantes = [nome for nome, valor in proposta["itens"].items()
                 if valor == "NAO_INFORMADO"]
    if faltantes:
        print(proposta["id"], "INCOMPLETO", len(faltantes), "lacunas")
    else:
        total = sum(valor for valor in proposta["itens"].values()
                    if isinstance(valor, Decimal))
        print(proposta["id"], "TOTAL:", total,
              "EXTRA:", total - proposta["capa"])
```

Saída para esses dados: A totaliza R$ 5.450,00, com R$ 1.250,00 além do preço de capa; B totaliza R$ 4.800,00; C fica incompleta com quatro lacunas. Se preferir planilha, separe os itens em colunas e mantenha `NAO_INFORMADO` como texto, sem converter a omissão em zero.

## Conferência antes de decidir

- Remova CPF, telefone, endereço completo, dados bancários e nomes de terceiros antes de enviar documentos a uma ferramenta de IA pública.
- Revise manualmente cada citação. OCR de PDF escaneado ou imagem pode ignorar rodapés, asteriscos e observações.
- Confirme por escrito itens ausentes, estimativas, validade da proposta e prazo de entrega. Diferencie dias úteis de corridos.
- Compare o preço à vista e o parcelado, incluindo juros.
- A falta de uma cláusula de garantia escrita não elimina eventuais garantias legais aplicáveis ao serviço. Para contratos de alto valor ou dúvidas, consulte um profissional.

## Fontes

- [Documentação do módulo Decimal do Python](https://docs.python.org/3/library/decimal.html)
- [Autoridade Nacional de Proteção de Dados](https://www.gov.br/anpd/pt-br)

Todos os valores e textos do exemplo são ilustrativos. A IA pode errar ao ler documentos; confira o original antes de assumir um gasto.
