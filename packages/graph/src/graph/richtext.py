"""Plain text shown as HTML, with rows pasted from Excel shown as a table (DECISIONS.md 2026-12-07).

When cells are copied in Excel and pasted into the Notes box, the box receives them as plain text:
one line per row, a tab between cells. The app stores notes exactly like that, as plain text. Only
when the text is shown (on the booking page, in the Outlook event) is it turned into HTML here:

- every character is escaped, so nothing typed or pasted can become HTML of its own;
- line breaks and runs of spaces are kept;
- each run of lines that hold a tab becomes one table, every row padded to the widest row.

Colours, fonts, bold and merged cells from Excel are not kept: the clipboard's plain text has none.
"""

import html

# Inline styles: Outlook ignores most style sheets, and the same HTML goes on the booking page.
TABLE_STYLE = "border-collapse:collapse;margin:2px 0"
CELL_STYLE = "border:1px solid #999;padding:2px 6px;vertical-align:top"
BODY_STYLE = "font-family:Calibri,Arial,sans-serif;font-size:11pt"


def clean_notes(text: str) -> str:
    """Notes as they are stored: Windows line ends made plain, blank lines at the start and end
    dropped, spaces at the very start and end dropped. Tabs are kept: a tab at the start of a
    pasted row is an empty first cell."""
    if not text.strip():
        return ""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    while not lines[0].strip():
        lines.pop(0)
    while not lines[-1].strip():
        lines.pop()
    lines[0] = lines[0].lstrip(" ")
    lines[-1] = lines[-1].rstrip(" ")
    return "\n".join(lines)


def is_table_row(line: str) -> bool:
    """True for a line pasted from a spreadsheet: it has a tab between cells."""
    return "\t" in line


def line_html(line: str) -> str:
    """One line of text, escaped, with runs of spaces kept (HTML would squeeze them to one)."""
    escaped = html.escape(line)
    while "  " in escaped:
        escaped = escaped.replace("  ", "&nbsp; ")
    return escaped


def table_html(lines: list[str]) -> str:
    """Tab-separated lines as one table; short rows get empty cells at the end."""
    rows = [line.split("\t") for line in lines]
    width = max(len(row) for row in rows)
    parts = [f'<table style="{TABLE_STYLE}">']
    for row in rows:
        cells = row + [""] * (width - len(row))
        parts.append("<tr>")
        for cell in cells:
            parts.append(f'<td style="{CELL_STYLE}">{line_html(cell.strip())}</td>')
        parts.append("</tr>")
    parts.append("</table>")
    return "".join(parts)


def text_to_html(text: str) -> str:
    """The text as HTML (module docstring): lines joined by <br>, table rows as tables."""
    pieces: list[str] = []
    plain: list[str] = []  # lines waiting to be written as text
    rows: list[str] = []  # lines waiting to be written as a table

    def write_plain() -> None:
        if plain:
            pieces.append("<br>".join(line_html(line) for line in plain))
            plain.clear()

    def write_table() -> None:
        if rows:
            pieces.append(table_html(rows))
            rows.clear()

    for line in text.replace("\r\n", "\n").split("\n"):
        if is_table_row(line):
            write_plain()
            rows.append(line)
        else:
            write_table()
            plain.append(line)
    write_plain()
    write_table()
    return "".join(pieces)


def body_html(text: str) -> str:
    """A whole Outlook event body as HTML, in a readable font (Outlook's default for HTML without
    one is Times New Roman)."""
    return f'<div style="{BODY_STYLE}">{text_to_html(text)}</div>'


def same_text(first: str, second: str) -> bool:
    """True if the two texts hold the same characters once all spaces, tabs and line breaks are
    left out. Outlook gives an HTML body back as text with its own spacing (a table's cells may
    come back on one line or several), so only this comparison is safe."""
    return "".join(first.split()) == "".join(second.split())
