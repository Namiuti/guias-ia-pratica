# Como conferir uma mensagem suspeita antes de clicar

Uma mensagem pode parecer legítima e ainda levar a um domínio diferente do texto exibido. Em vez de pedir apenas que uma IA diga se algo é golpe, use quatro checagens, exija citações literais e confira o canal oficial por conta própria.

Os exemplos de mensagens e endereços deste guia são fictícios. Os domínios `.example` e `.example.br` são reservados para documentação.

## Antes de colar o texto em uma IA

Remova nomes, CPF, números de cartão, senhas, tokens e códigos de autenticação em duas etapas. Substitua cada dado real por `[DADO_OCULTO]`. Não envie dados privados para obter uma análise de risco.

## Quatro checagens

1. **Domínio real:** compare o endereço visível com o destino real do link. Procure subdomínios enganosos, endereços sem HTTPS e nomes iniciados por `xn--`, usados na representação ASCII de domínios internacionalizados. No computador, passe o cursor sem clicar; no celular, mantenha o dedo sobre o link para inspecionar o destino.
2. **Pressão ou ameaça:** destaque trechos que impõem prazo curto, anunciam bloqueio ou ameaçam perda, multa ou devolução.
3. **Pedido fora do canal oficial:** identifique solicitações para clicar, telefonar ou confirmar dados por um link ou número incluído na própria mensagem. Abra o aplicativo oficial ou digite o endereço conhecido separadamente.
4. **Cobrança, arquivo ou credencial:** procure taxa inesperada, Pix, boleto, QR code, anexo não solicitado ou pedido de senha, token ou código SMS.

Um sinal basta para interromper a ação e conferir pelo aplicativo oficial. Zero sinais não comprovam que a mensagem seja legítima. Golpes bem escritos podem não conter palavras óbvias.

## Exemplos fictícios de endereços

### Subdomínio enganoso

Mensagem: “Aviso urgente: sua entrega foi retida. Acesse portal.encomendas.example.br e pague taxa de R$ 18,90 via Pix em até 2 horas ou o pacote será devolvido hoje.”

O texto mostra `portal.encomendas.example.br`, mas o destino real é `http://portal.encomendas.example.br.confirme-taxa.example/pagar?id=123`.

- O domínio registrado do destino é `confirme-taxa.example`, diferente do endereço apresentado.
- O link usa HTTP, sem HTTPS.
- “urgente”, “em até 2 horas” e “devolvido hoje” pressionam o leitor.
- O texto pede acesso ao link e pagamento de taxa via Pix.

Ação: não clique; confira o pedido no aplicativo oficial da transportadora.

### Letra parecida e punycode

Mensagem fictícia completa: “Aviso urgente: agora, bloqueio imediato da sua conta. Acesse banco-seguro.example e confirme seus dados para manter o acesso.”

O texto exibe `banco-seguro.example`, mas o link real é `https://xn--bnco-seguro-yij.example/acesso`. O nome codificado contém a letra cirílica `а` (U+0430), visualmente parecida com a letra latina “a”. Ao decodificar, o domínio aparece como `bаnco-seguro.example`, com caracteres de alfabetos diferentes.

- O prefixo `xn--` indica uma forma punycode do nome internacionalizado.
- “agora”, “bloqueio” e “imediato” criam urgência.
- “confirme seus dados” pede uma ação fora do app oficial.

Ação: não clique; abra o aplicativo ou site oficial digitando o endereço por conta própria.

### Mensagem comum

“Oi, segue o resumo da reunião de terça. Quando puder, me confirma se recebeu.”

Neste texto fictício não aparecem os sinais procurados. Isso não prova a identidade do remetente nem garante segurança. Confirme por outro canal se houver dúvida.

## Prompt para analisar uma mensagem anonimizada

Se não tiver o destino real do link, informe `NAO_INFORMADO`.

```text
Atue como revisor conservador de risco de phishing.
Não declare que a mensagem é segura nem invente dados ausentes.
Analise somente o texto anonimizado abaixo e responda em quatro blocos, sempre citando literalmente o trecho analisado:
1. DOMINIO_REAL: compare o texto visível com a URL real. Aponte subdomínio enganoso, http:// sem HTTPS e prefixo xn--. Se a URL real não estiver disponível, escreva NAO_INFORMADO.
2. URGENCIA_AMEACA: cite palavras de prazo curto, bloqueio, multa ou medo.
3. CANAL_FORA_DO_PADRAO: cite pedidos para clicar, ligar ou confirmar dados fora do aplicativo oficial.
4. PAGAMENTO_OU_CRED: cite Pix, taxa, boleto, QR code, anexo, senha ou código.

Se encontrar um ou mais sinais, retorne STATUS: NAO_CLICAR_VERIFICAR_NO_APP.
Se não encontrar sinais, retorne STATUS: NAO_GARANTE_SEGURANCA e explique que isso não prova autenticidade.
Termine indicando qual canal oficial devo abrir manualmente.

TEXTO_ANONIMIZADO:
"""
[COLE AQUI SEM NOME, CPF, SENHAS OU CÓDIGOS]
"""
URL_REAL_COPIADA_SEM_CLICAR: [URL OU NAO_INFORMADO]
```

