# Persona.dex
Pokédex das personas da série Persona: 600+ personas de 5 jogos, com busca, filtros por jogo e arcano, stats e skills. Feita com Flask e JavaScript.

# Persona Dex

Uma Pokédex das personas da série Persona, inspirada na Pokédex dos Pokémon. O projeto reúne personas dos jogos Persona 1 a 5, com nome, arcano, nível e usuário, além de stats e skills quando disponíveis.

## Recursos

- Busca por nome
- Filtros por jogo e por arcano
- Cards com cor de acordo com o arcano
- Página de detalhe com stats e skills
- API JSON para consultar as personas

## Tecnologias

- Python com Flask
- HTML, CSS e JavaScript
- Dados em JSON

## Como rodar

Instale o Flask:

```bash
pip install flask
```

Depois rode o servidor:

```bash
python app.py
```

E acesse `http://127.0.0.1:5001` no navegador.

## Endpoints da API

- `GET /api/personas`: lista as personas. Aceita os filtros `?game=`, `?arcana=` e `?q=`.
- `GET /api/personas/<id>`: detalhe de uma persona.
- `GET /api/games`: lista de jogos.
- `GET /api/arcanas`: lista de arcanos.

## Estrutura

```
persona-dex/
├── app.py          # servidor Flask e API
├── data/           # personas, uma lista por arquivo JSON
└── static/
    └── index.html  # página da Pokédex
```

Para adicionar personas, crie um novo arquivo `.json` dentro de `data/` com a mesma estrutura dos existentes. O `app.py` lê todos os arquivos da pasta ao iniciar.

## Dados

As personas foram organizadas a partir de wikis da série e de bases de dados da comunidade. Os dados ainda estão incompletos: alguns arcanos não têm todas as personas, e o World não aparece em alguns jogos.

## Aviso

Este é um projeto de fã, sem fins comerciais. Persona é marca registrada da Atlus e da Sega. O repositório não distribui imagens oficiais.
