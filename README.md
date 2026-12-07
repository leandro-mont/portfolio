# Portfólio · Leandro Monteiro

Site estático de [leandro-monteiro.com](https://leandro-monteiro.com), em português (raiz) e inglês (`/en/`).

- `gen/content.py` e `gen/content_en.py`: todo o texto (fonte única).
- `gen/figs.py`: imagens dos cases e textos alternativos.
- `gen/style.css`: estilo (tema claro e escuro).
- `gen/build.py`: gera `site/` com HTML, versões em Markdown, `llms.txt`, `sitemap.xml` e `robots.txt`.

Para atualizar: edite o conteúdo, rode `python3 gen/build.py` e faça push. O cPanel do HostGator puxa o repositório e copia `site/` para `public_html` (veja `.cpanel.yml`).

## Fonte única

Este repositório é a única fonte do site e do currículo. Não edite cópias de `gen/` fora daqui.

- A cada push no `main`, o GitHub Actions gera os PDFs públicos do currículo (`gen/cv/make.py --public`) e o site (`gen/build.py`), salva o resultado num commit "Site gerado", publica no HostGator e confere no ar que o PDF publicado é o recém-gerado.
- Em pull requests o Actions só gera, para pegar erro antes do merge.
- Currículos privados (com telefone) e cover letters não vão para o repositório. Para gerá-los, rode `python3 gen/cv/make.py` com uma pasta `cartas/` na raiz do repositório contendo `telefone.txt` e `assinatura.png` (nos arquivos do projeto: crie um link `cartas -> /mnt/project-files/portfolio/cartas`). Não faça commit dessa pasta.
