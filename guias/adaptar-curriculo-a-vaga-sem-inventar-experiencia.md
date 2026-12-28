# Adapte o currículo a uma vaga sem inventar experiência

Uma reescrita genérica pode elevar o nível de um idioma, acrescentar ferramentas ou transformar apoio em liderança. Compare cada requisito com o texto do currículo e mantenha uma citação literal para toda experiência que você pretende destacar.

O método usa três status: ATENDIDO, AJUSTAR e LACUNA. O exemplo é fictício e não prevê aprovação em sistemas de triagem automática (ATS) nem em entrevistas.

## Exemplo ilustrativo

Uma vaga fictícia de Analista de Operações Pleno lista oito requisitos: SQL, Power BI, Excel avançado, indicadores de SLA e KPI, apresentação para diretoria, gestão de fornecedores, inglês avançado e automação em Python.

O currículo fictício descreve consultas SQL, planilhas com Tabela Dinâmica e PROCV, painéis no Power BI, acompanhamento de fornecedores, indicadores apresentados à gerência e inglês intermediário para leitura de manuais. Não menciona automação em Python.

A comparação de exemplo chegou a quatro itens ATENDIDOS, dois AJUSTAR e duas LACUNAS. A busca apenas pelo nome exato do requisito encontrou dois de oito, pois não reconheceu algumas experiências descritas com outras palavras.

## Classifique sem aumentar o escopo

- **ATENDIDO:** o currículo comprova diretamente o requisito. Guarde o trecho literal que serve de evidência.
- **AJUSTAR:** existe experiência relacionada, mas o currículo usa outros termos. Reescreva com cuidado e mantenha o escopo original.
- **LACUNA:** não há evidência no currículo. Não sugira inserir o requisito como experiência; ele pode virar um plano de estudo.

No exemplo, “indicadores de prazo” não comprova um SLA formal, e uma apresentação para a gerência não deve virar uma apresentação para a diretoria. Inglês intermediário não pode ser elevado para avançado. A falta de automação em Python fica como lacuna.

## Prompt 1: montar a matriz de evidências

Remova dados pessoais e informações confidenciais antes de usar uma ferramenta de IA. Teste o formato com dados fictícios ou anonimizados.

```text
Compare meu currículo anonimizado com os requisitos da vaga. Não reescreva o currículo ainda.

1. Numere os requisitos como R1, R2 e assim por diante.
2. Classifique cada requisito em apenas um status:
   - ATENDIDO: comprovado no currículo;
   - AJUSTAR: há experiência real relacionada, escrita com outros termos;
   - LACUNA: não há evidência no currículo.
3. Para ATENDIDO e AJUSTAR, copie um trecho literal exato do currículo entre aspas.
4. Para LACUNA, deixe a citação vazia. Não sugira incluir esse requisito como experiência.
5. Aponte riscos de exagero, como gerência virar diretoria ou leitura virar fluência.
6. Retorne os campos: ID, requisito, status, trecho literal e observação.

VAGA:
[COLE OS REQUISITOS]

CURRÍCULO ANONIMIZADO:
[COLE O CURRÍCULO]
```

## Prompt 2: reescrever somente o que tem evidência

Use este prompt depois de revisar e aprovar a matriz:

```text
Com base apenas nos itens ATENDIDO e AJUSTAR da matriz aprovada, reescreva os tópicos da minha experiência profissional.

- Não invente ferramentas, certificações, resultados numéricos ou níveis de idioma.
- Não transforme apoio em liderança nem gerência em diretoria.
- Não mencione itens classificados como LACUNA.
- Se um número real ajudar, escreva [INSERIR DADO REAL] para eu preencher.
- Ao lado de cada tópico novo, mostre a frase original que ele substitui.
```

Leia cada alteração junto da frase original. A IA pode trocar o sentido mesmo quando a citação existe.

## Conferir citações localmente com Python

O script abaixo usa a biblioteca padrão do Python para verificar se cada citação aparece no texto do currículo, ignorando diferenças de acentos e espaços repetidos. Ele não envia os dados à internet.

```python
import re, unicodedata

def norm(txt: str) -> str:
    s = unicodedata.normalize("NFKD", txt.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", s).strip()

CURRICULO = """
2023-2026 | Analista Administrativo | Empresa Exemplo Ltda
- Montava consultas SQL semanais para conferir pedidos e atrasos.
- Criava planilhas com Tabela Dinamica e PROCV para fechamento mensal.
- Atualizava paineis de entrega no Power BI para o time de vendas.
- Acompanhava prazos de entrega e cobrava retorno de fornecedores locais.
- Resumia metas e indicadores de prazo em slide quinzenal para a gerencia.
- Nivel de ingles: intermediario (leitura de manuais).
"""

CLASSIFICACAO = [
    ("R1", "ATENDIDO", "consultas SQL semanais para conferir pedidos"),
    ("R2", "ATENDIDO", "paineis de entrega no Power BI"),
    ("R3", "ATENDIDO", "Tabela Dinamica e PROCV para fechamento mensal"),
    ("R4", "AJUSTAR",  "indicadores de prazo em slide quinzenal"),
    ("R5", "AJUSTAR",  "slide quinzenal para a gerencia"),
    ("R6", "ATENDIDO", "cobrava retorno de fornecedores locais"),
    ("R7", "LACUNA",   ""),
    ("R8", "LACUNA",   ""),
]

cv_norm = norm(CURRICULO)
erros = []
for rid, status, citacao in CLASSIFICACAO:
    if status in ("ATENDIDO", "AJUSTAR"):
        if not citacao or norm(citacao) not in cv_norm:
            erros.append((rid, status, citacao))
    elif citacao:
        erros.append((rid, status, "LACUNA nao deve ter citacao"))

assert not erros, f"Falha na auditoria: {erros}"
print("OK: 6/6 citacoes literais conferidas (0 inventadas).")
```

Salve como `auditar_vaga.py` e execute `python3 auditar_vaga.py`. O `6/6` exibido no exemplo corresponde aos seis itens ATENDIDO ou AJUSTAR dessa classificação fictícia. Se editar a lista, ajuste também a mensagem impressa.

A verificação confirma apenas que o trecho normalizado aparece no currículo. Ela não avalia se uma paráfrase exagera a experiência nem se uma pessoa recrutadora considerará a experiência equivalente. A revisão final precisa conferir o sentido e o escopo.

## Privacidade e conferência final

Antes de enviar um currículo a qualquer ferramenta, remova nome completo, documentos, endereço, telefone, e-mail, links pessoais e dados confidenciais de antigos empregadores ou clientes. Confira a política de retenção e uso de dados do provedor. A execução local evita enviar o currículo ao chat, mas não substitui uma avaliação de privacidade.

Antes de enviar a candidatura:

1. Confira cada citação no currículo original.
2. Mantenha cargos, datas, idiomas e métricas que você consegue comprovar.
3. Revise se a nova frase preserva o nível de responsabilidade.
4. Trate lacunas como temas de estudo ou experiências próximas que você possa explicar com honestidade.
5. Não conte com palavras-chave para garantir aprovação em ATS; sistemas e critérios variam entre empresas.

Referências técnicas: [Python `unicodedata`](https://docs.python.org/3/library/unicodedata.html), [Python `re`](https://docs.python.org/3/library/re.html) e [orientações da ANPD sobre dados pessoais](https://www.gov.br/anpd/pt-br).

Este guia é educativo e não substitui orientação jurídica trabalhista ou de proteção de dados.
