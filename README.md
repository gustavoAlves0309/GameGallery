# Galeria Criativa

Galeria versionada de ideias de games, sementes criativas e micro-prototipos jogaveis.

O objetivo deste repositorio e ajudar a transformar ideias soltas em conceitos testaveis. Uma ideia pode comecar no `inbox.md`; quando ganhar forca, vira uma pasta em `games/` com uma ficha e um prototipo minimo.

## Fluxo

1. Capturar ideias soltas no `inbox.md`.
2. Usar buscas e referencias como faiscas criativas.
3. Registrar fontes leves em `docs/sources.md` ou na ficha do game.
4. Promover uma semente para `games/<slug>/`.
5. Criar ou copiar `ficha.md` e `prototype/index.html`.
6. Testar loop, visual, mood e potencial geral.
7. Avaliar, iterar, arquivar ou promover para projeto solo.

## Estrutura

```text
GaleriaCriativa/
  dashboard.html
  inbox.md
  data/
    games.json
  games/
    _template/
      ficha.md
      prototype/
        index.html
  docs/
    sources.md
    progress.md
    superpowers/
      specs/
```

## Dashboard

A dashboard usa `data/games.json`. Para ler e gravar avaliacoes em `data/evaluations.json`, use o servidor local do projeto:

```powershell
python tools/gallery_server.py
```

Depois abra:

```text
http://localhost:8000/dashboard.html
```

Se voce usar `python -m http.server 8000`, a dashboard ainda abre, mas as avaliacoes ficam apenas no navegador ate serem exportadas.

## Promovendo Uma Ideia

Crie uma nova pasta em `games/` usando um slug curto:

```text
games/meu-game/
  ficha.md
  prototype/
    index.html
```

Copie os arquivos de `games/_template/`, preencha a ficha e adapte o prototipo para testar a pergunta central do conceito.

Depois adicione o game em `data/games.json` para ele aparecer na dashboard.

## Regra De Ouro

Uma semente pode ser vaga. Um conceito promovido precisa responder:

> Esse conjunto de loop jogavel, clareza visual, feedback, ritmo e mood tem potencial para virar um game que eu quero continuar explorando?
