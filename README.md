# Avetik Karagulyan

Source for [avetx.github.io](https://avetx.github.io/), built with Jekyll and based on the [Dbyll theme](https://github.com/dbtek/dbyll).

## Local preview

Use the Ruby version in `.ruby-version` with Bundler installed.

```sh
bundle install
bundle exec jekyll serve
```

Open [the local preview](http://localhost:4000/). Restart the server after changing `_config.yml`. Run `bundle exec jekyll build` to generate the static site in `_site/`.

## Editing

- Edit the introduction in `index.html`. The old `home.html` address redirects to the homepage.
- Edit `_data/publications.yml` to update the bibliography. Use `preprint`, `journal`, `conference`, or `thesis` for `type` and a numeric `year`. Set `selected: true` to feature a paper on the homepage. Keep each `id` unique and stable for links.
- Supply a `doi`, `url`, or quoted `arxiv` identifier for the title link, in that order of preference. Set `pdf` to the proceedings or journal PDF when available, otherwise use OpenReview or leave it unset for the arXiv fallback. The thesis links to its ResearchGate record.
- Run `python3 _scripts/import_abstracts.py` from the repository root to store the current arXiv abstracts in the bibliography. Stored abstracts render directly in the page. Supply a verbatim `abstract` for entries without arXiv and a unique, stable `citekey` for each publication. BibTeX is generated from the same fields as the page. Store page ranges with two hyphens, and use `bibtex_name` when an author needs special formatting.
- Edit `_data/talks.yml` to update Presentations. Use quoted ISO dates (`YYYY-MM-DD` or `YYYY-MM` when only the month is known), and set `end_date` for a date range. Use `publication` to link an entry to a publication ID.
- Edit `_data/teaching.yml` to update Teaching. Add entries under `courses` or `assistantships`. For consecutive offerings, set `first_year` and use the most recent year for `year`.
- Edit `bio.html` to update the biography.
- Shared templates live in `_layouts/` and `_includes/`. Edit styles in `assets/css/style.css`.
- Update contact details and the CV path in `_config.yml`. Replace the CV in `pdf_attachments/` at the same path to preserve links.

Keep private notes outside this public repository.
