# Qwen-Image-3.5: custos, edição consistente e transparência

Qwen-Image-3.5 é um serviço de geração e edição de imagens no Alibaba Cloud Model Studio. A documentação lista até dez imagens de referência por pedido e edição iterativa com consistência ao longo de mais de cem rodadas. O serviço é acessado por API; os preços abaixo são da região Singapura, escopo International.

## Quanto custa um pedido

Na tabela International de Singapura, cada imagem de entrada custa US$ 0,008. Cada imagem de saída custa US$ 0,012 em 1K ou US$ 0,024 em 2K. O preço anterior da saída do Qwen-Image-3.0-pro era US$ 0,040 em 1K e US$ 0,075 em 2K. Isso representa quedas de 70% e 68%, respectivamente. A entrada, por outro lado, subiu de US$ 0,003 para US$ 0,008.

- Uma referência e uma saída 1K custam US$ 0,020. Com os preços anteriores, a mesma conta seria US$ 0,043, uma redução de aproximadamente 53,5%.
- Dez referências e uma saída 1K custam US$ 0,092: US$ 0,080 pelas entradas e US$ 0,012 pela saída.
- Uma saída 2K custa o dobro da saída 1K nesta região.

O cálculo inclui somente as imagens cobradas no pedido. A página de preços também indica uma cota promocional gratuita de dez imagens somando entradas e saídas, válida conforme as condições da conta. Outras regiões têm valores diferentes. Confirme região, escopo, cota e cobrança no console antes de estimar um lote.

### Conferir os valores com Decimal

Este exemplo usa Decimal para comparar o custo de uma entrada mais uma saída 1K com os preços atuais e anteriores.

```python
from decimal import Decimal

entrada_atual = Decimal("0.008")
saida_1k_atual = Decimal("0.012")
entrada_anterior = Decimal("0.003")
saida_1k_anterior = Decimal("0.040")

def custo(refs, preco_entrada, preco_saida):
    return refs * preco_entrada + preco_saida

um_ref = custo(1, entrada_atual, saida_1k_atual)
dez_refs = custo(10, entrada_atual, saida_1k_atual)
antes = custo(1, entrada_anterior, saida_1k_anterior)
reducao = (Decimal("1") - um_ref / antes) * Decimal("100")

assert um_ref == Decimal("0.020")
assert dez_refs == Decimal("0.092")
print("1 referência + 1 saída 1K: US$ {:.3f}".format(um_ref))
print("10 referências + 1 saída 1K: US$ {:.3f}".format(dez_refs))
print("Redução contra os preços anteriores: {:.1f}%".format(reducao))
```

## Duas opções que não podem ser combinadas

consistent_edit tenta preservar áreas fora da edição solicitada e serve para continuar uma sequência de alterações. A documentação recomenda fornecer uma imagem RGB de referência única como base. Para seguir com outra rodada, envie a imagem retornada anteriormente como a nova referência.

force_rgba pede uma imagem de saída com canal alfa. Descreva no prompt quais áreas devem ficar transparentes. Os dois parâmetros são mutuamente exclusivos: em cada pedido escolha consistent_edit ou force_rgba, nunca ambos.

## Chamadas copiáveis com o SDK OpenAI

Os campos específicos do Model Studio vão em extra_body. Substitua os valores de workspace e URL de imagem pelos da sua conta e use a região correspondente ao endpoint. A URL da imagem de saída é temporária, então baixe o resultado dentro do prazo documentado.

```python
import os
from openai import OpenAI

workspace = os.environ["DASHSCOPE_WORKSPACE_ID"]
client = OpenAI(
    api_key=os.environ["DASHSCOPE_API_KEY"],
    base_url=(
        f"https://{workspace}.ap-southeast-1.maas.aliyuncs.com"
        "/compatible-mode/v1"
    ),
    timeout=600.0,
)

# Edição iterativa: envie uma única imagem de referência.
edit = client.images.generate(
    model="qwen-image-3.5",
    prompt="Mude somente a cor da parede para azul. Preserve o restante.",
    size="1024x1024",
    n=1,
    extra_body={
        "image": "https://example.com/reference.png",
        "consistent_edit": True,
    },
)
print(edit.data[0].url)
```

Para gerar uma imagem com transparência, faça outro pedido e use force_rgba. Não inclua consistent_edit:

```python
rgba = client.images.generate(
    model="qwen-image-3.5",
    prompt="Um ícone de folha verde, isolado, com fundo transparente.",
    size="1024x1024",
    n=1,
    extra_body={"force_rgba": True},
)
print(rgba.data[0].url)
```

Não envie negative_prompt para a versão 3.5. Esse parâmetro é documentado apenas para a série 3.0; para excluir algo, descreva a composição desejada no prompt positivo.

## Latência, limites e segurança

- A reescrita do prompt vem ativada por padrão. Na versão 3.5, prompt_extend_mode usa agent e enable_thinking fica ativado. O modo agent pode aumentar a latência; desative ou ajuste a reescrita se o fluxo exigir respostas mais rápidas.
- A documentação informa limite de 60 requisições por minuto e até dez tarefas assíncronas simultâneas nas regiões listadas. O limite efetivo pode variar por implantação.
- A compatibilidade OpenAI aceita uma a dez imagens de entrada na edição. Cada arquivo deve ter até 10 MB e dimensões entre 1 e 8.000 pixels; a documentação recomenda 384 a 2.048 pixels.
- Proteja a chave em variável de ambiente. Não coloque credenciais em código, notebook compartilhado ou repositório.
- Evite enviar imagens pessoais, confidenciais ou de clientes sem autorização e sem entender o tratamento e a retenção dos dados.

## Fontes oficiais

- [Página do Qwen-Image-3.5](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5)
- [Preços do Model Studio](https://www.alibabacloud.com/help/en/model-studio/model-pricing)
- [Referência da API de geração e edição](https://www.alibabacloud.com/help/en/model-studio/qwen-image-generation-and-editing-api-reference)
