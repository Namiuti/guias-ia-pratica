# Kimi K3.2 Flash: cache, custos e limites

O Kimi K3.2 Flash foi lançado em 22 de dezembro de 2026 para tarefas de alto volume e baixa latência. A janela de contexto é de 1.048.576 tokens, sem uma faixa de preço adicional por contexto. O modelo aceita texto, imagem e vídeo como entrada, com respostas em texto, e oferece APIs nos formatos OpenAI e Anthropic. Na data de referência deste guia, os pesos ainda não haviam sido publicados; eram prometidos pela Moonshot AI.

A Moonshot recomenda avaliar o modelo na tarefa real antes de migrar fluxos críticos. Os benchmarks publicados pela empresa incluem GPQA-Diamond 93,2, MMMU-Pro 83,9, OSWorld v2.1 82,1 e APEX-Agents 76,2. Para planejamento complexo e revisão profunda, a documentação aponta o K3.1 Pro como opção mais forte.

## Preços publicados

Os valores abaixo são dólares por um milhão de tokens:

- Entrada sem cache (cache miss): US$ 0,30.
- Saída: US$ 1,20.
- Leitura de prefixo em cache (cache hit): US$ 0,006, desconto de 98% sobre a entrada sem cache.
- Escrita de cache com TTL de 5 minutos: US$ 0,30.
- Escrita de cache com TTL de 1 hora: US$ 0,60.

A plataforma usa cobrança por consumo e exige recarga mínima de US$ 1. O cache é isolado por organização e expira ao fim do TTL.

## Exemplo de custo com prefixo repetido

Considere dez chamadas com o mesmo prefixo fixo de 100.000 tokens e 500 tokens de saída em cada chamada. Os cálculos usam `Decimal` para evitar erros de ponto flutuante.

- Sem cache: dez misses custam US$ 0,3000 pelo prefixo, mais US$ 0,0060 de saída. Total: US$ 0,3060.
- Cache de 5 minutos: uma escrita e nove leituras custam US$ 0,0354 pelo prefixo. Com a saída, o total é US$ 0,0414, uma redução de 86,5% no custo total.
- Cache de 1 hora: uma escrita e nove leituras custam US$ 0,0654 pelo prefixo. Com a saída, o total é US$ 0,0714, uma redução de 76,7% no total.

A economia do prefixo fixo é de 88,2% com TTL de 5 minutos e 78,2% com TTL de 1 hora. Se o raciocínio `max` gerar 4.000 tokens de saída em cada chamada, a saída custa US$ 0,0480 e o cenário de cache de 5 minutos totaliza US$ 0,0834.

O cache reconhece o prefixo a partir do início. Uma data, hora, ID aleatório ou trecho variável antes do conteúdo fixo pode invalidar o cache subsequente. Blocos parciais que não completam uma unidade de cache contam como miss.

### Escolha do TTL

- **5 minutos:** use quando as chamadas repetidas chegam em intervalos menores que cinco minutos. Cada hit renova o prazo sem custo de escrita adicional.
- **1 hora:** pode ajudar quando há pausas de cinco a 60 minutos. A escrita custa o dobro, mas dois hits extras podem compensar uma nova escrita.
- **Mais de uma hora:** o TTL de uma hora pode não compensar se o prefixo raramente for reutilizado nessa janela.

## Três cuidados com os parâmetros

1. `reasoning_effort` vem como `max`. O raciocínio permanece ligado e pode produzir respostas longas, elevando o custo de saída. Para tarefas simples, a documentação recomenda escolher `low`, `medium` ou `high` conforme a necessidade.
2. Mudar o nível de `reasoning_effort` no meio de uma conversa invalida os acertos do cache de prefixo. Escolha o nível antes de iniciar a sessão e mantenha-o fixo.
3. Alguns parâmetros de amostragem são fixos. A API retorna erro se a chamada tentar usar valores personalizados: `temperature` em 1.0, `top_p` em 0.95, `n` em 1, e `presence_penalty` e `frequency_penalty` em 0.

