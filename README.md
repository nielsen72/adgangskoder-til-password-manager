# Flyt adgangskoder til password manager

**Dansk** | [English](README.en.md)

Et lille værktøj til dig, der vil flytte adgangskoder fra Edge eller Chrome på Windows til Apples app Adgangskoder, 1Password eller Proton Pass. Det guider dig gennem eksport og import og viser, hvor browseren og din password manager har forskellige koder, før du importerer.

De tre password managere håndterer import forskelligt:

- **Apple** overskriver ikke koder, du allerede har. Du importerer browserens egen fil.
- **1Password** opretter alt i filen som nye logins, også dem, du har i forvejen. Værktøjet laver derfor filen `Til-1Password.csv` med kun de nye logins.
- **Proton Pass** kan ifølge brugere også give dubletter. Derfor laver værktøjet filen `Til-Proton-Pass.csv` med kun de nye logins.

Værktøjet er én HTML-fil. Det kræver ingen installation.

Siden findes på dansk og engelsk. Den åbner på dansk, og du skifter sprog øverst til højre. På engelsk hedder importfilerne `To-1Password.csv` og `To-Proton-Pass.csv`.

## Sådan bruger du det

1. **Eksportér fra browseren** på pc'en, og gem CSV-filen lokalt, ikke i en synkroniseret mappe som OneDrive.
   - **Edge:** Alt+F → Adgangskoder → ⋯ → Eksportér adgangskoder.
   - **Chrome:** ⋮ → Adgangskoder og autofyld → Google Adgangskodeadministrator → Indstillinger → Eksportér adgangskoder → Download fil.
2. **Eksportér fra din password manager** på pc'en:
   - **Apple:** Åbn iCloud-adgangskoder, og vælg Eksporter adgangskoder. Kan du ikke vælge det, så markér først de logins, du vil eksportere.
   - **1Password 8:** Klik på ⋯ øverst i sidepanelet → Export → din konto → CSV.
   - **Proton Pass:** Indstillinger → Eksportér → CSV. Vælg ikke ZIP eller PGP.
3. **Sammenlign:** Åbn et privat vindue med Ctrl+Shift+N, og træk `Flyt-Adgangskoder-til-Password-Manager.html` ind i det. Vælg browser og password manager, og vælg de to filer.
4. **Ret forskellene:** Gå listen "Det skal du rette før import" igennem.
5. **Sammenlign igen:** Slet de gamle CSV-filer, eksportér nye fra både browseren og din password manager, og gentag trin 3. Fortsæt, til feltet øverst er grønt.
6. **Importér:**
   - **Apple:** I iCloud-adgangskoder vælger du Tilføj adgangskode → Importer adgangskoder → browserens nyeste CSV-fil.
   - **1Password:** Klik på Gem importfil til 1Password. Log ind på 1Password.com, vælg import, og upload `Til-1Password.csv` som en fil fra din browser. Brug ikke browserens egen fil, for så får du dubletter.
   - **Proton Pass:** Klik på Gem importfil til Proton Pass. Åbn Indstillinger → Importér i Proton Pass, vælg din browser som udbyder (vælg Chrome, hvis Edge ikke er på listen), og upload `Til-Proton-Pass.csv`.
7. **Slet alle CSV-filerne** med Shift+Delete.
8. **Skift over:** Se næste afsnit.

Bruger du både Edge og Chrome, så tag dem én ad gangen. Eksportér fra din password manager igen, før du sammenligner den anden browser.

Menunavne kan afvige lidt mellem versioner.

## Slå browserens egen password manager fra

Ellers bliver browseren ved med at gemme nye koder, og så bliver de forskellige igen.

1. Installér din password managers udvidelse i browseren, og log ind på et par sider for at se, at koderne virker. Udvidelsen iCloud-adgangskoder slår normalt selv browserens lagring fra.
2. Slå browserens egen fra:
   - **Edge:** ⋯ → Indstillinger → Adgangskoder og autofyld → Microsoft Password Manager → indstillinger. Slå både tilbuddet om at gemme adgangskoder og autofyld af adgangskoder fra.
   - **Chrome:** ⋮ → Adgangskoder og autofyld → Google Adgangskodeadministrator → Indstillinger. Slå både tilbuddet om at gemme adgangskoder og automatisk login fra.
3. Vent gerne et par uger, før du sletter de gamle koder i browseren.

De gamle koder bliver ikke slettet, når du slår funktionen fra. Vær forsigtig, når du sletter dem: De forsvinder også på dine andre enheder, hvis browseren synkroniserer. I Chrome kan "slet alle data" også slette adgangsnøgler (passkeys), og de er ikke flyttet med. Opret dem først på ny i din password manager.

