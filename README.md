# CIRCLE Women Association website

A static website: plain HTML, CSS and a little JavaScript. Any web host can serve it.

- Open `index.html` in a browser to view it.
- Text, figures and photo choices live in `tools/build.py`. Edit there, then run `python3 tools/build.py` to rewrite the pages. Changes made directly in the `.html` files are lost on the next run.
- Look and layout: `styles.css`. Menu and contact form: `site.js`.
- Photos: `images/`. Each has a large version and a `-s` version for phones.
- Fonts: `fonts/`, each under the SIL Open Font License.

The contact form has no server behind it. It opens the visitor's email app with the message addressed to info@circlewomen.com.

The brand headline font, Clash Grotesk, is not included. Archivo stands in until its licensed file is added.
