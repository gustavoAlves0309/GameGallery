# Galeria Criativa De Games - Design

Data: 2026-07-04

## Objetivo

Criar uma galeria versionada de ideias de games, onde sementes criativas podem ser capturadas rapidamente, lapidadas com ajuda do Codex e promovidas para conceitos com micro-prototipos jogaveis.

O projeto deve servir tanto como arquivo criativo quanto como laboratorio pratico: cada conceito forte deve ser testado cedo em uma versao piloto minima, normalmente em HTML simples, para avaliar jogabilidade, visual, mood e potencial geral.

## Principios

- Comecar simples em Markdown, mas deixar a estrutura pronta para virar app local depois.
- Usar Git desde o inicio para manter historico da evolucao das ideias.
- Tratar cada game promovido como uma unidade propria, com ficha e prototipo.
- Permitir que sementes existam sem prototipo, mas exigir prototipo minimo quando virarem conceitos.
- Registrar fontes de inspiracao de forma leve, sem transformar busca criativa em burocracia.
- Escrever em portugues com termos de game design em ingles quando forem naturais.

## Estrutura De Pastas

```text
GaleriaCriativa/
  README.md
  inbox.md
  games/
    _template/
      ficha.md
      prototype/
        index.html
    nome-do-game/
      ficha.md
      prototype/
        index.html
  docs/
    sources.md
    progress.md
    superpowers/
      specs/
        2026-07-04-game-ideas-gallery-design.md
```

## Responsabilidades Dos Arquivos

`inbox.md` guarda sementes soltas: frases, premissas, combinacoes estranhas, referencias e ideias ainda sem compromisso.

`games/_template/` guarda o modelo base para novos conceitos promovidos.

`games/<slug>/ficha.md` guarda a ficha hibrida do game: parte criativa, parte pratica.

`games/<slug>/prototype/index.html` guarda o primeiro loop jogavel cru do conceito.

`docs/sources.md` guarda registros leves de buscas e fontes usadas como faisca criativa.

`docs/progress.md` guarda o resumo do estado do projeto entre sessoes.

## Ficha De Game

Cada `ficha.md` deve comecar com frontmatter simples para leitura futura por app:

```yaml
---
titulo: Nome do Game
status: conceito
generos: []
tags: []
plataformas: [web]
data_criacao: 2026-07-04
ultima_atualizacao: 2026-07-04
prototipo: prototype/index.html
---
```

O corpo da ficha deve ser modular. As secoes principais sao:

```md
# Nome do Game

## Pitch
Uma frase forte explicando a ideia.

## Player Fantasy
O que o jogador sente que e ou faz.

## O Que Este Prototipo Tenta Provar
A pergunta central de jogabilidade, visual e mood.

## Core Loop
1. O jogador faz...
2. O sistema responde...
3. O jogador decide...

## Mecanicas Principais
- ...

## Referencias E Faiscas
- Fonte leve, link ou anotacao.

## Avaliacao Do Prototipo
Score rapido:
- Diversao:
- Clareza:
- Potencial:
- Escopo:
- Visual / Mood:
- Vontade de continuar:

Notas:
- Funcionou:
- Nao funcionou:
- Proximo teste:

## Ideias Futuras
- ...
```

As secoes mais importantes para uma ideia promovida sao `Pitch`, `O Que Este Prototipo Tenta Provar`, `Core Loop` e `Avaliacao Do Prototipo`. Outras secoes podem ficar incompletas ate a ideia amadurecer.

## Prototipo Minimo

Cada game promovido deve comecar com `prototype/index.html`.

A regra padrao e manter o prototipo autocontido: HTML, CSS e JS no mesmo arquivo, abrindo direto no navegador, sem build, engine ou instalacao.

O template inicial deve incluir:

- tela ou canvas simples;
- loop de atualizacao com `requestAnimationFrame`;
- leitura basica de teclado e/ou mouse;
- texto discreto com objetivo e controles;
- reset rapido;
- espaco para score, timer ou estado do jogo;
- comentarios minimos indicando onde mexer no loop.

Quando o jogo crescer, o prototipo pode virar uma pasta modular:

```text
prototype/
  index.html
  style.css
  game.js
  assets/
```

Essa modularizacao deve acontecer apenas quando o arquivo unico comecar a atrapalhar.

## Criterio De Sucesso Do Prototipo

O prototipo nao precisa ter arte final nem polimento, mas precisa testar o conjunto minimo que sustenta o conceito: loop jogavel, clareza visual, feedback, ritmo e sensacao estetica basica.

Ele deve responder:

> Esse conjunto tem potencial para virar um game que eu quero continuar explorando?

## Fluxo De Trabalho

1. Capturar ideias soltas no `inbox.md`.
2. Usar busca como faisca criativa quando fizer sentido.
3. Registrar fontes de forma leve em `docs/sources.md` ou na ficha do game.
4. Promover sementes promissoras para `games/<slug>/`.
5. Criar ficha e micro-prototipo obrigatorios para ideias promovidas.
6. Avaliar o prototipo com score rapido e notas livres.
7. Decidir se a ideia sera iterada, promovida para projeto solo, arquivada ou combinada com outra.

## Status

Status sugeridos para fichas:

- `semente`
- `conceito`
- `prototipo`
- `iterando`
- `promovido`
- `arquivado`

Uma ideia em `inbox.md` pode ser considerada semente mesmo sem frontmatter. Quando entrar em `games/`, deve ter status explicito.

## Promocao Para Projeto Solo

Quando uma ideia virar um projeto separado, a pasta original em `games/<slug>/` permanece como fonte-mae do conceito. A ficha deve receber um link para o novo repositorio ou pasta, alem de um resumo do motivo da promocao.

## Fora Do Escopo Inicial

- Criar uma aplicacao visual de galeria agora.
- Usar engine pesada ou pipeline de build para os primeiros prototipos.
- Exigir arte finalizada nos prototipos.
- Fazer registro completo de todas as fontes consultadas.

## Proximo Passo

Depois desta spec ser revisada, o proximo passo e criar um plano de implementacao para montar a estrutura inicial: `README.md`, `inbox.md`, `docs/sources.md`, `docs/progress.md`, template de ficha e template de prototipo.
