import logging
import subprocess
import threading

from core.logging import configure_logging, debug_mode
from getters.temperature import get_temp_history
from getters.clock import get_clock_history

configure_logging()
main_logger = logging.getLogger("MAIN")

#flags
debug_mode = False
if debug_mode: debug_mode()

get_clock_history(times=10)