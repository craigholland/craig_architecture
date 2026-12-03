"""Exercise UUID schema and data retention only in a disposable SQLite tree.

This explicit command generates and inspects a revision, upgrades it, checks a
small data-preserving schema change, then destroys and recreates only its own
temporary schema. Importing this module performs none of those operations.
"""

from pathlib import Path
from tempfile import TemporaryDirectory, gettempdir
import ast
from uuid import uuid4

from alembic import command
from alembic.config import Config
from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import String, create_engine, inspect, select

from guide_fixture.orm import Base, RequestNoteRow, RequestRow


def main() -> None:
    """Generate and execute only a temporary demonstration migration.

    Returns:
        None; prints PASS after all schema and identity assertions succeed.

    Raises:
        AssertionError: Generated operations, schema or retained UUIDs differ.
        Exception: Alembic or SQLAlchemy cannot complete a disposable operation.

    Side Effects:
        Creates a new temporary directory and SQLite database, runs migrations
        and removes that directory on exit. No caller-supplied URL is accepted.
    """
    with TemporaryDirectory(prefix="craig-orm-example-") as directory:
        root = Path(directory).resolve()
        assert root != Path(gettempdir()).resolve() and root.is_relative_to(Path(gettempdir()).resolve())
        config = Config(str(root/"alembic.ini"))
        config.set_main_option("script_location", str(root/"migrations"))
        config.set_main_option("sqlalchemy.url", "sqlite:///"+(root/"fixture.db").as_posix())
        command.init(config, str(root/"migrations"))
        env = '''"""Run only this disposable migration environment."""
from alembic import context
from sqlalchemy import engine_from_config, pool
from guide_fixture.orm import Base
config = context.config
connectable = engine_from_config(config.get_section(config.config_ini_section), prefix="sqlalchemy.", poolclass=pool.NullPool)
try:
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata, compare_type=True)
        with context.begin_transaction():
            context.run_migrations()
finally:
    connectable.dispose()
'''
        (root/"migrations/env.py").write_text(env, encoding="utf-8")
        revision = command.revision(config, message="create fixture UUID records", autogenerate=True)
        source = Path(revision.path).read_text(encoding="utf-8")
        tree = ast.parse(source)
        creates = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "create_table"]
        assert len(creates) == 2
        assert {n.args[0].value for n in creates if isinstance(n.args[0], ast.Constant)} == {"request", "request_note"}
        command.upgrade(config, "head")
        engine = create_engine(config.get_main_option("sqlalchemy.url"))
        try:
            info = inspect(engine)
            for name in ("request", "request_note"):
                assert info.get_pk_constraint(name)["constrained_columns"] == ["uid"]
            request_uid, note_uid = uuid4(), uuid4()
            assert request_uid != note_uid
            with engine.begin() as connection:
                connection.execute(RequestRow.__table__.insert().values(uid=request_uid, reference="migration-ref", status="queued"))
                connection.execute(RequestNoteRow.__table__.insert().values(uid=note_uid, request_uid=request_uid, text="retained"))
                operations = Operations(MigrationContext.configure(connection))
                operations.alter_column("request", "reference", new_column_name="reference_legacy", existing_type=String(80))
                operations.alter_column("request", "reference_legacy", new_column_name="reference", existing_type=String(80))
                assert connection.execute(select(RequestRow.__table__.c.uid)).scalar_one() == request_uid
                assert connection.execute(select(RequestNoteRow.__table__.c.uid, RequestNoteRow.__table__.c.request_uid)).one() == (note_uid, request_uid)
            command.check(config)
            # Destructive reset below is limited to the newly created fixture.
            command.downgrade(config, "base")
            assert not {"request", "request_note"} & set(inspect(engine).get_table_names())
            command.upgrade(config, "head")
            assert {"request", "request_note"} <= set(inspect(engine).get_table_names())
            command.check(config)
        finally:
            engine.dispose()
        assert set(Base.metadata.tables) == {"request", "request_note"}
        print("PASS: generated UUID schema, retained UUIDs through column rename, drift checks and disposable reset")


if __name__ == "__main__":
    main()
