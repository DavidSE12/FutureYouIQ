import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'futureyouiq.db')
SECRET_KEY = 'futureyouiq-local-secret'
ADMIN_CODE = 'GHOST'
RESEARCHER_CODE = 'MARY'

MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
MAIL_PORT = int(os.environ.get('MAIL_PORT', '587'))
MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in {'1', 'true', 'yes', 'on'}
MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER', 'easonhanyichen@gmail.com')
MAIL_DEFAULT_RECIPIENT = os.environ.get('MAIL_DEFAULT_RECIPIENT', 'easonhanyichen@gmail.com')