O modelo também pode explicar demais perguntas curtas. Peça um formato definido ou uma resposta estruturada em JSON. Se ele atuar como agente de código, restrinja o diretório e use sandbox e regras explícitas de acesso; o agente pode inspecionar arquivos fora da pasta esperada se as permissões permitirem.

## Exemplo Python com cache implícito de uma hora

O exemplo usa uma variável de ambiente para a chave. As opções de cache são enviadas em `extra_body`, para compatibilidade com versões estritas do SDK OpenAI.

```python
import os
from pathlib import Path
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["MOONSHOT_API_KEY"],
    base_url="https://api.moonshot.ai/v1",
)
base = Path("manual.md").read_text(encoding="utf-8")

for pergunta in [
    "Resuma as três regras de reembolso.",
    "Liste os prazos em dias úteis.",
]:
    resposta = client.chat.completions.create(
        model="kimi-k3.2-flash",
        reasoning_effort="low",
        extra_body={"prompt_cache_options": {"mode": "implicit", "ttl": "1h"}},
        messages=[
            {"role": "system", "content": base},
            {"role": "user", "content": pergunta},
        ],
    )
    print(resposta.choices[0].message.content)
```

Mantenha o texto reutilizável no começo da mensagem de sistema e deixe dados variáveis, como a pergunta, para depois. Nunca coloque a chave da API no código-fonte.

## Prompt para reduzir a saída

```text
Responda em no máximo cinco linhas, sem introdução.
Use apenas trechos do documento acima.
Se a informação não constar, escreva NAO_INFORMADO.
Retorne JSON com as chaves: resposta, citacao_literal.
```

## Calculadora local de prefixo

```python
from decimal import Decimal

def custo_prefixo(tokens, chamadas, ttl="5m"):
    milhoes = Decimal(tokens) / Decimal(1_000_000)
    escrita = Decimal("0.30") if ttl == "5m" else Decimal("0.60")
    hit = Decimal("0.006")
    miss = Decimal("0.30")
    sem_cache = chamadas * milhoes * miss
    com_cache = milhoes * escrita + (chamadas - 1) * milhoes * hit
    economia = (1 - com_cache / sem_cache) * 100
    return sem_cache, com_cache, economia

print(custo_prefixo(100_000, 10, "5m"))
```

Com os parâmetros do exemplo, dez chamadas com prefixo de 100.000 tokens custam US$ 0,3000 sem cache e US$ 0,0354 pelo prefixo com TTL de cinco minutos.

## Checklist antes de produção

- Guarde a chave em variável de ambiente, nunca no código.
- Mantenha o conteúdo fixo no início do prompt de sistema; evite datas e IDs aleatórios antes dele.
- Remova `temperature`, `top_p`, `n` e penalidades da chamada, pois seus valores aceitos são fixos.
- Defina `reasoning_effort` antes de começar a sessão.
- Escolha TTL de 5 minutos ou 1 hora conforme o intervalo entre chamadas.
- Limite o tamanho da resposta ou peça um formato estruturado.
- Use sandbox e permissões de diretório se o modelo puder operar sobre arquivos.
- Avalie a política de dados e a LGPD antes de enviar dados pessoais ou sensíveis.

## Fontes oficiais

- [Anúncio do Kimi K3.2 Flash](https://www.kimi.com/blog/kimi-k3-2-flash)
- [Quickstart e limitações](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart.md)
- [Context caching](https://platform.kimi.ai/docs/guide/context-caching.md)
- [Referência dos modelos e parâmetros](https://platform.kimi.ai/docs/api/models-overview.md)
- [Preços da API](https://platform.kimi.ai/docs/pricing/chat.md)
- [Catálogo de modelos no OpenRouter](https://openrouter.ai/api/v1/models)
