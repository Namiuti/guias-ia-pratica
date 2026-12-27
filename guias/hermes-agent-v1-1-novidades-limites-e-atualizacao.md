# Hermes Agent v1.1: novidades, limites e atualização

A Nous Research publicou o Hermes Agent v1.1.0 em 23 de dezembro de 2026 e a correção v1.1.1 no dia seguinte. O projeto usa a licença MIT. A versão 1.1.0 trouxe geração de vídeo, melhorias no uso do computador, conversa por voz, compactação de conversas longas e uma versão beta do SDK Python para plugins.

Este guia resume o que foi anunciado, quais recursos dependem de serviços ou credenciais e o que muda para quem usa o Hermes Mobile.

## Novidades da versão 1.1.0

### Geração e edição de vídeo

O Hermes pode criar vídeos a partir de fotos de pessoas, produtos ou lugares. O fluxo também aceita referências de áudio e vídeo, quadro inicial e final, movimentos de câmera e storyboards de até seis cenas. Há opções para gerar avatares falantes e editar clipes existentes.

A Nous lista 49 modelos FAL nesta versão, ante 21 na anterior. Para ativar a ferramenta, use `hermes tools` e escolha Video Generation. O recurso exige uma assinatura paga da Nous ou uma chave própria `FAL_KEY`. Os tipos de entrada disponíveis dependem do modelo selecionado.

### Uso do computador em menos etapas

O Hermes pode planejar sequências de cliques e teclas, conferir controles e aguardar telas lentas sem voltar ao modelo antes de cada ação.

A Nous relata um teste pequeno e pareado em Linux: uma tarefa de desenho manual caiu de 337 para 132 segundos. Três tarefas de escritório terminaram 17% mais rápido, com 19% menos custo estimado de API. Esses resultados vêm de um teste da própria equipe e podem variar conforme a tarefa, o modelo e a tela.

### Conversa por voz

A versão 1.1.0 adicionou suporte a GPT-Live, Grok Voice, Gemini Live e ElevenLabs Realtime. A Nous informa que as primeiras palavras chegam entre 1,2 e 2,2 segundos após a pessoa parar de falar, ante 8,8 a 12,5 segundos antes.

A disponibilidade depende do provedor e pode exigir login, assinatura ou créditos. Confira as condições atuais do serviço escolhido.

### Compactação e SDK de plugins

Conversas longas passam por compactação em segundo plano. A Nous informa uma queda de 10 a 40 segundos para cerca de 0,1 segundo quando o resumo fica pronto.

A versão beta do SDK Python inclui o pacote `hermes_sdk` para criar ferramentas e plugins. O `TestHost` permite executar testes offline. Como a interface ainda é beta, confira a documentação correspondente à versão instalada antes de desenvolver um plugin.

## Correção importante na versão 1.1.1

A versão 1.1.0 do gateway acrescentou um identificador de login às respostas de autenticação e renovação. Os aplicativos móveis já publicados não conseguiam ler esse campo: no Android o login falhava, e no iOS o aplicativo travava depois que o primeiro token de acesso expirava.

A correção está na versão 1.1.1 do gateway. Segundo a Nous, os aplicativos móveis instalados voltam a funcionar sem atualização pela loja. O Desktop 1.1.0 continua compatível.

Há um caso de borda em conexões gateway a gateway autenticadas antes da correção, quando um proxy troca o cabeçalho `User-Agent`. Se o Desktop pedir login novamente, faça a autenticação outra vez nessa conexão.

### Checklist antes de atualizar

1. Confira a versão atual do gateway.
2. Faça backup dos perfis, tokens e configurações.
3. Atualize para a versão 1.1.1 pelo método usado na instalação.
4. Teste o login no celular. Ative a geração de vídeo somente se tiver a assinatura necessária ou sua própria chave FAL.

Nunca cole chaves de API em chats públicos ou prompts compartilhados. Use o armazenamento de segredos previsto pelo seu ambiente.

## Prompts para avaliar e testar

Adapte os campos entre colchetes antes de usar os exemplos.

### 1. Avaliar uma atualização

```text
Compare meu cenário atual com o Hermes Agent v1.1.1.
Meu uso: [tarefas]. Ambiente: [computador local, VPS ou nuvem]. Uso o aplicativo móvel? [sim/não]. Quero geração de vídeo? [sim/não; tenho uma assinatura compatível ou uma chave FAL própria].
Responda com ganhos descritos nas notas oficiais, custos e riscos, e um checklist antes da migração. Não acrescente recursos que não estejam nas notas das versões 1.1.0 e 1.1.1.
```

### 2. Planejar um vídeo com referências

```text
Monte um storyboard de [quatro a seis] cenas curtas para um vídeo sobre [tema].
Referências disponíveis: [pessoa, produto, lugar, imagem ou áudio].
Para cada cena, descreva duração, movimento de câmera, quadro inicial e quadro final. Antes de qualquer geração, liste o modelo e os créditos ou custos que preciso confirmar.
```

### 3. Esboçar um plugin Python

```text
Esboce um plugin mínimo usando o SDK Python do Hermes Agent para [ação].
Separe a declaração da ferramenta, a validação dos argumentos, o comportamento seguro quando faltar configuração e um teste offline com TestHost.
Não invente detalhes da API. Marque como A CONFIRMAR qualquer ponto que não esteja claro na documentação da versão instalada.
```

Teste plugins em um perfil descartável e com dados sem importância. A documentação alerta que validar um pacote não garante que provedores externos estejam disponíveis nem que a ferramenta funcione em produção.

## Fontes oficiais

- [Hermes Agent v1.1.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)
- [Hermes Agent v1.1.1](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.1)
- [Guia do SDK Python para plugins](https://hermesagent.com/docs/developer-guide/plugins/sdk-guide)
- [Licença MIT do projeto](https://raw.githubusercontent.com/NousResearch/hermes-agent/main/LICENSE)
