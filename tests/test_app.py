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
    "nye": ["com.app.test", "ny.dk"],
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
            assert s.locator(f"details[data-k={k}] li b").all_text_contents() == sider, k
            blok = "#selv" if k in ("nye", "ens") else "#ret"
            d = s.locator(f"{blok} details[data-k={k}]")
            assert (d.get_attribute("open") is not None) == (blok == "#ret"), k
        assert f"Ufuldstændige i {navn}" in s.inner_text("#ret")
        assert s.locator("#selv input").count() == 0
        assert s.inner_text("#status") == "0 af 4 ordnet"
        s.locator("#ret li input").first.check()
        assert s.inner_text("#status") == "1 af 4 ordnet"
        s.fill("#soeg", "ny.dk")  # søgning åbner grupper med træffere
        assert s.locator("details[data-k=nye] li").is_visible() and s.locator("#ret").is_hidden()
        s.fill("#soeg", "")
        assert s.locator("details[data-k=nye] li").first.is_hidden()
        assert s.locator("#ret li input").first.is_checked()
        s.click("details[data-k=nye] summary")
        assert "{b}" not in s.inner_text("main")
        for kode in ("Hemmelig1", "NyKode9", "abcDEF", "GammelKode"):
            assert kode not in s.inner_text("main")

    s.check("#kilde input[value=Edge]")  # browserskift fjerner den gamle fil
    assert s.locator("#res").is_hidden()
    # Runde to: når alt er ordnet, henviser siden til ny sammenligning, og rettede filer giver en tom liste
    felt.nth(0).set_input_files(fra)
    felt.nth(1).set_input_files(apple)
    s.wait_for_selector("#res:not([hidden])")
    for c in s.locator("#ret li input").all():
        c.check()
    assert "sammenlign igen" in s.inner_text("#status")
    s.click("#omigen")
    assert s.locator("#res").is_hidden()
    fra.write_text("name,url,username,password,note\na,https://ens.dk/,bo,k1,\n", encoding="utf-8")
    apple.write_text("Title,URL,Username,Password,Notes,OTPAuth\na,https://ens.dk/,bo,k1,,\n", encoding="utf-8")
    felt.nth(0).set_input_files(fra)
    felt.nth(1).set_input_files(apple)
    s.wait_for_selector("#res:not([hidden])")
    assert "ikke noget at rette" in s.inner_text("#status") and s.locator("#ret").is_hidden()

    eks = APP.parent / "eksempler"  # tallene står i README.md
    felt.nth(0).set_input_files(eks / "eksempel-browser.csv")
    felt.nth(1).set_input_files(eks / "eksempel-apple.csv")
    s.wait_for_selector("#res:not([hidden])")
    for k, n in {"forskellig": 2, "flere": 1, "mangler": 1, "nye": 2, "ens": 2}.items():
        assert f"({n})" in s.inner_text(f"details[data-k={k}] summary"), k

    assert s.evaluate("fetch('https://example.com').then(()=>false,()=>true)")
    assert not fejl, fejl
    b.close()
print("Alle test bestået")
