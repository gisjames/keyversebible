
from common import load_data, CANONICAL_ORDER, ROOT, slug


def generate():
    books, chapters = load_data()
    grouped = {b: [] for b in CANONICAL_ORDER}

    for c in chapters:
        grouped[c["book"]].append(c)

    lines = ["# Scripture Index {.unnumbered}", ""]

    for book in CANONICAL_ORDER:
        lines += [f"## {book}", ""]

        for c in sorted(
            grouped[book], key=lambda x: x["chapter"]
        ):
            link = (
                f"../books/{slug(book)}.qmd"
                f"#chapter-{c['chapter']}"
            )

            lines.append(
                f"- **[{c['verse']}]({link})**"
                f" — {c['identifier']}"
            )

        lines.append("")

    output = ROOT / "content/indexes/scripture-index.qmd"
    output.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    generate()
    print("Generated hyperlinked Scripture Index.")
