# app/db.py
from pgvector.psycopg import register_vector
from psycopg_pool import ConnectionPool

from app.config import settings

# One shared pool of connections. register_vector teaches psycopg
# how to send and receive pgvector values (numpy arrays).
pool = ConnectionPool(
    settings.database_url,
    min_size=1,
    max_size=5,
    configure=register_vector,
    open=False,
)