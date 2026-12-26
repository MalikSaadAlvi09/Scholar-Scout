"""Keep test settings and database writes outside the running application."""
import tempfile
from pathlib import Path
import backend.config as settings

_test_dir = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
settings.ENV_FILE = Path(_test_dir.name) / ".env"
settings.config.database_path = str(Path(_test_dir.name) / "tests.db")
settings.config.llm_api_keys = ["dummy-ai"]
settings.config.llm_api_key = "dummy-ai"
settings.config.search_api_key = "dummy-search"
settings.config.search_provider = "tavily"
