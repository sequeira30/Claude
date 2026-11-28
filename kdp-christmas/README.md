# Little Christmas Tales / Pequenos Contos de Natal

5 livros ilustrados de Natal (3–8 anos) em inglês e português, prontos para o Amazon KDP.

| # | English | Português |
|---|---|---|
| 1 | The Littlest Snowflake | A Floquinha de Neve |
| 2 | The Star Who Couldn't Shine | A Estrela Que Não Conseguia Brilhar |
| 3 | Bruno Bear's Christmas Lantern | A Lanterna de Natal do Urso Bruno |
| 4 | Mia Mouse's Big Christmas Bake | A Grande Fornada de Natal da Ratinha Mia |
| 5 | The Night the Elves Overslept | A Noite em que os Duendes Adormeceram |

## Ficheiros (`output/en`, `output/pt`)
- `*_interior.pdf`: 28 páginas, 8.5x8.5" com bleed, fontes incorporadas
- `*_cover-paperback.pdf`: capa completa (contracapa + lombada + frente) com a zona do código de barras livre
- `*_cover-ebook.jpg`: capa do eBook, 2567x2567 px

Cada livro tem: "Este livro pertence a", página de título, direitos de autor e dedicatória, 22 páginas de história, "Fim" com perguntas para conversar, uma página para colorir e uma página com a coleção.

Títulos, descrições, palavras-chave, categorias e o passo a passo estão em **[KDP-LISTINGS.md](KDP-LISTINGS.md)**.

## Gerar de novo
```bash
cd src && python3 build.py                     # todos
AUTHOR="Pseudónimo" python3 build.py            # outro nome de autor
python3 build.py 03                             # só o livro 3
```
Requer `reportlab` e `pdftoppm` (poppler). O texto e as cenas estão em `src/stories.py` e as ilustrações vetoriais em `src/engine.py`.

Fontes: Andika (SIL) e Sniglet, ambas com licença SIL Open Font License, que permite uso comercial (ver `fonts/OFL-*.txt`).
