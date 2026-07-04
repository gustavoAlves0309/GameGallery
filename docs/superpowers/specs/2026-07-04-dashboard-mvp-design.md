# Dashboard MVP - Design

Data: 2026-07-04

## Objetivo

Criar uma dashboard estatica para a Galeria Criativa funcionar como uma bancada de avaliacao de conceitos de games.

A dashboard deve permitir ver todos os games indexados, filtrar rapidamente, abrir prototipos, registrar notas e comentarios em rascunho, e exportar a avaliacao em Markdown para consolidacao posterior na `ficha.md`.

## Abordagem

O MVP sera composto por:

```text
dashboard.html
data/
  games.json
```

`dashboard.html` sera um app estatico em HTML, CSS e JavaScript puros.

`data/games.json` sera o indice manual dos games. No futuro, esse arquivo pode ser gerado automaticamente a partir das fichas em `games/`.

## Layout

A dashboard usara o formato de Bancada de Avaliacao:

- coluna esquerda com lista de games;
- barra superior compacta com busca, filtros e resumo;
- painel principal com detalhes do game selecionado;
- area lateral ou inferior para notas, comentarios e exportacao;
- acoes rapidas para abrir ficha e prototipo.

O foco visual e operacional: denso o bastante para uso repetido, mas com hierarquia clara para comparar ideias e decidir o que merece iteracao.

## Funcionalidades Do MVP

- Listar games presentes em `data/games.json`.
- Buscar por titulo, pitch, tags, generos e status.
- Filtrar por status.
- Filtrar por tag.
- Filtrar games `a avaliar`, isto e, sem avaliacao salva no navegador.
- Ordenar por score medio, titulo, status ou data de atualizacao.
- Exibir resumo da ficha do game selecionado.
- Abrir o prototipo em nova aba.
- Abrir a ficha Markdown quando o navegador permitir.
- Editar notas no navegador para:
  - Diversao
  - Clareza
  - Potencial
  - Escopo
  - Visual / Mood
  - Vontade de continuar
- Editar comentarios:
  - Funcionou
  - Nao funcionou
  - Proximo teste
- Salvar rascunhos automaticamente em `localStorage`.
- Exportar avaliacao em Markdown.
- Copiar o Markdown exportado para a area de transferencia quando possivel.

## Persistencia

Na primeira versao, a dashboard nao escreve direto em arquivos Markdown.

As avaliacoes ficam em `localStorage` como rascunho local. O usuario pode exportar a avaliacao em Markdown e consolidar na ficha com ajuda do Codex.

Essa escolha evita backend no MVP e preserva o repositorio como fonte da verdade versionada.

## `data/games.json`

O JSON deve guardar apenas informacoes necessarias para a dashboard:

```json
[
  {
    "id": "template",
    "titulo": "Template Prototype",
    "status": "conceito",
    "generos": ["arcade"],
    "tags": ["template", "canvas"],
    "pitch": "Loop minimo para testar movimento, coleta, risco e feedback visual.",
    "playerFantasy": "Ser uma presenca agil tentando sobreviver em uma arena instavel.",
    "prova": "Testar se mover, coletar pulsos e evitar zonas instaveis ja gera tensao basica.",
    "coreLoop": [
      "Mover pelo espaco.",
      "Coletar pulsos.",
      "Evitar zonas instaveis.",
      "Reiniciar e tentar melhorar o score."
    ],
    "prototype": "games/_template/prototype/index.html",
    "ficha": "games/_template/ficha.md",
    "ultimaAtualizacao": "2026-07-04"
  }
]
```

## Criterios De Aceite

- `dashboard.html` abre em um navegador moderno sem build.
- A lista carrega os dados de `data/games.json`.
- Busca, filtros e ordenacao funcionam sem recarregar a pagina.
- Selecionar um game atualiza o painel de detalhes.
- O botao de prototipo abre o HTML correspondente.
- Notas e comentarios persistem apos recarregar a pagina.
- A exportacao gera Markdown compativel com a secao `Avaliacao Do Prototipo` da ficha.
- A interface funciona em desktop e continua utilizavel em telas menores.

## Fora Do Escopo Inicial

- Criar games novos pela dashboard.
- Escrever diretamente em `ficha.md`.
- Escanear `games/` automaticamente.
- Criar backend local.
- Renderizar Markdown completo das fichas.
