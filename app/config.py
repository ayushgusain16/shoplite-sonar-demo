"""Application settings.

PLANTED ISSUES: secrets and passwords written directly in code,
debug switched on, and a payment URL that uses plain http.
"""

DEBUG = True

SECRET_KEY = "f8a9s7d6f5a4s3d2f1-shoplite-super-secret"

DB_USER = "admin"
DB_PASSWORD = "Admin@12345"

DATABASE_PATH = "shoplite.db"

PAYMENT_GATEWAY_URL = "http://payments.example.com/api/charge"
