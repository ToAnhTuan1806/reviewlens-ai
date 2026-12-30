from pathlib import Path

from alembic.config import Config
from alembic.script import ScriptDirectory


def test_alembic_config_loads_without_business_migrations():
    backend_root = Path(__file__).resolve().parents[1]
    alembic_ini = backend_root / "alembic.ini"
    assert alembic_ini.exists()

    cfg = Config(str(alembic_ini))
    cfg.set_main_option("script_location", str(backend_root / "alembic"))
    script = ScriptDirectory.from_config(cfg)
    assert list(script.walk_revisions()) == []
