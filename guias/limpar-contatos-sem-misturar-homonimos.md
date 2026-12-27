# Limpe uma lista de contatos sem misturar homônimos

Uma planilha pode ter cadastros repetidos com acentos, espaços ou formatos de telefone diferentes. Apagar linhas só porque o nome parece igual pode remover o histórico de pessoas distintas.

Este método usa três travas: normalizar campos para comparação, mesclar apenas quando telefone ou e-mail normalizado coincide e manter os IDs de origem para rastrear cada decisão. O exemplo abaixo usa dados fictícios.

## O que o exemplo mostra

Em uma lista fictícia de dez cadastros, os resultados simulados foram:

- Comparar somente o texto exato deixou dez linhas e não encontrou as duplicatas com diferenças de formato.
- Apagar apenas por nome normalizado deixou seis linhas e apagou um dos dois registros de Ana Paula Costa, que tinham DDDs diferentes.
- Usar as três travas gerou sete linhas: três pares foram agrupados e os dois cadastros com o mesmo nome ficaram separados para revisão.

Esse resultado vale para o conjunto fictício. Não prova que toda coincidência de telefone ou e-mail represente a mesma pessoa.

## As três travas

1. Normalize os campos usados na comparação. Para nomes, retire acentos, reduza espaços repetidos e converta para minúsculas. Para telefones, remova caracteres que não sejam dígitos e aplique a regra de DDI apenas aos comprimentos previstos. Para e-mails, retire espaços externos e converta para minúsculas.
2. Marque para mesclar quando o telefone normalizado ou o e-mail normalizado coincidir e não estiver vazio. Nome igual, sozinho, nunca autoriza uma fusão automática.
3. Mantenha todos os IDs de origem na saída. Revise casos com o mesmo nome e identificadores diferentes, além de números ou e-mails que possam ser compartilhados.

No exemplo, C03 e C04 têm o mesmo nome, mas DDDs diferentes. Eles continuam separados para revisão. Já C01 e C02 têm telefone equivalente após normalização e são agrupados, com os IDs `C01,C02` preservados.

## Prompt 1: organizar a saída sem perder rastreabilidade

Teste primeiro com dados fictícios ou anonimizados. O cabeçalho abaixo corresponde às colunas que o script desta página gera: `tel_norm` e sem a coluna `motivo`.

```text
Audite esta tabela CSV sem apagar nenhuma linha silenciosamente.

1. Crie chaves apenas para comparação:
   - nome_norm: minúsculas, sem acentos e sem espaços extras;
   - tel_norm: apenas dígitos; se tiver 10 ou 11 dígitos, prefixe 55;
   - email_norm: minúsculas e sem espaços externos.
2. Agrupe como MESCLAR somente se tel_norm ou email_norm coincidir e não estiver vazio.
3. Se nome_norm coincidir, mas tel_norm e email_norm forem diferentes, não mescle. Mantenha as linhas e marque REVISAR.
4. Preserve o campo mais completo do grupo e todos os IDs originais em ids_origem.
5. Devolva CSV separado por ponto e vírgula com as colunas:
   status;nome;tel_norm;email_norm;ids_origem
6. Informe quantas linhas entraram e saíram, quantas foram agrupadas e quantas ficaram em REVISAR.

Não invente nem complete campos vazios. Não descarte IDs originais.
```

O prompt não substitui a execução do script nem a conferência dos resultados. Planilhas em português costumam aceitar ponto e vírgula como separador CSV; confirme a importação antes de substituir qualquer arquivo.

## Prompt 2: revisar casos de risco

```text
Analise as linhas com status REVISAR e todos os grupos MESCLAR.
Aponte possíveis homônimos, mudanças de telefone ou e-mail e identificadores compartilhados por família ou empresa.
Para cada caso que precise de confirmação, sugira uma pergunta curta. Não decida uma fusão quando os dados não forem suficientes.
```

Revise especialmente qualquer grupo em que nomes diferentes compartilhem telefone ou e-mail. Um número de recepção, telefone fixo ou e-mail coletivo pode pertencer a mais de uma pessoa.

