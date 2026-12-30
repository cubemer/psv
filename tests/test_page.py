"""Opens the real page in a browser. No build, so the page is served as it is."""
import functools
import http.server
import pathlib
import threading

import pytest
from playwright.sync_api import expect

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOLIDS = [
    ("tetrahedron", "Fire", "{3,3}", "70.53°"),
    ("cube", "Earth", "{4,3}", "90°"),
    ("octahedron", "Air", "{3,4}", "109.47°"),
    ("dodecahedron", "Aether", "{5,3}", "116.57°"),
    ("icosahedron", "Water", "{3,5}", "138.19°"),
]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="session")
def url():
    handler = functools.partial(Quiet, directory=ROOT)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/"
    server.shutdown()


@pytest.fixture(autouse=True)
def no_script_errors(page):
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    yield
    assert errors == []


@pytest.mark.parametrize("solid,element,schlafli,dihedral", SOLIDS)
def test_deep_link_shows_the_right_facts(page, url, solid, element, schlafli, dihedral):
    page.goto(f"{url}#{solid}")
    expect(page.locator("#i-name")).to_have_text(solid.capitalize())
    expect(page.locator("#i-element")).to_have_text(element)
    expect(page.locator("#i-schlafli")).to_have_text(schlafli)
    expect(page.locator("#i-dihedral")).to_have_text(dihedral)


def test_arrow_key_switches_and_escape_returns_to_the_index(page, url):
    page.goto(f"{url}#tetrahedron")
    expect(page.locator("#i-name")).to_have_text("Tetrahedron")
    page.keyboard.press("ArrowDown")
    expect(page.locator("#i-name")).to_have_text("Cube")
    assert page.url.endswith("#cube")
    page.keyboard.press("Escape")
    expect(page.locator("#landing")).to_be_visible()
    expect(page.locator("#inspect")).to_be_hidden()


def test_text_index_lists_every_solid_and_opens_one(page, url):
    page.goto(url)
    page.locator("#mode-text").click()
    expect(page.locator("#list .row")).to_have_count(5)
    page.locator("#list .row").nth(4).click()
    expect(page.locator("#i-name")).to_have_text("Icosahedron")


def test_unknown_link_falls_back_to_the_index(page, url):
    page.goto(f"{url}#sphere")
    expect(page.locator("#landing")).to_be_visible()
