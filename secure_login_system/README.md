# Secure Login System

A Flask-based secure login web app demonstrating:

- Password hashing with Argon2
- Input validation with Flask-WTF and email validation
- SQL injection protection through SQLAlchemy ORM usage
- Session management with Flask-Login and logout
- Optional two-factor authentication with TOTP

## Features

- User registration with strong password rules
- Login and persistent sessions
- Logout and session clearing
- Optional 2FA enrollment and challenge flow
- SQLite database for local development

## Security Notes

- Passwords are never stored in plain text.
- Database access uses SQLAlchemy instead of raw SQL.
- CSRF protection is enabled for form submissions.
- Session cookies are configured to be HTTP-only and same-site.

## Run It

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   python run.py
   ```

4. Open `http://127.0.0.1:5000` in your browser.

## Environment Variables

- `SECRET_KEY`: replace the development key before production use
- `DATABASE_URL`: override the default SQLite database location
- `SESSION_COOKIE_SECURE=1`: enable secure cookies when using HTTPS
