# NOROM | Dashboard

Guias em português com exemplos e prompts dos vídeos de IA na prática. A busca filtra por tema, subtema, título e resumo. Cada artigo abre em um endereço próprio e pode ser lido sem JavaScript.

## Atualizar o catálogo

1. Adicione o guia revisado em `guias/<slug>.md`. A primeira linha deve começar com `# `. Use listas, subtítulos, links HTTPS e blocos de código quando necessário.
2. Acrescente em `catalogo.json` o código único do vídeo, slug, tema, subtema e resumo. Preserve os endereços já publicados.
3. Execute `python3 build.py` e abra `docs/index.html` e a página do novo artigo. Envie a alteração em uma proposta de mudança para revisão.
4. No GitHub Pages, publique a partir de `main`, pasta `/docs`. Depois de integrar a mudança, confirme que o endereço do artigo abre sem login antes de colocá-lo no LinkedIn.

Para prévia local, execute `python3 -m http.server --directory docs` e abra `http://localhost:8000/`.
