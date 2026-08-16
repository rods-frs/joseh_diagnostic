import logging

from core.logging import configure_logging, debug_mode
from testers.cpu_thermal import start_test as cpu_thermal_tester

configure_logging()
main_logger = logging.getLogger("MAIN")

#flags
debug_mode_flag = False
if debug_mode_flag: 
    main_logger.info("DEBUG mode flag is active")
    debug_mode()

cpu_thermal_tester()
