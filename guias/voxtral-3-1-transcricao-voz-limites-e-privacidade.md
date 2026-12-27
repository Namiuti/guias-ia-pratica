# Voxtral 3.1: transcrição, voz, limites e privacidade

A família Voxtral 3.1 entrou em Public Preview na API e no AI Studio da Mistral em 21 de dezembro de 2026. Ela reúne modelos para transcrição de áudio, transcrição em tempo real e geração de voz. Nesta versão, o serviço é hospedado pela Mistral; não há pesos abertos para baixar e executar no próprio computador.

Os preços abaixo são os valores publicados pela Mistral na data de consulta. Podem mudar; confira as páginas oficiais antes de estimar custos.

## Quatro modelos e seus preços

- **Mini Transcribe 3.1** (`voxtral-mini-transcribe-3-1`): transcrição não em tempo real e diarização em 54 idiomas. Custa US$ 0,0035 por minuto, ou US$ 0,21 por hora de áudio.
- **Small Transcribe 3.1** (`voxtral-small-transcribe-3-1`): transcrição não em tempo real e diarização em 54 idiomas, com foco em maior precisão. Custa US$ 0,004 por minuto, ou US$ 0,24 por hora.
- **Mini Transcribe Realtime 3.1** (`voxtral-mini-transcribe-realtime-3-1`): transcrição em streaming, com latência anunciada abaixo de 500 ms, em 46 idiomas e dialetos. Custa US$ 0,008 por minuto, ou US$ 0,48 por hora.
- **Mini TTS 3.1** (`voxtral-mini-tts-3-1`): gera fala a partir de texto em 39 idiomas, com mais de 50 dialetos e 43 vozes predefinidas. Custa US$ 13 por milhão de caracteres.

A versão 3.1 acrescenta opções de idiomas candidatos para áudio multilíngue, referências de falantes para diarização, arquivos longos e comandos de flush no streaming. Para fala sintetizada, inclui tags de pausa, controle de expressividade e clonagem de voz. Os recursos disponíveis variam por modelo.

A documentação lista português entre os idiomas suportados, mas não diferencia português brasileiro de português europeu nas vozes predefinidas. Teste a pronúncia antes de usar a voz em produção.

## Transcrever e separar falantes

Para habilitar a diarização na transcrição, envie `diarize=true` com `timestamp_granularities=segment`. A documentação informa que a diarização exige os carimbos de tempo por segmento.

Exemplo em cURL, com arquivo de demonstração e uma variável de ambiente para a chave:

```bash
curl https://api.mistral.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -F model=voxtral-mini-transcribe-3-1 \
  -F file=@reuniao.mp3 \
  -F language=pt \
  -F diarize=true \
  -F timestamp_granularities=segment
```

Exemplo em Python com o SDK Mistral:

```python
import os
from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

with open("reuniao.mp3", "rb") as audio:
    res = client.audio.transcriptions.complete(
        model="voxtral-mini-transcribe-3-1",
        file={"file_name": "reuniao.mp3", "content": audio},
        language="pt",
        diarize=True,
        timestamp_granularities=["segment"],
    )

for seg in res.segments:
    print(f"[{seg.start:.1f}s] {seg.speaker_id}: {seg.text}")
```

É possível enviar referências de voz para mapear rótulos de falantes a participantes. A documentação descreve até oito clipes de referência, com duração de três a quinze segundos cada. Obtenha autorização antes de enviar ou identificar a voz de alguém.

Os exemplos acima adaptam os exemplos da documentação ao ID de modelo 3.1. Eles servem como referência e não foram executados contra uma conta paga.

## Dois prompts para revisar uma reunião

Use os prompts com uma transcrição diarizada. Confira nomes, decisões e atribuições no áudio antes de compartilhar a ata.

### 1. Separar decisões e pendências

```text
Leia a transcrição abaixo, que contém rótulos de falantes e horários.
Organize a resposta em três partes:
1. DECIDIDO: decisões com horário e uma citação literal curta;
2. TAREFA: ação, responsável pelo speaker_id ou SEM DONO, e prazo ou SEM PRAZO;
3. EM ABERTO: dúvidas que não foram resolvidas.
Não invente nomes, datas ou decisões. Marque trechos que pareçam erro de transcrição como [VERIFICAR ÁUDIO].
```

### 2. Conferir nomes e termos técnicos

```text
Revise a transcrição diarizada e liste:
- siglas, nomes próprios e termos técnicos que possam ter sido transcritos incorretamente, com grafia sugerida e horário;
- trechos com troca rápida ou possível sobreposição de falantes;
- até dez termos para incluir em context_bias na próxima gravação.
Aponte exatamente o que precisa ser corrigido. Não reescreva o conteúdo sem indicar a mudança.
```

## Qual modelo escolher

- Para volume alto, áudio limpo e custo menor, avalie o Mini Transcribe: US$ 0,21 por hora de áudio.
- Para áudio com várias vozes, sotaques ou ruído, compare o Small Transcribe: US$ 0,24 por hora. A diferença publicada é US$ 0,03 por hora; o resultado ainda depende do áudio.
- Para legendas ou respostas em tempo real, o Realtime custa US$ 0,48 por hora.
- Para narração com pausas marcadas, o Mini TTS custa US$ 13 por milhão de caracteres.

Esses valores são preços de API em dólares. Não incluem outros custos, impostos ou conversões de moeda.

## Limites e cuidados

- A API aceita arquivos de áudio de até 2 GB; o AI Studio aceita até 1 GB.
- A configuração `languages` recebe de dois a cinco idiomas candidatos e não pode ser enviada junto com `language`.
- A janela de contexto informada é de 65.536 tokens para áudio e `context_bias` combinados.
- A diarização requer carimbos de tempo por segmento. A documentação não aceita `timestamp_granularities=word` nesse fluxo.
- Referências de falantes podem ajudar a identificar quem falou, mas confirme os rótulos. Não trate a diarização como prova de identidade.
- Informe as pessoas antes de gravar e enviar suas vozes para uma API externa. Evite enviar reuniões com dados sensíveis, senhas ou informações protegidas por sigilo sem autorização e revisão das políticas aplicáveis.
- Não clone a voz de outra pessoa sem autorização expressa e documentada.

## Fontes oficiais

- [Lançamento da família Voxtral 3.1](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family)
- [Idiomas suportados](https://docs.mistral.ai/studio/audio/specs-and-limits/languages)
- [Limites e erros](https://docs.mistral.ai/studio/audio/specs-and-limits/limits)
- [Diarização de falantes](https://docs.mistral.ai/studio/audio/speech-to-text/diarize-speakers)
- [Clonagem de voz](https://docs.mistral.ai/studio/audio/text-to-speech/voice-cloning)

Este guia resume informações técnicas e preços publicados pela Mistral. Verifique a documentação atual antes de usar os exemplos ou estimar custos. O conteúdo não substitui avaliação de privacidade, consentimento ou conformidade com a LGPD.
