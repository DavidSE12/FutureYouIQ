# Backend structure

The Flask backend has been refactored from one large `app.py` file into smaller modules grouped by responsibility.

```text
app.py          Application entry point. Creates the Flask app and registers routes.
config.py       Project-level configuration such as database path and secret key.
data.py         Static FutureYOU IQ course, survey, mapping, and checklist definitions.
database.py     SQLite connection, teardown, and database initialisation.
auth.py         Register, login, logout, current-user helper, and role decorators.
routes.py       Main page routes for dashboards, surveys, mappings, results, and admin pages.
services.py     Data-processing logic for survey payloads, heatmaps, infographics, and admin summaries.
exports.py      PDF/PNG export logic for submissions and visual analytics.
utils.py        Small shared helpers such as course choices, labels, and mapping display helpers.
```

Run the project the same way as before:

```bash
python app.py
```
