from flask import Flask

from config import SECRET_KEY
from database import close_db, init_db
from auth import register_auth_routes
from routes import register_main_routes

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.teardown_appcontext(close_db)

register_auth_routes(app)
register_main_routes(app)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
