# Flyt adgangskoder til Apple

Et lille værktøj til dig, der vil flytte adgangskoder fra Edge eller Chrome på Windows til Apples app Adgangskoder. Det guider dig gennem eksport og import og viser, hvor browseren og Apple har forskellige koder, før du importerer. Det er nyttigt, fordi Apple ikke overskriver koder, du allerede har.

Værktøjet er én HTML-fil. Det kræver ingen installation.

## Sådan bruger du det

1. **Eksportér fra browseren** på pc'en, og gem CSV-filen lokalt, ikke i en synkroniseret mappe som OneDrive.
   - **Edge:** Alt+F → Adgangskoder → ⋯ → Eksportér adgangskoder.
   - **Chrome:** ⋮ → Adgangskoder og autofyld → Google Adgangskodeadministrator → Indstillinger → Eksportér adgangskoder → Download fil.
2. **Eksportér fra Apple:** Åbn iCloud-adgangskoder på pc'en, og vælg Eksporter adgangskoder.
3. **Sammenlign:** Åbn et privat vindue med Ctrl+Shift+N, og træk `Flyt-Adgangskoder-til-Apple.html` ind i det. Vælg Edge eller Chrome, og vælg de to filer.
4. **Ret forskellene:** Gå listen "Det skal du rette før import" igennem.
5. **Sammenlign igen:** Slet de gamle CSV-filer, eksportér nye fra både browseren og Apple, og gentag trin 3. Fortsæt, til feltet øverst er grønt.
6. **Importér:** I iCloud-adgangskoder vælger du Tilføj adgangskode → Importer adgangskoder → browserens nyeste CSV-fil.
7. **Slet begge CSV-filer** med Shift+Delete.

Bruger du både Edge og Chrome, så tag dem én ad gangen. Eksportér fra Apple igen, før du sammenligner den anden browser.

Menunavne kan afvige lidt mellem versioner.

## Prøv det med eksempelfiler

Mappen `eksempler` har fire filer med opdigtede logins, så du kan se værktøjet i brug uden dine egne koder. Åbn `Flyt-Adgangskoder-til-Apple.html`, og vælg filerne parvis:

| Fil fra Edge eller Chrome | Fil fra Apple | Resultat |
|---|---|---|
| `eksempel-browser.csv` | `eksempel-apple.csv` | Gult: Vent med at importere. 4 logins skal rettes |
| `eksempel-browser-rettet.csv` | `eksempel-apple-rettet.csv` | Grønt: Klar til import. 4 nye logins |

For at se hele forløbet: Begynd med det første par, vælg Rettet ved alle fire logins, klik på Vælg nye filer, og vælg det andet par.

Importér ikke eksempelfilerne i Apples app. Så får du de opdigtede logins ind mellem dine rigtige.

## Resultatet

Hvert login står kun ét sted.

**Det skal du rette før import**

| Gruppe | Hvad du gør |
|---|---|
| Browseren og Apple har forskellige koder | Find den, der virker. Er det browserens, så ret den i Apples app |
| Gemt flere gange i browseren med forskellige koder | Behold den, der virker, slet de andre i browseren, og tjek Apples kode |
| Ufuldstændige i browseren | Udfyld kode eller webadresse, eller spring loginet over |

Vælg **Rettet**, når du har ændret koden, eller **Spring over**, hvis du vil lade loginet være. Knapperne ændrer ikke dine koder, og valgene glemmes, når siden lukkes.

Feltet øverst viser, hvor langt du er:

| Felt | Betydning |
|---|---|
| Gult: Vent med at importere | Der er logins, du ikke har taget stilling til, eller rettelser, der ikke slog igennem |
| Blåt: Eksportér igen, og sammenlign | Du har rettet, men de valgte filer er de gamle |
| Grønt: Klar til import | Der er ingen kendte problemer i de valgte filer ud over dem, du har sprunget over |

Grønt er ikke en garanti for, at Apple tager imod hvert login. Se også Apples egen liste efter importen.

**Det klarer sig selv**

| Gruppe | Betydning |
|---|---|
| Nye til Apple | Skulle komme med, når du importerer |
| Allerede hos Apple | Samme kode begge steder |

## Sikkerhed

- CSV-filer indeholder koder i klar tekst. Del dem aldrig, og læg dem aldrig i dette repository. `.gitignore` udelukker alle CSV-filer undtagen de fire eksempelfiler.
- Filerne læses kun i browseren på din egen computer. Sidens Content Security Policy blokerer netværkskald.
- Koderne vises aldrig på skærmen, og intet gemmes, når siden lukkes.
- Browserudvidelser har som standard ikke adgang til filer, der åbnes fra din egen pc. Har en udvidelse fået den adgang, kan den i princippet læse de valgte CSV-filer, og sidens spærring stopper den ikke. Brug derfor et privat vindue, hvor udvidelser normalt er slået fra.
- Du kan tjekke dine udvidelser på `edge://extensions` eller `chrome://extensions`. Under Detaljer skal adgang til fil-webadresser og tilladelse i InPrivate/inkognito være slået fra.
- Alle programmer på pc'en kan læse CSV-filerne. Lav dem først, når du er klar, og slet dem lige efter importen.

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
