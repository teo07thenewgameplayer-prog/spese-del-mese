# Monthly Expenses

A simple app to record what you spend and see where your money goes. It works on iPhone, Android and computer, in five languages.

## [Open the app](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/)

Free, with no account, and it also works offline. There's nothing to download from this page: open the link above and add the app to your Home Screen.

<p>
<img src="screenshots/overview.png" width="19%" alt="Overview: what you have, what you can spend a day, and the month's total">
<img src="screenshots/categories.png" width="19%" alt="Spending by category, compared with the month before">
<img src="screenshots/add-expense.png" width="19%" alt="Adding an expense: amount, category, card or cash">
<img src="screenshots/cash.png" width="19%" alt="Cash: how much you should have in your pocket">
<img src="screenshots/monthly-plan.png" width="19%" alt="Monthly plan: splitting your pay between categories">
</p>

**[Watch the one-minute video](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/video/guida-en.mp4)**, also in [Italian](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/video/guida.mp4), [French](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/video/guida-fr.mp4), [German](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/video/guida-de.mp4) and [Spanish](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/video/guida-es.mp4).

## What it does

- **Expenses:** amount, category, card or cash, with a note and a date if you want them
- **Cash:** record a withdrawal, then see what the money was spent on
- **Pay and other income:** see what's left and how much you can spend a day until your next pay
- **Balance:** bank and cash together, with savings pots for emergencies and goals
- **Fixed expenses:** rent and subscriptions are suggested again every month
- **Budget and limits:** for the whole month or for a single category
- **Monthly plan (optional):** split your pay between categories before you spend it
- **Month and year views:** comparisons, search and filters

## Install it on your phone

**iPhone**

1. Open the [link](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/) in Safari.
2. Tap Share. If you can't see it, look under the three dots.
3. Choose "Add to Home Screen".

**Android**

1. Open the [link](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/) in Chrome.
2. Tap the three dots at the top.
3. Choose "Install app" or "Add to Home screen".

Install it before you start recording expenses: on iPhone, what you enter in Safari doesn't move to the installed app by itself.

The first time you open it, you choose your language and currency, and then a short video shows you how it works. The full guide is in the app, under **Profile → How it works**.

## Languages and currencies

English, Italian, French, German and Spanish. You can choose from 11 currencies, including the euro, pound, Swiss franc and złoty. Changing currency only changes the symbol: amounts are not converted.

You can change both at any time in your Profile.

## Your data

Your expenses stay on your device. They aren't sent anywhere or saved in this repository, and the app isn't connected to your bank.

This also means nobody can recover them for you. If you lose your phone, delete the app's icon or clear the browser's data, they're gone. Every week, if there's something new, the app shows a button to save a backup file in one tap. Always make one before changing phone. You can protect the backup with a password (AES-256 encryption).

A security policy in the page means the app can only contact its own site.

## For developers

The app is a single HTML file with no dependencies and no build step needed to run it. Data is kept in the browser's `localStorage`. Some file names and the comments in the code are in Italian.

| File | What it's for |
|---|---|
| `index.html` | The whole app, including translations and the guide |
| `sw.js` | Makes it work offline |
| `versione.json` | The latest version number, used to tell people about updates |
| `manifest*.webmanifest` | Name, icon and colours when installed, one per language |
| `video/` | The guide videos, filmed on the real app |
| `tools/` | Scripts that film the videos and compose their music |
| `fonts/`, `icone/` | Fonts (OFL licence) and icons |

To publish an update:

1. In `index.html`, add a line at the top of `NEWS` with the version number, date and changes.
2. Put the same number in `versione.json` and in `CACHE` inside `sw.js`.
3. If something visible has changed, update the guide in every language.
