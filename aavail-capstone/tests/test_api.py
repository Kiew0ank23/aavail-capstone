import importlib.util
import sys
from pathlib import Path


def test_app_imports_from_api_directory(monkeypatch):
    repo_root = Path(__file__).resolve().parents[1]
    api_dir = repo_root / "api"

    monkeypatch.chdir(api_dir)
    sys.path = [p for p in sys.path if p not in {"", str(api_dir), str(repo_root)}]

    for name in ["app", "src", "src.logger"]:
        sys.modules.pop(name, None)

    spec = importlib.util.spec_from_file_location("app", api_dir / "app.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert module.app is not None
