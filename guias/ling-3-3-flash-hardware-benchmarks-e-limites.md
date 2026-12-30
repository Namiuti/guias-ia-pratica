# Ling-3.3-flash: benchmarks, hardware e limites

O Ling-3.3-flash, da inclusionAI, é um modelo multimodal de código aberto com licença MIT. Ele recebe texto, imagens e vídeo e gera texto. A ficha oficial informa 560 bilhões de parâmetros no total e 25 bilhões ativos por token, com janela de contexto de 1.048.576 tokens.

Esses números descrevem o modelo, não o que cabe em um computador comum. Os pesos FP8 ocupam cerca de 567 GB em disco. A receita do vLLM estima aproximadamente 680 GB de VRAM agregada para carregar o modelo, antes de reservar memória para contexto, cache e entradas multimodais. As configurações oficiais apontam para servidores com várias GPUs, como oito H200 ou quatro B300/GB300. Um PC doméstico típico não atende a esse requisito.

## O que os benchmarks dizem

Na comparação publicada pela equipe do modelo com o Ling-3.2-flash, a taxa de alucinação no AA-Omniscience caiu de 34,7% para 20,8%, uma redução relativa de 40,1%. A acurácia nessa avaliação subiu de 31,8% para 34,0%. No GDP.pdf, a proporção de tarefas que cumpriram todos os requisitos passou de 24,8% para 38,0%.

São resultados dos testes divulgados pelos autores em conjuntos específicos. Eles não garantem a mesma melhora em português, em documentos da sua área ou no seu fluxo. Antes de trocar um modelo, monte um conjunto pequeno de exemplos reais e anonimizados, defina o que conta como resposta correta e compare as saídas com o mesmo critério.

## Escolha como executar

- Para experimentar sem operar infraestrutura, procure um provedor que ofereça o modelo e confira onde processa os dados, limites, preço e retenção antes de enviar conteúdo.
- Para hospedar, consulte as receitas atuais do vLLM ou do SGLang. Elas exigem versões e configurações compatíveis com a arquitetura do modelo; não trate um comando antigo como garantia de funcionamento.
- A equipe também publica o DSpark, um modelo auxiliar separado para decodificação especulativa. Ele é opcional e acrescenta outro checkpoint e requisitos de configuração.

O tamanho de contexto de 1M não significa que seja barato ou simples manter um milhão de tokens em uma conversa. O contexto e as entradas de imagem ou vídeo também consomem memória. Na prática, reduza concorrência ou limite o tamanho das entradas quando faltar capacidade.

## Um ajuste útil para tarefas diretas

O modo de raciocínio vem ativado por padrão no template de conversa. Para uma tarefa curta e direta, a API compatível com OpenAI permite desligá-lo por chamada:

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:30000/v1",
    api_key="EMPTY",
)

response = client.chat.completions.create(
    model="inclusionAI/Ling-3.3-flash",
    messages=[
        {"role": "user", "content": "Resuma o texto em três tópicos."}
    ],
    extra_body={
        "chat_template_kwargs": {"enable_thinking": False}
    },
)

print(response.choices[0].message.content)
```

Esse exemplo supõe que um servidor compatível já esteja rodando localmente. Ele não instala o modelo nem o torna viável em hardware insuficiente. Para tarefas que exigem raciocínio, mantenha o modo ativo e avalie a resposta.

## Antes de usar

1. Verifique se a GPU, a memória e as versões de vLLM ou SGLang correspondem à receita escolhida.
2. Teste com exemplos que representem seu uso, incluindo casos em português. Meça erros e latência; não use apenas a pontuação divulgada pelo fornecedor.
3. Não envie documentos pessoais, confidenciais ou de clientes a um provedor sem entender a política de dados e ter autorização para esse tratamento.
4. Se executar código do modelo ou um servidor local, revise o código remoto e restrinja rede, arquivos e permissões. As receitas podem exigir confiança em código remoto.
5. Confirme se a licença MIT e as licenças dos componentes associados atendem ao uso pretendido.

## Fontes

- [Ficha oficial do Ling-3.3-flash e resultados publicados](https://huggingface.co/inclusionAI/Ling-3.3-flash)
- [Receita de execução no vLLM](https://recipes.vllm.ai/inclusionAI/Ling-3.3-flash)
- [Guia de implantação no SGLang](https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash)
- [Checkpoint DSpark](https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark)
- [Resumo público dos dados de treinamento](https://huggingface.co/inclusionAI/AI-Transparency/blob/main/Ling-3.3-flash_TDS-Summary.pdf)
