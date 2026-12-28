# Tencent Hy4.1 Flash: hardware, desempenho e licença

O Hy4.1 Flash combina uma rede Mixture of Experts (MoE) com a tabela de memória Engram. Embora cerca de 12 bilhões de parâmetros sejam ativados por token, o modelo completo tem 220,26 bilhões de parâmetros. Por isso, “12B ativos” não significa que ele caiba em uma placa com 12 ou 16 GB de memória.

O lançamento oficial ocorreu em 24 de dezembro de 2026, com pesos publicados no Hugging Face, ModelScope e AtomGit. O modelo recebe texto e imagem, aceita contexto de até 1 milhão de tokens e oferece os modos `high` e `no_think` por meio de `reasoning_effort`.

## Como a arquitetura afeta os requisitos

No processamento de texto, são ativados 11,3 bilhões de parâmetros; na visão, 0,43 bilhão. O conjunto inclui uma camada densa, 41 camadas MoE e um drafter DFly2.1 integrado de 0,85 bilhão de parâmetros. A tabela Engram tem 64 bilhões de parâmetros.

A ativação parcial reduz o cálculo feito para cada token. O armazenamento ainda precisa comportar os pesos quantizados do modelo e seus componentes. A memória de execução também varia com o contexto, o mecanismo de inferência e o que é carregado na RAM ou na VRAM.

## Tamanho dos arquivos

Os tamanhos publicados até 27 de dezembro de 2026 variam conforme o formato:

- Base BF16 da Tencent: 440,5 GB (410,3 GiB).
- INT4 oficial da Tencent para vLLM: 215,4 GB (200,6 GiB).
- GGUF Q4_K_M da AngelSlim: 168,4 GB (156,8 GiB).
- GGUF SPARK-4Bit: 162,5 GB (151,3 GiB).
- GGUF Q3_K: 155,4 GB (144,7 GiB).
- GGUF IQ2-AH: 135,0 GB (125,7 GiB).
- Projetor de visão: mais 1,04 GB.

GB usa unidades decimais; GiB usa unidades binárias. O repositório da AngelSlim também publica uma variante IQ2_CH dividida em arquivos de 62,74 e 63,36 GB, somando 126,10 GB. Esse formato fica fora dos cinco builds listados na tabela principal do README do repositório.

Como referência de espaço livre, o guia recomenda reservar pelo menos 180 GB para o GGUF Q4_K_M e 220 GB ou mais para o INT4, incluindo margem para cache. O checkpoint aceita contexto de 1 milhão de tokens, mas a receita oficial do vLLM recomenda 131.072 tokens por padrão para limitar o uso de memória.

## Desempenho publicado

A Tencent informa 74,9% no OSWorld 2.1, teste de uso do computador, com ganho de 6,8 pontos sobre o Hy4 Flash. A empresa cita navegação, formulários e arquivos entre os pontos fortes. Também reconhece que a coordenação entre vários aplicativos e fluxos profissionais especializados ainda está em evolução.

No HF Local LLM Leaderboard v0.2, a avaliação independente da OpenEvals colocou o Hy4.1 Flash INT4 em 22º lugar, com índice Local AI de 71,3 em 100. A medição, publicada em dezembro de 2026, usou vLLM, modo `high`, o harness Pi e três tentativas por tarefa. Os resultados informados incluem 64,2 no DeepSWE, com 113 tarefas, e 78,4 no Terminal-Bench 2.1, com 88 tarefas.

Esses números não são diretamente comparáveis entre ambientes. Quantização, motor de inferência, hardware e nível de raciocínio alteram os resultados. As velocidades publicadas pela AngelSlim incluem 48,1, 45,2 e 44,2 tokens por segundo em decode para Q4_K_M no Mac M5 Max com 128 GB, em contextos de 4K a 32K. Para Q3_K, foram informados 50,3, 49,5 e 47,4 tokens por segundo, com até 70 tokens por segundo em código. Em CUDA com 16 GiB de VRAM e Strata, Q4_K_M com offloading chegou a 38,7 tokens por segundo em texto e 47,6 em código com DFly Q8_0.

## Suporte dos mecanismos

Na data de verificação do guia, o suporte ao modelo estava em análise no PR #32517 do llama.cpp e no PR #7120 do Strata. Confira se esses PRs já entraram na versão instalada antes de planejar uma implantação. A receita oficial do vLLM usa oito GPUs em tensor parallel e mantém a tabela Engram na RAM do host por padrão.

## Checklist antes de baixar ou implantar

1. Compare o tamanho do formato escolhido com o espaço livre em disco e inclua o projetor de visão e espaço para cache.
2. Verifique quanta RAM e VRAM estão disponíveis. O tamanho dos pesos em disco não informa, sozinho, quanto ficará residente na memória durante a execução.
3. Confira a versão do mecanismo de inferência e o estado do suporte ao modelo.
4. Teste o contexto necessário para sua tarefa. Contextos longos podem elevar bastante o consumo de memória.
5. Leia o arquivo integral da licença se oferecer acesso ao modelo ou às saídas para terceiros.

## Prompt para avaliar o hardware

```text
Avalie se este modelo cabe no meu computador antes de eu baixar.
Modelo: [por exemplo, Hy4.1 Flash INT4 ou Q4_K_M]
Meu hardware: [RAM, VRAM, espaço livre em SSD e sistema operacional]
Responda em quatro blocos curtos:
1. Espaço total em disco em GB e GiB, incluindo o arquivo de visão.
2. O que pode ficar na VRAM ou RAM e o que precisará de SSD.
3. Gargalo provável: prefill, decode ou contexto longo.
4. Uma alternativa menor se o modelo ultrapassar meus limites.
```

## Prompt para revisar o uso da licença

```text
Meu caso de uso é [uso interno, SaaS ou API MaaS]. A receita anual estimada é [faixa] e tenho [MAU] usuários ativos por mês.
Com base na Seção 10 da Tencent Hy License 1.0:
1. Classifique o uso como interno ou MaaS.
2. Aponte quais limites podem exigir uma licença separada.
3. Liste os pontos que devo confirmar com um advogado antes do lançamento.
Não dê parecer jurídico definitivo e marque as dúvidas em aberto.
```

## Licença Tencent Hy 1.0

A Seção 10 não equivale a uma licença Apache 2.0 sem condições. A licença descreve uso interno sem licença adicional, desde que a equipe ou empresa não ofereça o modelo ou suas saídas como serviço aberto a terceiros. Para acesso remoto ou API MaaS, os trechos 10.1 e 10.2 exigem licença escrita separada quando a receita bruta global anual ultrapassa US$ 50 milhões ou o produto tem mais de 100 milhões de usuários ativos mensais.

Leia a licença completa e confirme como ela se aplica ao seu produto com assessoria jurídica. Este resumo é informativo e não substitui essa análise.

## Fontes

- [Modelo base da Tencent no Hugging Face](https://huggingface.co/tencent/Hy4.1-flash)
- [Modelo INT4 da Tencent no Hugging Face](https://huggingface.co/tencent/Hy4.1-flash-INT4)
- [Builds GGUF da AngelSlim](https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF)
- [Repositório da Tencent no GitHub](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- [Receita oficial do vLLM](https://recipes.vllm.ai/tencent/Hy4.1-flash)
- [HF Local LLM Leaderboard da OpenEvals](https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard)
- [Tencent Hy License 1.0](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)

Dados e links conferidos em 28 de dezembro de 2026. Benchmarks e velocidades variam conforme hardware, quantização, mecanismo e configuração.
