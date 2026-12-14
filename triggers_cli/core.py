import logging
import importlib
from pathlib import Path

LOGGER = logging.getLogger()
TRIGGERS_PATH = Path(__file__).parent / "triggers"

def run(trigger_file_path: Path):
    trigger = importlib.import_module(f"triggers_cli.triggers.{trigger_file_path.stem}")
    trigger.main()

def run_all():
    LOGGER.info(f"Loading and running all triggers from {TRIGGERS_PATH}.")
    finished = 0
    for trigger_file_path in TRIGGERS_PATH.iterdir():
        if trigger_file_path.is_file() and trigger_file_path.suffix == ".py":
            trigger = importlib.import_module(f"triggers_cli.triggers.{trigger_file_path.stem}")
            trigger.main()
            finished += 1
    LOGGER.info(f"Successfully triggered {finished} TTPs.")