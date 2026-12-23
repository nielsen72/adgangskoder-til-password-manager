# Flyt adgangskoder til Apple

Et lille værktøj til dig, der vil flytte adgangskoder fra Edge eller Chrome på Windows til Apples app Adgangskoder. Det guider dig gennem eksport og import og viser, hvor browseren og Apple har forskellige koder, før du importerer. Det er nyttigt, fordi Apple ikke overskriver koder, du allerede har.

Værktøjet er én HTML-fil. Det kræver ingen installation.

## Sådan bruger du det

1. **Eksportér fra browseren** på pc'en, og gem CSV-filen lokalt, ikke i en synkroniseret mappe som OneDrive.
   - **Edge:** Alt+F → Adgangskoder → ⋯ → Eksportér adgangskoder.
   - **Chrome:** ⋮ → Adgangskoder og autofyld → Google Adgangskodeadministrator → Indstillinger → Eksportér adgangskoder → Download fil.
2. **Eksportér fra Apple:** Åbn iCloud-adgangskoder på pc'en, og vælg Eksporter adgangskoder.
3. **Sammenlign:** Åbn `Flyt-Adgangskoder-til-Apple.html`, vælg Edge eller Chrome, og vælg de to filer.
4. **Ret forskellene:** Gå fanerne igennem, og ret de koder i Apples app, der er forældede.
5. **Importér:** I iCloud-adgangskoder vælger du Tilføj adgangskode → Importer adgangskoder → browserens CSV-fil.
6. **Slet begge CSV-filer** med Shift+Delete.

Bruger du både Edge og Chrome, så tag dem én ad gangen. Eksportér fra Apple igen, før du sammenligner den anden browser.

Menunavne kan afvige lidt mellem versioner.

## Prøv det med eksempelfiler

Mappen `eksempler` har to filer med opdigtede logins, så du kan se værktøjet i brug uden dine egne koder:

1. Åbn `Flyt-Adgangskoder-til-Apple.html`.
2. Vælg `eksempler/eksempel-browser.csv` som filen fra Edge eller Chrome.
3. Vælg `eksempler/eksempel-apple.csv` som filen fra Apple.

Du skulle få: Forskellig kode (2), Flere koder (1), Mangler oplysninger (1), Kun i browseren (3) og Ens (2).

Importér ikke eksempelfilerne i Apples app. Så får du de opdigtede logins ind mellem dine rigtige.

## Fanerne

| Fane | Betydning |
|---|---|
| Forskellig kode | Browseren har en kode, som Apple ikke har til samme login |
| Flere koder | Browseren har flere forskellige koder til samme login |
| Mangler oplysninger | Kode eller webadresse mangler i browseren |
| Kun i browseren | Loginet findes ikke hos Apple og skulle komme med ved importen |
| Ens | Samme kode begge steder |

## Sikkerhed

- CSV-filer indeholder koder i klar tekst. Del dem aldrig, og læg dem aldrig i dette repository. `.gitignore` udelukker alle CSV-filer undtagen de to eksempelfiler.
- Filerne læses kun i browseren på din egen computer. Sidens Content Security Policy blokerer netværkskald.
- Koderne vises aldrig på skærmen, og intet gemmes, når siden lukkes.
- Browserudvidelser kan i nogle tilfælde læse åbne sider. Slå dem fra, du ikke stoler på.

## Begrænsninger

- Den præcise webadresse sammenlignes (uden `www.`). `login.side.dk` og `side.dk` tæller som to steder.
- Adgangsnøgler (passkeys) er ikke med i CSV-filerne.
- Værktøjet kan ikke slette CSV-filerne for dig.
- Det er testet i Chromium med opdigtede data, men ikke med rigtige eksportfiler.

## Test

```
pip install playwright
playwright install chromium
python tests/test_app.py
```
