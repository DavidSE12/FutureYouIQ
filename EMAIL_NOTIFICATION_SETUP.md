# Email notification setup

This version lets a researcher manage email notification settings inside the website.

Go to:

Researcher Dashboard → Email notification settings

The page supports:

- Sender email
- Recipient email
- Gmail app password
- Admin registration notification switch

Recommended test settings:

- Sender email: easonhanyichen@gmail.com
- Recipient email: easonhanyichen@gmail.com
- SMTP server: smtp.gmail.com
- Port: 587
- TLS: enabled

Important:

- Use a Gmail app password, not the normal Gmail login password.
- The app password is saved in the local SQLite database for this demo version.
- The saved app password is never displayed back on the settings page.
- Leaving the app password field blank keeps the existing saved app password.
- Ticking “Clear saved app password” removes it.

When a new admin/course coordinator account is created successfully, enabled researchers receive an email notification showing the new admin username, domain, and registration time.

For a production system, the app password should be moved to a secure secret manager or encrypted storage instead of plain SQLite storage.
