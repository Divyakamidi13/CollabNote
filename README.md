# CollabNote
Candidate: Kamidi Divya Harika (kamididivyaharika@gmail.com)

## Local setup (Windows CMD)
```cmd
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver
```
Open http://127.0.0.1:8000/ and register two accounts (e.g. alice and bob). Create a document, format selected text, save, reopen, then grant bob viewer or editor access by username. Sign out and sign in as bob to verify. Import UTF-8 TXT or MD files up to 1 MB; Markdown is imported as plain text. Save manually before leaving. Use Chrome or Edge for the browser-native editor.

## Render deployment
Create a Neon PostgreSQL database and a Render Python web service connected to your GitHub repository. Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`. Start command: `gunicorn collabnote.wsgi:application`. Set environment variables DATABASE_URL (Neon connection string), SECRET_KEY (random secret), DEBUG=0. Register two review accounts on the live site and document their credentials in SUBMISSION.md. Never commit database credentials.
