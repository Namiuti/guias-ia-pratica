# MiniCPM-o 5.5: hardware, benchmarks e limites

O MiniCPM-o 5.5 é um modelo multimodal aberto da OpenBMB. Ele combina entrada de áudio, vídeo e texto com saída de voz e chamada de ferramentas em uma interação full-duplex. Os pesos foram publicados sob a licença Apache 2.0. O uso comercial ainda deve respeitar os termos da licença e as dependências do ambiente escolhido.

## O tamanho do modelo muda conforme a execução

O modelo usa uma arquitetura MoE de 35B-A3B: cerca de 35,94 bilhões de parâmetros no total e aproximadamente 3 bilhões ativos por token. O total de pesos em BF16 é de cerca de 71,9 GB. A documentação da OpenBMB indica uma GPU H100 de 80 GB para vLLM; a execução em tempo real com vLLM-Omni pode exigir duas H100.

No Mac com Apple Silicon, a versão GGUF Q4_K_M ocupa cerca de 20 GB para os pesos do LLM. Esse número não inclui os módulos de áudio, visão, síntese de voz e conversão de tokens em áudio. O guia de `llama.cpp-omni` recomenda pelo menos 32 GB de memória unificada e 35 GB livres em disco.

Uma implementação para iPad M4 com LES 2.0 relata 7,58 GiB de memória, comparados a 42,4 GiB na configuração de referência, e latência P95 de 0,88 s. São medições publicadas pelo projeto, em um ambiente específico. Não compare esses números diretamente com a execução no Mac ou com vLLM.

## Como ler os benchmarks

O repositório do projeto publica resultados de avaliação próprios. Entre os exemplos estão 76,6 no Omni-StreamingEval, 86,4 no FDB v1.5 e 60,0 no FDB v3. A equipe também compara esses resultados a modelos de outros fornecedores. Trate os números como benchmarks autorreportados: versões, hardware, protocolos e configurações podem mudar a comparação.

Para avaliar uma máquina local, anote o backend, a quantização, a memória disponível, os módulos carregados e a latência percebida. Teste áudio, vídeo e interrupções com entradas que representem seu uso. Um resultado publicado não garante o mesmo desempenho no seu dispositivo.

## Três limites para planejar

1. O model card lista inglês (`en`) e chinês (`zh`). Valide português brasileiro com exemplos próprios antes de depender do modelo em produção.
2. O modelo não executa sozinho um fluxo completo de controle de computador (CUA). A documentação descreve uso com um agente em segundo plano, como o CPM-o Desktop.
3. A integração `llama.cpp-omni` usa um `prompt_cache.gguf` preparado com cinco etapas e uma chamada `POST omni_init`. Siga a versão atual do guia de implantação para executar essa sequência de inicialização.

## Roteiro curto de avaliação

Copie este pedido para um assistente que consiga consultar os materiais técnicos:

```text
Compare as formas documentadas de executar MiniCPM-o 5.5 em uma máquina local.
Use somente a documentação oficial do projeto e do backend citado.
Separe requisitos de memória, espaço em disco, GPU e módulos auxiliares.
Para cada número, cite a URL e o trecho da fonte. Identifique benchmarks como
autorreportados e não trate resultados de hardware diferente como equivalentes.
Liste os idiomas declarados e descreva o suporte a controle de computador.
Se a fonte não informar algo, escreva “não informado”.
```

Em seguida, teste uma tarefa real em português. Registre a versão do modelo e do backend, a quantização, a memória usada e se a fala pode ser interrompida durante a resposta. Repita o teste algumas vezes antes de decidir se a experiência atende ao seu caso.

## Exemplo de inventário de hardware em Python

O trecho abaixo compara a memória declarada com a capacidade disponível. É uma triagem simples: não estima a RAM adicional usada pelos módulos auxiliares nem garante que o backend consiga carregar o modelo.

```python
from decimal import Decimal

pesos_bf16_gb = Decimal("71.9")
q4_llm_gb = Decimal("20")
ram_mac_recomendada_gb = Decimal("32")
les_ipad_gib_reportados = Decimal("7.58")

ram_disponivel_gb = Decimal(input("Memória disponível (GB): ").strip())

print(f"Pesos BF16 publicados: {pesos_bf16_gb} GB")
print(f"Q4_K_M do LLM, aproximadamente: {q4_llm_gb} GB")
print(f"RAM mínima recomendada para o caminho Mac: {ram_mac_recomendada_gb} GB")
print(f"LES 2.0 no iPad M4, valor reportado: {les_ipad_gib_reportados} GiB")
print("A capacidade informada atende à recomendação de RAM do caminho Mac?",
      ram_disponivel_gb >= ram_mac_recomendada_gb)
print("Inclua espaço para módulos auxiliares, cache e o sistema operacional.")
```

GB e GiB são unidades diferentes. A comparação acima só verifica a recomendação de RAM para o caminho Mac; o valor reportado para o iPad é uma medição de outra implementação.

O exemplo oficial com Transformers usa `trust_remote_code=True`. Esse parâmetro permite executar código do repositório do modelo. Antes de habilitá-lo, confira os arquivos e a revisão que você vai carregar; prefira fixar uma revisão conhecida em vez de confiar automaticamente no código mais recente.

## Fontes

- [Repositório MiniCPM-o](https://github.com/OpenBMB/MiniCPM-o)
- [Model card MiniCPM-o 5.5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [Pesos GGUF](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf)
- [Guia llama.cpp-omni](https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md)
- [Guia vLLM](https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_o5dot5/vllm.md)
