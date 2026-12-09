from logging.config import fileConfig

from alembic import context

from app.database import Base, engine
from app import models  # noqa: F401  (memuat class Matkul ke Base.metadata)

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Alembic membandingkan basis data dengan model-model ini
target_metadata = Base.metadata


# Hanya urus tabel yang punya model (matkul); tabel mahasiswa dan krs dibiarkan
def hanya_tabel_model(name, type_, parent_names):
    if type_ == "table":
        return name in target_metadata.tables
    return True


def run_migrations_offline() -> None:
    context.configure(
        url=engine.url.render_as_string(hide_password=False),
        target_metadata=target_metadata,
        literal_binds=True,
        include_name=hanya_tabel_model,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_name=hanya_tabel_model,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()