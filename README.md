# Leitor de Capítulos

Leitor de capítulos em Markdown (romances chineses), com tradução para o português pelo Google Tradutor, pensado para celular.

## Como adicionar capítulos

1. Coloque os arquivos `.md` na pasta `capitulos/`, ou o `.zip` exportado do Notion (sem descompactar).
   - Pelo site do GitHub: abra a pasta `capitulos` → **Add file → Upload files** → arraste os arquivos → **Commit changes**.
2. Espere cerca de 1 minuto. O GitHub Actions publica o site com o índice atualizado (acompanhe na aba **Actions**).
3. Abra o leitor. Os capítulos novos são baixados sozinhos e ficam na ordem pelo número do título.
   No app, **Aa → Atualizar da pasta de capítulos** força uma nova verificação.

## Publicar pela primeira vez (GitHub Pages)

1. Crie o repositório e envie todos estes arquivos, incluindo as pastas `.github/` e `tools/`.
2. Em **Settings → Pages → Build and deployment → Source**, escolha **GitHub Actions**.
3. A cada envio, o workflow `Publicar leitor` gera o site. O endereço aparece em Settings → Pages.

## Exportar do Notion

Na página que contém os capítulos como subpáginas: **••• → Export → Markdown & CSV**, ligue **Include subpages**, e clique em **Export**.
A página "mãe" (o índice) é ignorada automaticamente, porque não tem número de capítulo.

## Observações

- Num repositório público com GitHub Pages, os arquivos da pasta `capitulos/` ficam acessíveis publicamente pelo endereço do site.
- Capítulos abertos manualmente pelo botão "Abrir" ficam só no aparelho onde foram abertos.
