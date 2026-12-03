"""Generate/review/exercise a migration only inside a newly created temp tree."""
from pathlib import Path
from tempfile import TemporaryDirectory, gettempdir
import ast
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect
from guide_fixture.orm import Base


def main():
    with TemporaryDirectory(prefix="craig-orm-example-") as directory:
        root = Path(directory).resolve()
        assert root != Path(gettempdir()).resolve() and root.is_relative_to(Path(gettempdir()).resolve())
        config = Config(str(root/"alembic.ini"))
        config.set_main_option("script_location", str(root/"migrations"))
        config.set_main_option("sqlalchemy.url", "sqlite:///"+(root/"fixture.db").as_posix())
        command.init(config, str(root/"migrations"))
        env = '''from alembic import context
from sqlalchemy import engine_from_config, pool
from guide_fixture.orm import Base
config = context.config
connectable = engine_from_config(config.get_section(config.config_ini_section), prefix="sqlalchemy.", poolclass=pool.NullPool)
with connectable.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()
connectable.dispose()
'''
        (root/"migrations/env.py").write_text(env, encoding="utf-8")
        revision = command.revision(config, message="create fixture request", autogenerate=True)
        source = Path(revision.path).read_text(encoding="utf-8")
        tree = ast.parse(source)
        creates = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "create_table"]
        assert len(creates) == 1 and isinstance(creates[0].args[0], ast.Constant) and creates[0].args[0].value == "request"
        command.upgrade(config, "head")
        engine = create_engine(config.get_main_option("sqlalchemy.url"))
        assert "request" in inspect(engine).get_table_names()
        engine.dispose()
        command.check(config)
        command.downgrade(config, "base")
        engine = create_engine(config.get_main_option("sqlalchemy.url"))
        assert "request" not in inspect(engine).get_table_names()
        engine.dispose()
        command.upgrade(config, "head")
        engine = create_engine(config.get_main_option("sqlalchemy.url"))
        assert "request" in inspect(engine).get_table_names()
        engine.dispose()
        assert set(Base.metadata.tables) == {"request"}
        print("PASS: generated revision reviewed, upgrade/check/downgrade/re-upgrade in temporary SQLite only")


if __name__ == "__main__":
    main()
