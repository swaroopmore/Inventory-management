from logging.config import fileConfig

from alembic import context

from app.database import engine, Base
import app.models  # Register all SQLAlchemy models


# Alembic configuration
config = context.config


# Configure Python logging from alembic.ini
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Connect Alembic to SQLAlchemy model metadata
target_metadata = Base.metadata


# -------------------------------
# OFFLINE MIGRATION
# -------------------------------

def run_migrations_offline():

    url = engine.url.render_as_string(hide_password=False)

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True
    )

    with context.begin_transaction():
        context.run_migrations()


# -------------------------------
# ONLINE MIGRATION
# -------------------------------

def run_migrations_online():

    with engine.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True
        )

        with context.begin_transaction():
            context.run_migrations()


# -------------------------------
# EXECUTION
# -------------------------------

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()