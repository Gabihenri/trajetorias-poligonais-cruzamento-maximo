# Publicações com Quarto

Esta pasta é um projeto Quarto independente do restante do repositório de pesquisa.

## Requisitos

- Quarto instalado: https://quarto.org/docs/get-started/
- Para a primeira visualização, basta o formato HTML.

## Comandos

A partir da raiz do repositório:

```bash
quarto render publicacoes
quarto preview publicacoes
```

A saída HTML é gerada em `publicacoes/_site/`.

## Fluxo editorial

1. Desenvolver o manuscrito em arquivos `.qmd`.
2. Manter provas, verificadores, dados e auditorias nos diretórios técnicos existentes.
3. Vincular no manuscrito os arquivos técnicos que sustentam cada resultado.
4. Renderizar e revisar o HTML.
5. Preparar a versão PDF e os metadados bibliográficos após definição de autoria, referências e destino editorial.
6. Publicar somente após revisão e autorização explícita.

A publicação automática e a configuração de GitHub Pages ainda não foram ativadas.
