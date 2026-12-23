# Flyt adgangskoder til Apple

Et lille værktøj til dig, der vil flytte adgangskoder fra Edge eller Chrome på Windows til Apples app Adgangskoder. Det guider dig gennem eksport og import og viser, hvor browseren og Apple har forskellige koder, før du importerer. Det er nyttigt, fordi Apple ikke overskriver koder, du allerede har.

Værktøjet er én HTML-fil. Det kræver ingen installation.

## Sådan bruger du det

1. **Eksportér fra browseren** på pc'en, og gem CSV-filen lokalt, ikke i en synkroniseret mappe som OneDrive.
   - **Edge:** Alt+F → Adgangskoder → ⋯ → Eksportér adgangskoder.
   - **Chrome:** ⋮ → Adgangskoder og autofyld → Google Adgangskodeadministrator → Indstillinger → Eksportér adgangskoder → Download fil.
2. **Eksportér fra Apple:** Åbn iCloud-adgangskoder på pc'en, og vælg Eksporter adgangskoder.
3. **Sammenlign:** Åbn `Flyt-Adgangskoder-til-Apple.html`, vælg Edge eller Chrome, og vælg de to filer.
4. **Ret forskellene:** Gå listen "Det skal du rette før import" igennem.
5. **Sammenlign igen:** Slet de gamle CSV-filer, eksportér nye fra både browseren og Apple, og gentag trin 3. Fortsæt, til listen er tom, eller til der kun er logins tilbage, som du bevidst lader være.
6. **Importér:** I iCloud-adgangskoder vælger du Tilføj adgangskode → Importer adgangskoder → browserens nyeste CSV-fil.
7. **Slet begge CSV-filer** med Shift+Delete.

Bruger du både Edge og Chrome, så tag dem én ad gangen. Eksportér fra Apple igen, før du sammenligner den anden browser.

Menunavne kan afvige lidt mellem versioner.

## Prøv det med eksempelfiler

Mappen `eksempler` har to filer med opdigtede logins, så du kan se værktøjet i brug uden dine egne koder:

1. Åbn `Flyt-Adgangskoder-til-Apple.html`.
2. Vælg `eksempler/eksempel-browser.csv` som filen fra Edge eller Chrome.
3. Vælg `eksempler/eksempel-apple.csv` som filen fra Apple.

Du skulle få 4 logins under "Det skal du rette før import" (2 med forskellige koder, 1 gemt flere gange og 1 ufuldstændigt) og 4 under "Det klarer sig selv" (2 nye og 2, der allerede er hos Apple).

Importér ikke eksempelfilerne i Apples app. Så får du de opdigtede logins ind mellem dine rigtige.

## Resultatet

Hvert login står kun ét sted.

**Det skal du rette før import**

| Gruppe | Hvad du gør |
|---|---|
| Browseren og Apple har forskellige koder | Find den, der virker. Er det browserens, så ret den i Apples app |
| Gemt flere gange i browseren med forskellige koder | Behold den, der virker, slet de andre i browseren, og tjek Apples kode |
| Ufuldstændige i browseren | Udfyld kode eller webadresse, eller spring loginet over |

Hakket "Ordnet" er kun en huskeliste. Det ændrer ikke dine koder, og det gemmes ikke, når siden lukkes.

**Det klarer sig selv**

| Gruppe | Betydning |
|---|---|
| Nye til Apple | Skulle komme med, når du importerer |
| Allerede hos Apple | Samme kode begge steder |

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