## Script Python local

Para dados reais, prefira executar o processamento localmente em vez de enviar uma lista identificável para um chat. O script usa apenas a biblioteca padrão do Python e lê `contatos.csv`, com as colunas `id;nome;telefone;email`. Ele cria `contatos_limpo.csv`.

```python
import csv, re, unicodedata
from collections import defaultdict

def norm_nome(t):
    s = unicodedata.normalize("NFKD", t or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip().lower()

def norm_tel(t):
    d = re.sub(r"\D", "", t or "")
    if not d: return ""
    if d.startswith("55") and len(d) in (12, 13): return d
    return ("55" + d) if len(d) in (10, 11) else d

def norm_email(t):
    return (t or "").strip().lower()

with open("contatos.csv", encoding="utf-8") as f:
    linhas = list(csv.DictReader(f, delimiter=";"))

pai = list(range(len(linhas)))
def find(x):
    while pai[x] != x:
        pai[x] = pai[pai[x]]; x = pai[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: pai[rb] = ra

tels, emails = {}, {}
for i, r in enumerate(linhas):
    kt, ke = norm_tel(r.get("telefone")), norm_email(r.get("email"))
    if kt:
        if kt in tels: union(tels[kt], i)
        else: tels[kt] = i
    if ke:
        if ke in emails: union(emails[ke], i)
        else: emails[ke] = i

grupos = defaultdict(list)
for i, r in enumerate(linhas): grupos[find(i)].append(r)

por_nome = defaultdict(set)
for g, ms in grupos.items():
    for m in ms: por_nome[norm_nome(m.get("nome"))].add(g)

with open("contatos_limpo.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["status", "nome", "tel_norm", "email_norm", "ids_origem"])
    for g, ms in grupos.items():
        nn = norm_nome(ms[0].get("nome"))
        st = "REVISAR" if len(por_nome[nn]) > 1 else ("MESCLAR" if len(ms) > 1 else "MANTER")
        nome = re.sub(r"\s+", " ", ms[0]["nome"]).strip()
        tel = next((norm_tel(m.get("telefone")) for m in ms if norm_tel(m.get("telefone"))), "")
        em = next((norm_email(m.get("email")) for m in ms if norm_email(m.get("email"))), "")
        ids = ",".join(m["id"] for m in ms)
        w.writerow([st, nome, tel, em, ids])
```

Para executar:

1. Salve a lista como `contatos.csv`, em UTF-8, separada por ponto e vírgula e com as colunas `id;nome;telefone;email`.
2. Salve o código como `limpar_contatos.py` na mesma pasta e execute `python3 limpar_contatos.py`.
3. Guarde uma cópia do original. Confira `contatos_limpo.csv` antes de importar ou substituir qualquer cadastro.

### Limites do script

O código classifica homônimos comparando o nome normalizado do primeiro registro de cada grupo. Ele pode não sinalizar todos os conflitos de nomes dentro de um grupo já unido por telefone ou e-mail. Além disso, contatos podem compartilhar identificadores. Revise todos os grupos `MESCLAR`, principalmente quando houver nomes diferentes, antes de aplicar mudanças na base.

A regra de telefone não tenta corrigir todos os números antigos sem o nono dígito, nem interpretar números internacionais fora dos comprimentos descritos. Uma pessoa que trocou telefone e e-mail pode aparecer como `REVISAR` ou `MANTER`. Esses casos precisam de confirmação humana.

## Privacidade e referências

Nomes, telefones e e-mails de clientes são dados pessoais. Avalie a política de retenção e uso de dados do provedor antes de enviar uma base a um serviço online. O script local reduz esse envio, mas não determina por si só se um tratamento atende à LGPD. Valide as regras com a pessoa responsável pela privacidade da sua organização.

- [Lei Geral de Proteção de Dados Pessoais e orientações da ANPD](https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados)
- [Python: unicodedata](https://docs.python.org/3/library/unicodedata.html)
- [Python: re](https://docs.python.org/3/library/re.html)
- [Python: csv](https://docs.python.org/3/library/csv.html)
