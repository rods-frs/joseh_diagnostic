import logging
from core.logging import configure_logging, debug_mode
from mainApp import JosehApp

configure_logging()
main_logger = logging.getLogger("MAIN")

#flags
debug_mode_flag = True
if debug_mode_flag: 
    main_logger.info("DEBUG mode flag is active")
    debug_mode()

JosehApp().run()