## Prøv det med eksempelfiler

Mappen `eksempler` har opdigtede logins, så du kan se værktøjet i brug uden dine egne koder:

```
eksempler/
├── 1-skal-rettes/          Gult: Vent med at importere (4 logins skal rettes)
│   ├── browser.csv         Fil fra Edge eller Chrome
│   ├── apple.csv
│   ├── 1password.csv
│   └── proton-pass.csv
└── 2-klar-til-import/      Grønt: Klar til import (4 nye logins)
    ├── browser-rettet.csv  Fil fra Edge eller Chrome
    ├── apple-rettet.csv
    ├── 1password-rettet.csv
    └── proton-pass-rettet.csv
```

1. Åbn `Flyt-Adgangskoder-til-Password-Manager.html`, og vælg din password manager.
2. Vælg `browser.csv` og filen til din password manager i mappen `1-skal-rettes`. Feltet bliver gult.
3. Vælg Rettet ved alle fire logins. Feltet bliver blåt.
4. Klik på Vælg nye filer, og vælg de tilsvarende to filer i mappen `2-klar-til-import`. Feltet bliver grønt.

Importér ikke eksempelfilerne i din password manager. Så får du de opdigtede logins ind mellem dine rigtige.

## Resultatet

Hvert login står kun ét sted.

**Det skal du rette før import**

| Gruppe | Hvad du gør |
|---|---|
| Browseren og password manageren har forskellige koder | Find den, der virker. Er det browserens, så ret den i password manageren |
| Gemt flere gange i browseren med forskellige koder | Behold den, der virker, slet de andre i browseren, og tjek koden i password manageren |
| Ufuldstændige i browseren | Udfyld kode eller webadresse, eller spring loginet over |

Vælg **Rettet**, når du har ændret koden, eller **Spring over**, hvis du vil lade loginet være. Knapperne ændrer ikke dine koder, og valgene glemmes, når siden lukkes.

Feltet øverst viser, hvor langt du er:

| Felt | Betydning |
|---|---|
| Gult: Vent med at importere | Der er logins, du ikke har taget stilling til, eller rettelser, der ikke slog igennem |
| Blåt: Eksportér igen, og sammenlign | Du har rettet, men de valgte filer er de gamle |
| Grønt: Klar til import | Der er ingen kendte problemer i de valgte filer ud over dem, du har sprunget over |

Grønt er ikke en garanti for, at hvert login bliver importeret. Kig resultatet igennem i din password manager efter importen.

**Det klarer sig selv**

| Gruppe | Betydning |
|---|---|
| Nye til password manageren | Skulle komme med, når du importerer |
| Allerede i password manageren | Samme kode begge steder |

## Sikkerhed

- CSV-filer indeholder koder i klar tekst. Del dem aldrig, og læg dem aldrig i dette repository. `.gitignore` udelukker alle CSV-filer undtagen de otte eksempelfiler.
- Filerne læses kun i browseren på din egen computer. Sidens Content Security Policy blokerer netværkskald.
- Koderne vises aldrig på skærmen, og siden husker intet, når den lukkes. Den eneste fil, den laver, er importfilen til 1Password eller Proton Pass, og kun når du klikker på knappen. Den er også i klar tekst, så slet den efter importen.
- Browserudvidelser har som standard ikke adgang til filer, der åbnes fra din egen pc. Har en udvidelse fået den adgang, kan den i princippet læse de valgte CSV-filer, og sidens spærring stopper den ikke. Brug derfor et privat vindue, hvor udvidelser normalt er slået fra.
- Du kan tjekke dine udvidelser på `edge://extensions` eller `chrome://extensions`. Under Detaljer skal adgang til fil-webadresser og tilladelse i InPrivate/inkognito være slået fra.
- Alle programmer på pc'en kan læse CSV-filerne. Lav dem først, når du er klar, og slet dem lige efter importen.

## Begrænsninger

- Den præcise webadresse sammenlignes (uden `www.`). `login.side.dk` og `side.dk` tæller som to steder.
- Arkiverede logins i 1Password og noter, aliasser og kort i Proton Pass tælles ikke med.
- Adgangsnøgler (passkeys) er ikke med i CSV-filerne.
- Værktøjet kan ikke slette CSV-filerne for dig.
- Det er testet i Chromium med opdigtede data, men ikke med rigtige eksportfiler.

## Test

```
pip install playwright
playwright install chromium
python tests/test_app.py
```
