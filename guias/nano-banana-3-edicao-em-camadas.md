# Editar imagens em camadas com Nano Banana 3

O Nano Banana 3 permite selecionar objetos, separar uma imagem em camadas e editar partes específicas mantendo o restante da composição. Também aceita instruções de cor por código HEX, gera fundos transparentes e pode produzir SVG com texto editável na API ou no Google Flow. A disponibilidade varia conforme o produto.

Fonte: [Google: Nano Banana 3 traz controle preciso para suas imagens](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) (8 de dezembro de 2026; atualizado em 9 de dezembro de 2026).

## Exemplo: ajustar um cartaz sem refazer a cena

Imagine um cartaz de cafeteria com uma caneca vermelha, uma mesa de madeira e o título com erro de acentuação "Cafe da manha". O objetivo é trocar a cor da caneca e corrigir o título, preservando o enquadramento e a luz.

1. Envie a imagem ao Nano Banana 3 no produto em que o recurso estiver disponível.
2. Peça a separação em camadas para identificar fundo, caneca e texto.
3. Edite a caneca e o título em instruções separadas. Confira cada resultado antes de continuar.
4. Se precisar usar a arte fora do editor, solicite fundo transparente para o objeto ou SVG com texto editável, quando essa opção estiver disponível.

## Prompts para copiar

### Separar os elementos

```text
Separe esta imagem em camadas editáveis: fundo, mesa, caneca e texto. Preencha com continuidade as áreas que estavam escondidas atrás dos elementos separados. Preserve o enquadramento, a iluminação e a posição de cada elemento. Não altere o conteúdo do texto.
```

### Alterar só a cor da caneca

```text
Altere somente a caneca para a cor #2F6B4F. Mantenha sua forma, posição, textura e iluminação. Preserve a mesa, o fundo e todos os demais elementos sem mudanças.
```

### Corrigir o título

```text
Troque o texto do cartaz para "Café da manhã". Preserve o estilo tipográfico, o alinhamento, o tamanho e a posição do título. Não modifique a caneca nem o restante da imagem.
```

### Exportar um recorte

```text
Isole a caneca e exporte-a com fundo transparente. Mantenha as bordas naturais e não inclua a mesa ou sombras que pertençam ao fundo.
```

## Conferência rápida

- Compare o resultado com a imagem original para verificar se os elementos não selecionados continuam iguais.
- Confira se a cor corresponde ao código HEX e se o texto está escrito corretamente.
- Abra o arquivo exportado em um visualizador que mostre transparência; um fundo quadriculado costuma indicar áreas transparentes.
- Se o editor não oferecer camadas ou SVG, tente a instrução em outro produto listado pela fonte oficial. Os recursos variam entre produtos.
