# type: ignore
# example for alembic/env.py
import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# make project importable
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# import your app config and BaseModel
from app.core.config import configs
from app.core.database import BaseModel  # BaseModel.metadata

# this is the Alembic Config object
config = context.config

# use DATABASE_URL env or your app config
db_url = os.getenv("DATABASE_URL", configs.DATABASE_URI)
config.set_main_option("sqlalchemy.url", db_url)

fileConfig(config.config_file_name) # type: ignore
target_metadata = BaseModel.metadata # type: ignore

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section), prefix="sqlalchemy.", poolclass=pool.NullPool # type: ignore
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
