# 🧠 Crypto Insight Dashboard

An educational FastAPI project for exploring cryptocurrency metadata, 7-day trends, and recent news headlines — presented through a sleek HTML dashboard and powered by real-time data.
This API is built upon a reply shared in a whatsapp group by a GreatLearning lecturer, credit is thus given. 

> ⚠️ This project is **not intended for speculation, trading, or financial advice**. It was built for learning purposes, using public APIs and open data, with help from AI.

---

## 🚀 Features

- 🔍 Fetches metadata for top 10 cryptocurrencies via the [CoinGecko API](https://www.coingecko.com/en/api)
- 📈 Shows 7-day trend (% change) for each coin
- 📰 Scrapes recent crypto news from four open-access news sources
- 🖥️ Interactive frontend built with HTML + Jinja2 templates
- 🧠 FastAPI-based backend with full CRUD API (extendable)
- 🔄 “Refresh” button pulls new data directly into the dashboard
- 🛠 Built with modular, testable Python code and Alembic migrations

---

## 🧪 Screenshots

Webpage:

<img src="https://github.com/mblystad/CryptoFastApiEDUVER/blob/master/htmlscgrab.png" width="600" alt="Html preview">

Logo:

<img src="https://github.com/mblystad/CryptoFastApiEDUVER/blob/master/app/static/logo.png" width="100" alt="logo">
---

## Getting started

### Local demo (no database server or API calls)

Python 3.11 or 3.12 is recommended.

```sh
git clone https://github.com/mblystad/CryptoFastApiEDUVER.git
cd CryptoFastApiEDUVER
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS/Linux or
`.\.venv\Scripts\Activate.ps1` in Windows PowerShell.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app.main:app
```

Open http://127.0.0.1:8000/ for the dashboard or http://127.0.0.1:8000/docs
for the API form. The demo creates an empty SQLite database locally. You can
add fictional records via the POST endpoint in the API form. It does not
contact data providers; live refresh is disabled.

### Optional live mode with PostgreSQL

1. Create a **new** PostgreSQL database you control and copy `.env.example` to
   `.env`. Supply your own connection string. Do not commit `.env`.
2. Run `python -m app.db.bootstrap` to create the schema and tables.
3. Run `python -m uvicorn app.main:app` on the default local port.

The historical Alembic files are incremental changes, not a fresh-database
setup or an automatic migration for an old database. Live refresh depends on
CoinGecko and news providers and can fail or be rate-limited.

## 🔄 6. Updating the Dashboard

You can update the dashboard by clicking the **"Refresh Data"** button.

This will:

* Fetch updated crypto metadata from CoinGecko
* Scrape new headlines from open news sources
* Update the database records automatically

---

## 📂 Project Structure

```text
app/
├── api/                # FastAPI endpoints
├── core/               # Logging & config
├── db/                 # SQLAlchemy base/session
├── models/             # ORM models
├── services/           # Business logic
├── scripts/            # Metadata fetching/scraping
├── static/             # CSS, images, logo
├── templates/          # HTML (Jinja2)
```

---

## 🎓 Educational Context

This project was developed:

* As an experiment in **AI-assisted software creation**
* To as a tool to learn **backend + frontend integration**
  

> 🔐 No private keys, wallet access, tokens, or speculative functionality involved.

---

## 🤖 Built With Help From

* [ChatGPT](https://chat.openai.com) — guidance, architecture, debugging
* [CoinGecko API](https://www.coingecko.com/en/api) — metadata and trends
* [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/) — HTML scraping
* [FastAPI](https://fastapi.tiangolo.com/) — API framework
* [Neon.tech](https://neon.tech/) — PostgreSQL database hosting

---

## 📜 License

**MIT License**
Free to use, modify, and extend.
If you build on this, consider linking back to the original author 🙏

---

## ✉️ Contact

Made with curiosity by **Magnus Helgheim Blystad**.
If you’re a student or educator and want to build on this, fork it and make it better 💡

```

---
