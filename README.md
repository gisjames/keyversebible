# Bible Key Verse Quarto Project — Version 3.2

A book-first Quarto publishing project generated from the Excel workbook in `data/bible_key_verses.xlsx`.

## Outputs

The project is configured to produce:

- HTML book/website
- Print-oriented PDF
- EPUB ebook

## First-time setup

From PowerShell in the extracted project directory:

```powershell
python -m pip install -r requirements.txt
```

For PDF output, install TinyTeX once:

```powershell
quarto install tinytex
```

## Build

Generate the 66 book pages and validate all 1,189 chapter records:

```powershell
python scripts/build.py --generate-only
```

Render all configured formats:

```powershell
quarto render
```

Or run generation and rendering together:

```powershell
python scripts/build.py
```

Render a single format:

```powershell
python scripts/build.py --format html
python scripts/build.py --format pdf
python scripts/build.py --format epub
```

Generated output is written to `output/`.

## Editing workflow

1. Edit `data/bible_key_verses.xlsx`.
2. Save the workbook.
3. Run `python scripts/build.py --generate-only`.
4. Review the validation report.
5. Run `quarto render`.

Do not manually edit files under `content/books/`; the generator replaces them during each build.

## Important Quarto convention

The root-level `index.qmd` is required as the book home page and must remain the first item under `book: chapters:` in `_quarto.yml`.

## New in Version 3.2

- Full KJV selected verse in HTML, PDF and EPUB, rather than just its short identifier.
- HTML: tap the KJV surrounding verses disclosure to see the adjacent verses; tap the WEB disclosure to read the alternate translation and its own surrounding verses. No JavaScript, API or connection is required to display scripture once the site is rendered.
- Context crosses chapter boundaries within a book, but not book boundaries. Missing verse text is honestly labeled; the workbook's Acts 8:37 selection has no text in the supplied WEB edition, so KJV remains available.
- All original editorial fields and the workbook are preserved. Local scripture data is in `data/scripture/`; see its SOURCES.md for edition and checksums.
- The generated validation report checks both translations and warns of missing WEB key text. KJV missing key text stops the build.
- This project needs Quarto for actual book rendering; no R or scripture API is required.

### Verification

Run `python scripts/test_scripture.py` after generation to check all selected references, context boundaries and editorial field preservation. The delivered ZIP passed these tests and workbook SHA-256 comparison against v3.1. The original workbook is byte-for-byte identical.

Quarto was not installed in the project preparation environment. Generation and Pandoc smoke tests were completed, but the full Quarto HTML/PDF/EPUB build must be run on your PC with Quarto installed. Review the included validation report before publishing.

Smoke-test details: Pandoc successfully converted John to HTML, EPUB and LaTeX, with the full KJV verse present in each. The standalone PDF attempt failed because the preparation environment's XeLaTeX format file was missing (`xelatex.fmt`); this is an environment limitation, not a confirmed Quarto PDF build result.
