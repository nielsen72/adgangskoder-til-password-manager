# Move passwords to a password manager

[Dansk](README.md) | **English**

A small tool for moving passwords from Edge or Chrome on Windows to Apple's Passwords app, 1Password or Proton Pass. It guides you through export and import and shows where your browser and your password manager have different passwords before you import.

The three password managers handle imports differently:

- **Apple** does not overwrite passwords you already have. You import the browser's own file.
- **1Password** creates everything in the file as new logins, including the ones you already have. The tool therefore makes the file `To-1Password.csv` with only the new logins.
- **Proton Pass** can also give you duplicates, according to users. The tool therefore makes the file `To-Proton-Pass.csv` with only the new logins.

The tool is a single HTML file. There is nothing to install.

The page opens in Danish. Click **English** at the top right to change the language. The files you have chosen and the choices you have made are kept when you switch. The page does not remember the language after you close it.

## How to use it

1. **Export from the browser** on your PC, and save the CSV file locally, not in a synced folder such as OneDrive.
   - **Edge:** Alt+F → Passwords → ⋯ → Export passwords.
   - **Chrome:** ⋮ → Passwords and autofill → Google Password Manager → Settings → Export passwords → Download file.
2. **Export from your password manager** on your PC:
   - **Apple:** Open iCloud Passwords and select Export Passwords. If you cannot select it, first select the logins you want to export.
   - **1Password 8:** Click ⋯ at the top of the sidebar → Export → your account → CSV.
   - **Proton Pass:** Settings → Export → CSV. Do not choose ZIP or PGP.
3. **Compare:** Open a private window with Ctrl+Shift+N and drag `Flyt-Adgangskoder-til-Password-Manager.html` into it. Click English, choose your browser and password manager, and choose the two files.
4. **Fix the differences:** Go through the list "Fix these before you import".
5. **Compare again:** Delete the old CSV files, export new ones from both the browser and your password manager, and repeat step 3. Continue until the box at the top is green.
6. **Import:**
   - **Apple:** In iCloud Passwords, select Add Password → Import Passwords → the browser's newest CSV file.
   - **1Password:** Click Save import file for 1Password. Sign in to 1Password.com, select import, and upload `To-1Password.csv` as a file from your browser. Do not use the browser's own file, because that gives you duplicates.
   - **Proton Pass:** Click Save import file for Proton Pass. Open Settings → Import in Proton Pass, choose your browser as the provider (choose Chrome if Edge is not listed), and upload `To-Proton-Pass.csv`.
7. **Delete all the CSV files** with Shift+Delete.
8. **Switch over:** See the next section.

If you use both Edge and Chrome, do them one at a time. Export from your password manager again before you compare the other browser.

Menu names may vary slightly between versions.

## Turn off the browser's own password manager

Otherwise the browser will keep saving new passwords, and they will soon be different again.

1. Install your password manager's extension in the browser, and sign in to a few sites to check that the passwords work. The iCloud Passwords extension normally stops the browser from saving passwords.
2. Turn off the browser's own password manager:
   - **Edge:** ⋯ → Settings → Passwords and autofill → Microsoft Password Manager → settings. Turn off both the offer to save passwords and the autofill of passwords.
   - **Chrome:** ⋮ → Passwords and autofill → Google Password Manager → Settings. Turn off both Offer to save passwords and passkeys and Sign in automatically.
3. Consider waiting a few weeks before you delete the old passwords in the browser.

Turning the feature off does not delete the old passwords. Be careful when you delete them: if the browser syncs, they also disappear from your other devices. In Chrome, deleting all data can also delete passkeys, and those have not been moved. Create new ones in your password manager first.

## Try it with the example files

The folder `eksempler` (examples) contains made-up logins, so you can see the tool in use without your own passwords. The file and folder names are in Danish:

```
eksempler/
├── 1-skal-rettes/          Needs fixing. Yellow: Do not import yet (4 logins to fix)
│   ├── browser.csv         File from Edge or Chrome
│   ├── apple.csv
│   ├── 1password.csv
│   └── proton-pass.csv
└── 2-klar-til-import/      Ready to import. Green (4 new logins)
    ├── browser-rettet.csv  File from Edge or Chrome ("rettet" means fixed)
    ├── apple-rettet.csv
    ├── 1password-rettet.csv
    └── proton-pass-rettet.csv
```

1. Open `Flyt-Adgangskoder-til-Password-Manager.html`, click English, and choose your password manager.
2. Choose `browser.csv` and the file for your password manager in the folder `1-skal-rettes`. The box turns yellow.
3. Choose Fixed for all four logins. The box turns blue.
4. Click Choose new files, and choose the two matching files in the folder `2-klar-til-import`. The box turns green.

Do not import the example files into your password manager. The made-up logins would end up among your real ones.

## The result

Each login appears in only one place.

**Fix these before you import**

| Group | What to do |
|---|---|
| The browser and the password manager have different passwords | Find the one that works. If it is the browser's, update it in the password manager |
| Saved more than once in the browser with different passwords | Keep the one that works, delete the others in the browser, and check the password in the password manager |
| Incomplete in the browser | Fill in the password or web address, or skip the login |

Choose **Fixed** once you have changed the password, or **Skip** to leave the login as it is. The buttons do not change your passwords, and your choices are forgotten when you close the page.

The box at the top shows how far you are:

| Box | Meaning |
|---|---|
| Yellow: Do not import yet | There are logins you have not decided on, or fixes that did not take effect |
| Blue: Export again and compare | You have fixed things, but the chosen files are the old ones |
| Green: Ready to import | There are no known problems in the chosen files, apart from those you skipped |

Green does not guarantee that every login is imported. Look through the result in your password manager after the import.

**These take care of themselves**

| Group | Meaning |
|---|---|
| New to the password manager | Should be added when you import |
| Already in the password manager | Same password in both places |

## Security

- CSV files contain passwords in plain text. Never share them, and never put them in this repository. `.gitignore` excludes all CSV files except the eight example files.
- The files are only read in the browser on your own computer. The page's Content Security Policy blocks network calls.
- The passwords are never shown on screen, and the page remembers nothing once it is closed. The only file it makes is the import file for 1Password or Proton Pass, and only when you click the button. That file is also in plain text, so delete it after the import.
- By default, browser extensions do not have access to files opened from your own PC. If an extension has been given that access, it can in principle read the CSV files you choose, and the page's blocking does not stop it. So use a private window, where extensions are normally turned off.
- You can check your extensions at `edge://extensions` or `chrome://extensions`. Under Details, access to file URLs and permission to run in InPrivate/Incognito should be turned off.
- Every program on your PC can read the CSV files. Do not create them until you are ready, and delete them right after the import.

## Limitations

- The exact web address is compared (without `www.`). `login.site.com` and `site.com` count as two places.
- Archived logins in 1Password, and notes, aliases and cards in Proton Pass, are not counted.
- Passkeys are not included in the CSV files.
- The tool cannot delete the CSV files for you.
- It has been tested in Chromium with made-up data, but not with real export files.

## Test

```
pip install playwright
playwright install chromium
python tests/test_app.py
```
