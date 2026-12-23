"""Test med opdigtede data. Kør: pip install playwright && playwright install chromium && python tests/test_app.py"""
import csv
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

APP = Path(__file__).resolve().parent.parent / "Flyt-Adgangskoder-til-Password-Manager.html"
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
        assert s.locator("#selv li button").count() == 0
        assert s.get_attribute("#boks", "class") == "vent" and s.inner_text("#detalje").startswith("4 logins")
        s.locator("#ret li button", has_text="Rettet").first.click()
        assert "3 logins" in s.inner_text("#detalje") and "1 er rettet" in s.inner_text("#detalje")
        s.fill("#soeg", "ny.dk")  # søgning åbner grupper med træffere
        assert s.locator("details[data-k=nye] li").is_visible() and s.locator("#ret").is_hidden()
        s.fill("#soeg", "")
        assert s.locator("details[data-k=nye] li").first.is_hidden()
        assert s.locator("#ret li button").first.get_attribute("aria-pressed") == "true"
        s.click("details[data-k=nye] summary")
        assert "{b}" not in s.inner_text("main")
        for kode in ("Hemmelig1", "NyKode9", "abcDEF", "GammelKode"):
            assert kode not in s.inner_text("main")

    s.check("#kilde input[value=Edge]")  # browserskift fjerner den gamle fil
    assert s.locator("#res").is_hidden()
    def vaelg(browserfil, applefil):
        felt.nth(0).set_input_files(browserfil)
        felt.nth(1).set_input_files(applefil)
        s.wait_for_selector("#res:not([hidden])")

    def tilstand():
        return s.get_attribute("#boks", "class")

    def tryk(tekst):
        for i in range(s.locator("#ret li").count()):
            s.locator("#ret li").nth(i).get_by_text(tekst, exact=True).click()

    eks = APP.parent / "eksempler"  # tallene står i README.md
    gamle = eks / "eksempel-browser.csv", eks / "eksempel-apple.csv"
    nye = eks / "eksempel-browser-rettet.csv", eks / "eksempel-apple-rettet.csv"

    # Første par er gult. Når alt er meldt rettet, bliver det blåt, ikke grønt
    vaelg(*gamle)
    for k, n in {"forskellig": 2, "flere": 1, "mangler": 1, "nye": 2, "ens": 2}.items():
        assert f"({n})" in s.inner_text(f"details[data-k={k}] summary"), k
    assert tilstand() == "vent"
    tryk("Rettet")
    assert tilstand() == "igen"

    # Vælges de gamle filer igen, bliver det gult med en besked
    s.click("#omigen")
    assert s.locator("#res").is_hidden()
    vaelg(*gamle)
    assert tilstand() == "vent" and s.get_by_text("Stadig ikke rettet").count() == 4

    # De rettede filer giver grønt
    tryk("Rettet")
    s.click("#omigen")
    vaelg(*nye)
    assert tilstand() == "klar" and s.inner_text("#status") == "Klar til import"
    assert "eksempel-browser-rettet.csv" in s.inner_text("#detalje") and "4 nye" in s.inner_text("#detalje")
    assert s.locator("#ret").is_hidden()

    # Spring over giver grønt med det samme og huskes ved nye filer, men ikke efter Ryd
    s.click("#ryd")
    vaelg(*gamle)
    tryk("Spring over")
    assert tilstand() == "klar" and "4 er sprunget over" in s.inner_text("#detalje")
    vaelg(*gamle)
    assert tilstand() == "klar"
    s.click("#ryd")
    vaelg(*gamle)
    assert tilstand() == "vent" and s.get_by_text("Stadig ikke rettet").count() == 0

    # 1Password: Apples fil afvises, og importfilen indeholder kun de nye logins
    s.check("#til input[value='1Password']")
    assert s.locator("#res").is_hidden() and s.inner_text("[data-k=maal] b") == "Fil fra 1Password"
    felt.nth(1).set_input_files(gamle[1])
    s.wait_for_function("document.querySelector('#fejl').textContent.includes('fra Apple')")
    vaelg(gamle[0], eks / "eksempel-1password.csv")
    assert "Edge og 1Password har forskellige koder" in s.inner_text("#ret")
    assert tilstand() == "vent" and s.locator("#hent").is_hidden()
    tryk("Rettet")
    s.click("#omigen")
    vaelg(nye[0], eks / "eksempel-1password-rettet.csv")
    assert tilstand() == "klar" and "4 nye" in s.inner_text("#detalje")
    assert "Apple" not in s.inner_text("#res") + s.inner_text("#eksportmaal")
    with s.expect_download() as d:
        s.click("#hent")
    assert d.value.suggested_filename == "Til-1Password.csv"
    with open(d.value.path(), encoding="utf-8", newline="") as fil:
        raekker = list(csv.DictReader(fil))
    kilde = list(csv.DictReader(open(nye[0], encoding="utf-8", newline="")))
    navne = {"forum.example", "bibliotek.example", "rejser.example", "opskrifter.example"}
    assert raekker == [x for x in kilde if x["name"] in navne]
    # Oversprungne logins kommer ikke med
    s.click("#ryd")
    vaelg(gamle[0], eks / "eksempel-1password.csv")
    tryk("Spring over")
    with s.expect_download() as d:
        s.click("#hent")
    assert {x["name"] for x in csv.DictReader(open(d.value.path(), encoding="utf-8"))} == {"rejser.example", "opskrifter.example"}

    assert s.evaluate("fetch('https://example.com').then(()=>false,()=>true)")
    assert not fejl, fejl
    b.close()
print("Alle test bestået")
