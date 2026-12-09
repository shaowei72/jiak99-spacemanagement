"""Screenshots for docs/USER-GUIDE.md, made from sample data only (never real bookings).

Run it from the repo root on a Windows PC with Microsoft Edge:

    uv run --with playwright python scripts/screenshots.py

What it does:
1. Makes a throwaway SQLite database in a temporary folder and loads the sample week
   (apps/cli/examples/week.json), with made-up customer names.
2. Starts the app on port 8765 with a fixed clock (28 Nov 2026, 10:00), so the sample week is
   always in the future, whatever today's date is. Outlook is the in-memory stand-in.
3. Opens each page in a hidden Edge window and saves PNG files to docs/images/.

It changes nothing else: not the dev database, not Outlook, not the owner's laptop. Re-run it
after a page changes, then look at the pictures before committing them (the repo is public).
Playwright is not a project dependency: `uv run --with playwright` fetches it for this run only.
"""

import os
import sys
import tempfile
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
IMAGES = REPO / "docs" / "images"
PORT = 8765
BASE = f"http://127.0.0.1:{PORT}"

# The fixed "now" of the screenshots: before the sample week (1-7 Dec 2026).
TODAY = "2026-11-28"
NOW_MINUTE = 10 * 60

# The day most screenshots show, and enquiries on it that give each kind of answer.
DAY = "2026-12-04"
GOOD_FIT = {"date": DAY, "start": "10:00", "type": "PREMIUM", "adults": "12", "children": "0"}
AT_A_COST = {"date": DAY, "start": "17:00", "type": "PREMIUM_CT", "adults": "16", "children": "2"}
NOT_POSSIBLE = {
    "date": DAY,
    "start": "10:00",
    "type": "CLASSIC_CT",
    "adults": "36",
    "children": "0",
}

# Made-up customers for the sample bookings ("Sample group 1", ... in the seed file).
SURNAMES = ["Tan", "Lim", "Ong", "Goh", "Chua", "Koh", "Teo", "Ng", "Yeo", "Sim", "Loh", "Foo"]
OCCASIONS = ["family", "birthday", "office outing", "school trip"]

# A booking made through the pages, with notes pasted from a spreadsheet (tab between cells).
CUSTOMER = {
    "name": "Tan family",
    "phone": "9123 4567",
    "email": "tan.family@example.com",
    "company": "",
    "notes": "Birthday lunch, one vegetarian.\nDish\tQty\nLaksa\t10\nSatay (sticks)\t40\nChendol\t12",
}


def made_up_names() -> list[str]:
    """48 different made-up customer names, e.g. 'Tan family', 'Lim birthday'."""
    names: list[str] = []
    for occasion in OCCASIONS:
        for surname in SURNAMES:
            names.append(f"{surname} {occasion}")
    return names


def prepare_database(url: str) -> None:
    """Load the sample week into the empty database at `url` and give its customers names."""
    from sqlalchemy import select

    from jiak_api import models, seed
    from jiak_api.db import Database

    if seed.main(["week", "--database-url", url]) != 0:
        sys.exit("Could not load the sample week.")
    database = Database(url)
    names = made_up_names()
    with database.make_session() as db:
        bookings = db.scalars(
            select(models.Booking).order_by(models.Booking.date, models.Booking.start)
        )
        for number, booking in enumerate(bookings):
            booking.customer.name = names[number % len(names)]
            booking.notes = ""
        db.commit()
    database.engine.dispose()


@contextmanager
def running_app(url: str) -> Iterator[None]:
    """The app on PORT with the fixed clock, until the `with` block ends."""
    import uvicorn

    from jiak_api.clock import Now
    from jiak_api.db import Database
    from jiak_api.main import create_app

    def fixed_clock() -> Now:
        return Now(today=TODAY, minute=NOW_MINUTE)

    database = Database(url)
    app = create_app(database, clock=fixed_clock, default_user="Sales desk")
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=PORT, log_level="warning"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    waited = 0.0
    while not server.started:
        if waited > 20:
            sys.exit(f"The app did not start on port {PORT}. Is something else using it?")
        time.sleep(0.1)
        waited += 0.1
    try:
        yield
    finally:
        server.should_exit = True
        thread.join(timeout=10)
        database.engine.dispose()  # let go of the database file, so its folder can be removed


def query(fields: dict[str, str]) -> str:
    """'date=...&start=...' for a page address."""
    return "&".join(f"{key}={value}" for key, value in fields.items())


def take_screenshots() -> list[Path]:
    """Visit the pages and save the pictures. Returns the files written."""
    from playwright.sync_api import Locator, Page, sync_playwright

    IMAGES.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    def save(page: Page, name: str, part: Locator | None = None) -> None:
        """Save the page's main area (or `part` of it) as docs/images/<name>.png."""
        path = IMAGES / f"{name}.png"
        target = part if part is not None else page.locator("main")
        target.screenshot(path=str(path), animations="disabled")
        written.append(path)
        print(f"  {path.relative_to(REPO)}")

    def show(page: Page, address: str) -> None:
        page.goto(BASE + address)
        page.wait_for_load_state("networkidle")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="msedge")
        page = browser.new_page(viewport={"width": 1100, "height": 900})

        # Check and book: the three answers (without the "Times that fit" list below them).
        for name, enquiry in [
            ("check-good-fit", GOOD_FIT),
            ("check-at-a-cost", AT_A_COST),
            ("check-not-possible", NOT_POSSIBLE),
        ]:
            show(page, "/enquiry?" + query(enquiry))
            page.add_style_tag(content="section.times { display: none; }")
            save(page, name)

        # Times that fit: start left empty.
        show(page, "/enquiry?" + query({**GOOD_FIT, "start": ""}))
        save(page, "check-times-that-fit")

        # The Book form, filled in, then the booking it makes.
        show(page, "/enquiry/book?" + query(GOOD_FIT))
        for field, value in CUSTOMER.items():
            selector = f"textarea[name={field}]" if field == "notes" else f"input[name={field}]"
            page.fill(selector, value)
        page.locator("textarea[name=notes]").evaluate("box => { box.rows = 7; }")
        save(page, "book-form")
        page.click("form.customer button[type=submit]")
        page.wait_for_selector("text=Booked")
        save(page, "booking-booked")

        show(page, f"/bookings?from={DAY}&to={DAY}")
        save(page, "bookings-list")

        show(page, f"/ops?date={DAY}")
        save(page, "day-plan")

        show(page, "/calendar")
        save(page, "calendar")

        browser.close()
    return written


def main() -> int:
    # ignore_cleanup_errors: on Windows a file still open elsewhere can't be deleted; the
    # temporary folder is then left for Windows to clear.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        url = "sqlite:///" + (Path(folder) / "screenshots.db").as_posix()
        # Importing jiak_api.main builds an app from these settings: keep it on the throwaway
        # database and the Outlook stand-in, whatever this PC's settings are.
        os.environ["DATABASE_URL"] = url
        os.environ["GRAPH_MODE"] = "fake"
        os.environ.pop("JIAK_BACKUP_DIR", None)
        prepare_database(url)
        print("Saving screenshots:")
        with running_app(url):
            written = take_screenshots()
    print(f"Done: {len(written)} pictures. Look at them before committing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
