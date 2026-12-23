"""Test med opdigtede data. Kør: pip install playwright && playwright install chromium && python tests/test_app.py"""
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

APP = Path(__file__).resolve().parent.parent / "Flyt-Adgangskoder-til-Apple.html"
BROWSER = '''name,url,username,password,note
a,https://www.ens.dk/login,Bo@x.dk,Hemmelig1,
b,https://forskel.dk/,bo,NyKode9,
c,https://case.dk/,bo,abcDEF,
d,https://ny.dk/a?b=1,søren,"x,y""z",
e,https://dobbelt.dk/,bo,k1,
f,https://dobbelt.dk/x,bo,k2,
g,https://tom.dk/,bo,,
h,android://abc==@com.app.test/,bo,p1,
'''
APPLE = '''Title,URL,Username,Password,Notes,OTPAuth
a,https://ens.dk/,bo@x.dk,Hemmelig1,"linje1
linje2",
b,https://forskel.dk/,bo,GammelKode,,
c,https://case.dk/,bo,ABCdef,,
'''
FORVENTET = {
    "forskellig": ["case.dk", "forskel.dk"],
    "flere": ["dobbelt.dk"],
    "mangler": ["tom.dk"],
    "nye": ["com.app.test", "dobbelt.dk", "ny.dk"],
    "ens": ["ens.dk"],
}

with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
    fra, apple = Path(t, "browser.csv"), Path(t, "apple.csv")
    fra.write_text(BROWSER, encoding="utf-8")
    apple.write_text(APPLE, encoding="utf-8")
    b = p.chromium.launch()
    s = b.new_page()
    fejl = []
    s.on("pageerror", lambda e: fejl.append(str(e)))
    s.goto(APP.as_uri())
    felt = s.locator(".drop input")

    felt.nth(0).set_input_files(apple)  # forkert felt
    s.wait_for_function("document.querySelector('#fejl').textContent.includes('fra Apple')")

    for navn in ("Edge", "Chrome"):
        s.check(f"#kilde input[value={navn}]")
        assert s.inner_text("[data-k=browser] b") == f"Fil fra {navn}"
        assert f"I {navn}:" in s.inner_text("#eksport")
        felt.nth(0).set_input_files(fra)
        felt.nth(1).set_input_files(apple)
        s.wait_for_selector("#res:not([hidden])")
        for k, sider in FORVENTET.items():
            s.click(f"#faner [data-k={k}]")
            assert s.locator("#liste b").all_inner_texts() == sider, k
        assert f"Kun i {navn} (3)" in s.inner_text("#faner")
        assert "{b}" not in s.inner_text("main")
        for kode in ("Hemmelig1", "NyKode9", "abcDEF", "GammelKode"):
            assert kode not in s.inner_text("main")

    s.check("#kilde input[value=Edge]")  # browserskift fjerner den gamle fil
    assert s.locator("#res").is_hidden()
    eks = APP.parent / "eksempler"  # tallene står i README.md
    felt.nth(0).set_input_files(eks / "eksempel-browser.csv")
    felt.nth(1).set_input_files(eks / "eksempel-apple.csv")
    s.wait_for_selector("#res:not([hidden])")
    for k, n in {"forskellig": 2, "flere": 1, "mangler": 1, "nye": 3, "ens": 2}.items():
        assert f"({n})" in s.inner_text(f"#faner [data-k={k}]"), k

    assert s.evaluate("fetch('https://example.com').then(()=>false,()=>true)")
    assert not fejl, fejl
    b.close()
print("Alle test bestået")
