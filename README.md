# B.E.E — Billing and Expense Executor

B.E.E is a desktop automation assistant with a chat-style interface, built with **Python** and **PySide6**. It stores user details, chat history and automation settings, and uses **Playwright** to automate repetitive tasks in the browser.

> B.E.E was earlier called **PARS**.

## What it does

- Gives you a chat-style desktop interface where tasks appear as interactive cards
- Keeps your user details, chat history and automation settings saved locally
- Automates repetitive web tasks using Playwright. For example, after a UPI rent payment it can send a WhatsApp confirmation message through Google Messages Web
- Remembers the browser login session so you don't have to sign in every time

## Tech stack

| Area | Tools |
|------|-------|
| Language | Python |
| Desktop UI | PySide6, Qt Designer |
| Browser automation | Playwright |
| Storage | JSON files (local) |

## How it is built

The app is split into small, separate parts so each one is easy to understand and change:

- `main.py` — starts the application and the main window
- `cards/` — the chat card widgets shown in the conversation (`PaymentCard`, `ListCard`, `InputCard`). Each card talks to the rest of the app using custom Qt signals
- `managers/` — the logic behind the interface: handling chat, settings, stored data and automation tasks
- JSON storage — user details, chat history and settings are saved as JSON files on your computer

The code follows an object-oriented design, so adding a new card or a new automation workflow means adding a new class rather than changing everything.

## Getting started

1. Install Python 3.10 or newer.
2. Clone the repo and open the folder:
   ```bash
   git clone https://github.com/ashutoshsinghdev/<your-repo-name>.git
   cd <your-repo-name>
   ```
3. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
4. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```
5. Run the app:
   ```bash
   python main.py
   ```

The first time an automation runs, a browser window opens so you can log in. The session is saved and reused after that.

## Privacy

Everything (your details, chat history and browser session) is stored only on your own computer. Don't upload your local data files or browser profile to GitHub.

## Author

**Ashutosh Singh (AK)**
GitHub: [ashutoshsinghdev](https://github.com/ashutoshsinghdev) · LinkedIn: ashutosh-dev · aashutoshsinghdev@gmail.com
