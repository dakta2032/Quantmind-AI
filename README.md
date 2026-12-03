# QUANTMIND AI — Foundation V1.0

Browser-based trading research and decision-support application.

**Safety status:** Paper trading only. Live execution is disabled.

## 1. Run locally

1. Install Python 3.11 or 3.12.
2. Extract this repository.
3. Open a terminal in the `QUANTMIND-AI` folder.
4. Create a virtual environment:

   Windows:
   ```powershell
   py -3.11 -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies:
   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Start the application:
   ```bash
   streamlit run app/main.py
   ```

7. Open the local URL printed in the terminal (usually http://localhost:8501).

## 2. Run tests

```bash
python -m pytest -q
```

## 3. GitHub deployment

Push the repository to GitHub. In Streamlit Community Cloud, create an app,
select the repository, choose `app/main.py` as the entry point, and deploy.

## 4. Database

The foundation uses SQLite locally. The Supabase SQL schema is in
`supabase/schema.sql`. Supabase integration will be added in Stage 1 after
the project is deployed and its secrets are configured.

## 5. Security

- Never commit `.env`, `.streamlit/secrets.toml`, API keys or passwords.
- Do not expose a Supabase service-role key in frontend code.
- Do not enter broker passwords or live trading credentials.
- Live execution is deliberately disabled.

## 6. Current scope

This is a tested foundation scaffold, not a functioning trading strategy.
No market feed, forecasts, trade signals or profitability claims are included.
