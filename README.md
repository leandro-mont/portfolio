# Portfólio · Leandro Monteiro

Site estático de [leandro-monteiro.com](https://leandro-monteiro.com), em português (raiz) e inglês (`/en/`).

- `gen/content.py` e `gen/content_en.py`: todo o texto (fonte única).
- `gen/figs.py`: imagens dos cases e textos alternativos.
- `gen/style.css`: estilo (tema claro e escuro).
- `gen/build.py`: gera `site/` com HTML, versões em Markdown, `llms.txt`, `sitemap.xml` e `robots.txt`.

Para atualizar: edite o conteúdo, rode `python3 gen/build.py` e faça push. O cPanel do HostGator puxa o repositório e copia `site/` para `public_html` (veja `.cpanel.yml`).
