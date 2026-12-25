# Gerar áudio com texto no ChatGPT e no Codex

A geração de som por texto permite criar efeitos, ambientes, música instrumental e voz roteirizada. O guia reúne formas de pedir áudio e os limites descritos pela OpenAI em dezembro de 2026. Confira a disponibilidade atual na sua conta antes de planejar um fluxo de trabalho.

## O que pode ser gerado

- Efeitos, como passos, portas, trovões e transições.
- Ambientes contínuos, como chuva ou vento.
- Música instrumental, sem canto.
- Voz sintética lendo um roteiro fornecido por você.

Segundo a documentação consultada, o recurso estava disponível no ChatGPT pago, no modo Work com raciocínio mais alto, e no Codex em planos pagos. O modo Instant e a API não estavam disponíveis para geração de áudio. A sincronização com vídeo pode alinhar som a cortes; o anúncio destaca o modelo GPT-6.3 Astra para essa tarefa. Planos, acesso e limites podem mudar.

## Exemplo: chuva e trovão

Descreva o som e quando cada camada deve entrar. Comece com um pedido curto e ajuste depois:

```text
Adicione chuva baixa durante toda a cena. Quando o céu clarear, inclua um trovão.
```

Para ajustar o resultado:

```text
Deixe a chuva mais baixa e faça o trovão entrar dois segundos depois.
```

## Três prompts para testar

### 1. Ambiente com marcação de tempo

```text
Crie som ambiente de chuva leve ao longo de toda a cena. No instante em que o céu clarear, toque um trovão. Mantenha os sons discretos e separados da fala.
```

### 2. Trilha instrumental

```text
Crie uma trilha instrumental suave de sintetizador com clima dos anos 1980, sem vocal, com 30 segundos. Faça uma entrada gradual no início e inclua transições discretas aos 10 e 20 segundos. Deixe espaço para uma narração por cima.
```

### 3. Voz roteirizada

```text
Leia o roteiro abaixo com voz sintética natural e ritmo claro. Não acrescente palavras, nomes ou frases. Preserve números e pontuação; se algum trecho estiver ambíguo, sinalize-o.

[COLE O ROTEIRO]
```

Reproduza a versão mais recente com o volume ligado. Em contas corporativas, o administrador pode precisar liberar o recurso.

## Limites e marca d’água

A ferramenta cria áudio do zero. Ela não clona vozes, não gera canções cantadas, não imita artistas específicos e não edita uma gravação enviada. Para limpeza de ruído, use um editor de áudio dedicado. O uso também está sujeito a limites e a geração via API não estava disponível na documentação consultada.

Os clipes recebem uma marca d’água imperceptível SynthID, da Google DeepMind. A documentação alerta que a detecção pode ser mais difícil em trechos curtos ou misturados a outros sons.

Há classificadores de entrada e saída para bloquear conteúdo abusivo, entonação sexualizada e efeitos gráficos violentos. As taxas publicadas vieram de avaliação sintética e podem não representar todos os usos reais.

## Antes de publicar

- Confirme se o projeto aceita áudio sintético e quais requisitos de licença ou atribuição se aplicam.
- Revise o roteiro e escute a fala para detectar palavras distorcidas.
- Descreva instrumentos, clima e marcações de tempo; não peça música de um artista específico.
- Confira o modo de raciocínio exigido antes de investigar uma falha.

## Fontes

- [OpenAI Sound System Card](https://deploymentsafety.openai.com/sound)
- [ChatGPT Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- [OpenAI Help Center: geração de som no ChatGPT e Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex)
- [Discussão na comunidade de desenvolvedores da OpenAI](https://community.openai.com/t/sound-generation-in-chatgpt-and-codex/1447015)
