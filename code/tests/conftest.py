import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


@pytest.fixture()
def example_cfg(tmp_path):
    """Example config with its workdir redirected to a temporary folder."""
    from perspective2.common import load_config
    cfg = load_config(ROOT / "example_data" / "config_example.yaml")
    cfg["paths"]["workdir"] = str(tmp_path / "work")
    return cfg
