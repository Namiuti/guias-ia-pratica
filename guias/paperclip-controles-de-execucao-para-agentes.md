# Controles de execução para agentes no Paperclip

A versão v2026.1221.0 do Paperclip acrescentou limites para tentativas, uma parada de emergência com confirmação de estado e uma política para restringir credenciais cobradas por uso. Esses controles ajudam a reduzir loops de execução e gastos inesperados, desde que sejam configurados e testados antes de ativar os agentes.

A release reúne 292 commits desde a v2026.1214.0. A nota foi datada de 21 de dezembro de 2026 e publicada no GitHub em 22 de dezembro. O projeto usa licença MIT.

## Limite de tentativas

O limite de `attempted runs` conta tentativas em uma janela móvel de 24 horas, 72 horas ou sete dias, além do orçamento em dinheiro. Entram na contagem execuções manuais, agendadas e delegadas, chamadas de webhook, novas tentativas e falhas anteriores à reserva de execução (`pre-lease`).

O contador sobrevive à reinicialização do servidor. Quando o teto é atingido, o Paperclip abre um incidente de orçamento. Defina o limite com margem adequada ao fluxo e considere também tarefas que falham ou são repetidas automaticamente.

## Parada de emergência com confirmação

A opção Emergency STOP, disponível nas configurações, impede novos inícios e novas tentativas, cancela tarefas na fila ou em execução e encerra sandboxes Daytona ativos. O painel permanece disponível para mostrar o resultado.

A confirmação deve indicar que não há execuções, leases ou sandboxes ativos. Se um encerramento externo ainda estiver pendente, o painel o identifica até receber confirmação. O controle persiste após reiniciar o serviço, mas sandboxes externos podem demorar alguns instantes para responder.

## Política para credenciais cobradas por uso

A política `subscription_only` recusa conexões com chaves de API cobradas por uso durante o vínculo do agente ou a admissão de uma execução. Ela não recorre a uma alternativa paga quando a assinatura não se aplica.

A política vem desligada por padrão, com `allow_paid` como valor padrão. Para impedir esse tipo de cobrança, ative `subscription_only` manualmente nas configurações da empresa e teste os agentes antes de colocá-los em operação.

## Conectores e rede

A release adicionou conectores REST nativos para HubSpot, Figma, Dropbox e Trello, além de conectores MCP remotos para Apollo, Attio, Canva, Customer.io, Otter.ai e Kitful. Também trouxe o 21st Dev como MCP integrado e suporte ao Buffer via MCP remoto com chave.

O Slack foi separado entre uma ferramenta MCP e o Slackbot de chat. As labels passaram a aceitar tags e pares chave-valor com 16 cores. Perguntas de revisão aceitam respostas abertas e anexos de captura de tela.

Endpoints HTTP locais são permitidos em loopback e redes privadas, incluindo LAN e tailnet. Hosts públicos continuam recusados. Antes de conectar CRM, arquivos ou quadros de tarefas, revise os escopos de acesso e limite cada integração ao que o agente precisa.

A integração de voz Speko saiu do estágio experimental com uma lista de permissão de até 50 números, ativada por padrão. A documentação alerta que o Caller ID pode ser falsificado na rede telefônica; não o trate como prova de identidade.

## Prompt para planejar limites

```text
Revise meu fluxo de agentes e proponha:
1. Um teto de tentativas em 24 horas, 72 horas ou sete dias, com margem.
2. Um critério objetivo para acionar a parada de emergência.
3. Quais tarefas devem exigir assinatura fixa, sem uso de API paga.
4. Quais dados sensíveis devo remover ou mascarar.
Se faltar informação, marque como NAO_INFORMADO.
```

## Prompt para responder a um loop

```text
Meu agente disparou execuções repetidas. Monte um checklist em quatro passos para:
1. Confirmar a parada, verificando runs, leases e sandboxes.
2. Identificar o gatilho, como agendamento, webhook ou nova tentativa.
3. Separar o que foi concluído do que foi duplicado.
4. Ajustar o teto e retestar com uma única tarefa isolada.
```

## Checklist de configuração

- Ative `subscription_only` se seu fluxo não deve usar API cobrada por uso.
- Defina um teto de tentativas para 24 horas, 72 horas ou sete dias.
- Localize e teste a opção Emergency STOP antes de depender dela em uma ocorrência.
- Depois de parar um agente, confira execuções, leases e sandboxes; espere a confirmação de encerramentos externos pendentes.
- Revise permissões e dados enviados a cada conector, e não use Caller ID como única autenticação.

## Fontes oficiais

- [Release v2026.1221.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1221.0)
- [Pull request das proteções e da parada de emergência](https://github.com/paperclipai/paperclip/pull/24666)
- [Repositório oficial do Paperclip](https://github.com/paperclipai/paperclip)
- [Licença MIT](https://github.com/paperclipai/paperclip/blob/master/LICENSE)
- [Changelog do Paperclip](https://paperclip.ing/changelog/)

O pull request das proteções foi mesclado em 12 de dezembro de 2026 e incluído na release pública v2026.1221.0. A contagem de estrelas consultada em 29 de dezembro de 2026 era 125.032.
