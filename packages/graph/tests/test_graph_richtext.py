"""Notes and bodies shown as HTML, with rows pasted from Excel as a table (graph.richtext)."""

from graph.richtext import (
    CELL_STYLE,
    TABLE_STYLE,
    body_html,
    clean_notes,
    line_html,
    same_text,
    text_to_html,
)

TD = f'<td style="{CELL_STYLE}">'
TABLE = f'<table style="{TABLE_STYLE}">'

# What the Notes box receives when three rows of two cells are copied in Excel and pasted.
PASTED = "Menu\tPax\r\nHalal set\t2\r\nVegetarian\t1\r\n"


def test_clean_notes_keeps_a_pasted_empty_first_cell() -> None:
    # Excel's top-left cell is empty: the row starts with a tab, which must not be stripped.
    assert clean_notes("\r\n\tMon\tTue\r\nLunch\t10\t12\r\n") == "\tMon\tTue\nLunch\t10\t12"


def test_clean_notes_drops_outer_blank_lines_and_spaces() -> None:
    assert clean_notes("  Halal set for 2  ") == "Halal set for 2"
    assert clean_notes("\n\n  first\n\n  second  \n \n") == "first\n\n  second"
    assert clean_notes("a\rb") == "a\nb"
    assert clean_notes(" \t \r\n ") == ""
    assert clean_notes("") == ""


def test_plain_text_is_escaped_with_line_breaks_kept() -> None:
    assert text_to_html("Halal <b>set</b> & more\nline 2") == (
        "Halal &lt;b&gt;set&lt;/b&gt; &amp; more<br>line 2"
    )


def test_runs_of_spaces_are_kept() -> None:
    assert line_html("a  b") == "a&nbsp; b"
    assert line_html("a   b") == "a&nbsp;&nbsp; b"
    assert line_html("one space") == "one space"


def test_pasted_rows_become_a_table() -> None:
    assert text_to_html(clean_notes(PASTED)) == (
        f"{TABLE}"
        f"<tr>{TD}Menu</td>{TD}Pax</td></tr>"
        f"<tr>{TD}Halal set</td>{TD}2</td></tr>"
        f"<tr>{TD}Vegetarian</td>{TD}1</td></tr>"
        "</table>"
    )


def test_short_rows_are_padded_and_cells_escaped() -> None:
    html = text_to_html("\tMon\tTue\n<i>Lunch</i>\t10")
    assert html == (
        f"{TABLE}"
        f"<tr>{TD}</td>{TD}Mon</td>{TD}Tue</td></tr>"
        f"<tr>{TD}&lt;i&gt;Lunch&lt;/i&gt;</td>{TD}10</td>{TD}</td></tr>"
        "</table>"
    )


def test_text_around_a_table() -> None:
    text = "Notes:\nMenu\tPax\nHalal\t2\n\nAllergy: nuts"
    assert text_to_html(text) == (
        "Notes:"
        f"{TABLE}<tr>{TD}Menu</td>{TD}Pax</td></tr><tr>{TD}Halal</td>{TD}2</td></tr></table>"
        "<br>Allergy: nuts"
    )


def test_two_tables_stay_apart() -> None:
    html = text_to_html("a\tb\nbetween\nc\td")
    assert html.count("<table") == 2
    assert f"</table>between{TABLE}" in html


def test_a_body_gets_a_readable_font() -> None:
    assert body_html("Booking: b1") == (
        '<div style="font-family:Calibri,Arial,sans-serif;font-size:11pt">Booking: b1</div>'
    )


def test_same_text_ignores_spacing_only() -> None:
    # Outlook gives a table back as text with its own spacing: still the same.
    assert same_text("Notes:\nMenu\tPax\nHalal\t2", "Notes: \r\nMenu Pax\r\n\r\nHalal\xa02\r\n")
    assert same_text("a   b", "a b")
    assert not same_text("Halal set for 2", "Halal set for 3")