Pedir citações mostra quais trechos motivaram os alertas e reduz conclusões sem apoio no texto. A IA ainda pode interpretar mal o conteúdo; confira a mensagem e o destino original.

## Checagem local de URL com Python

Este exemplo usa `urllib.parse` para inspecionar o domínio sem enviar o endereço a um serviço externo:

```python
import re
from urllib.parse import urlparse

SUFIXOS = {"example.br", "com.br", "gov.br", "org.br", "net.br"}

def base(host):
    partes = host.lower().strip(".").split(".")
    if len(partes) >= 3 and ".".join(partes[-2:]) in SUFIXOS:
        return ".".join(partes[-3:])
    return ".".join(partes[-2:]) if len(partes) >= 2 else host.lower()

def checar(texto, visivel, url_real):
    sinais = []
    if url_real:
        url = urlparse(url_real)
        host = (url.hostname or "").lower()
        if "xn--" in host:
            try:
                decodificado = host.encode("ascii").decode("idna")
                sinais.append("PUNYCODE: " + decodificado)
            except UnicodeError:
                sinais.append("PUNYCODE_INVALIDO: " + host)
        if visivel and base(host) != base(visivel):
            sinais.append(f"DOMINIO: {base(visivel)} != {base(host)}")
        if url.scheme == "http":
            sinais.append("SEM_HTTPS")
    if re.search(r"urgente|bloqueio|2 horas|hoje|agora", texto, re.I):
        sinais.append("URGENCIA")
    if re.search(r"pix|taxa|boleto|senha|token|código", texto, re.I):
        sinais.append("PAGAMENTO_OU_CRED")
    status = "NAO_CLICAR_VERIFICAR_NO_APP" if sinais else "NAO_GARANTE_SEGURANCA"
    return status, sinais
```

A lista `SUFIXOS` é didática. Em produção, use a Public Suffix List, por exemplo por meio de `tldextract`, para calcular o domínio registrável em diferentes terminações. Links encurtados escondem o destino até serem expandidos por um serviço confiável; não os abra no navegador para descobrir para onde levam. O exemplo não analisa texto dentro de imagens ou QR codes e não substitui antivírus. Revise manualmente o resultado, inclusive rodapés e observações que o OCR possa perder.

## Se você já clicou ou pagou

- Interrompa o contato e bloqueie o remetente.
- Troque as senhas das contas afetadas e encerre sessões abertas em aparelhos desconhecidos.
- Ative autenticação em duas etapas no e-mail, banco e redes sociais.
- Se fez um Pix ou leu um QR code suspeito, contate o banco imediatamente e solicite análise pelo Mecanismo Especial de Devolução (MED). A devolução depende da análise da instituição e da existência de saldo disponível; não é garantida.
- Se os dados do cartão foram expostos, conteste compras indevidas e peça bloqueio ou substituição pelo aplicativo oficial do emissor.

## Fontes oficiais

- [CERT.br: Fascículo Golpes](https://cartilha.cert.br/fasciculos/golpes/fasciculo-golpes.pdf)
- [CERT.br: Evite Fraudes](https://cartilha.cert.br/fasciculos/golpes-evite-fraudes/fasciculo-golpes-evite-fraudes.pdf)
- [CERT.br: O que fazer em golpes](https://cartilha.cert.br/fasciculos/golpes-o-que-fazer/fasciculo-golpes-o-que-fazer.pdf)
- [CERT.br: Fascículo IA](https://cartilha.cert.br/fasciculos/ia/fasciculo-ia.pdf)
- [Banco Central: Pix](https://www.bcb.gov.br/meiosdepagamento/pix)
- [ANPD: Proteção de dados](https://www.gov.br/anpd/pt-br)
- [Python: urllib.parse](https://docs.python.org/3/library/urllib.parse.html)
- [RFC 2606: nomes de domínio reservados](https://www.rfc-editor.org/rfc/rfc2606)

Material educativo. Nenhum prompt ou script garante proteção contra fraude. Em caso de dúvida sobre dinheiro ou dados, confirme pelo aplicativo oficial ou por um telefone obtido no site oficial digitado por você.
