import logging

def configure_logging():
    global main_logger, temp_logger, clock_logger, th_tester_logger, cf_tester_logger

    universal_formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s",datefmt="%Y-%m-%d %H:%M:%S")
    universal_handler = logging.StreamHandler()
    universal_handler.setFormatter(universal_formatter)

    main_logger = logging.getLogger("MAIN")
    main_logger.setLevel(logging.INFO)
    main_formatter = logging.Formatter("[MAIN] %(message)s")
    main_handler = logging.StreamHandler()
    main_handler.setFormatter(main_formatter) 
    main_logger.addHandler(main_handler)  

    temp_logger = logging.getLogger("TEMP")
    temp_logger.setLevel(logging.INFO)
    temp_logger.addHandler(logging.FileHandler("core/logs/temp.log"))
    temp_logger.addHandler(universal_handler)
    temp_logger.propagate = False

    clock_logger = logging.getLogger("CLOCK")
    clock_logger.setLevel(logging.INFO)
    clock_logger.addHandler(logging.FileHandler("core/logs/clock.log"))
    clock_logger.addHandler(universal_handler)
    clock_logger.propagate = False

    th_screen_logger = logging.getLogger("thScreen")
    th_screen_logger.setLevel(logging.INFO)
    th_screen_logger.addHandler(logging.FileHandler("core/logs/thscreen.log"))
    th_screen_logger.addHandler(universal_handler)
    th_screen_logger.propagate = False

    th_tester_logger = logging.getLogger("thTester")
    th_tester_logger.setLevel(logging.INFO)
    th_tester_logger.addHandler(logging.FileHandler("core/logs/thtester.log"))
    th_tester_logger.addHandler(universal_handler)
    th_tester_logger.propagate = False

    cf_tester_logger = logging.getLogger("cfTester")
    cf_tester_logger.setLevel(logging.INFO)
    cf_tester_logger.addHandler(logging.FileHandler("core/logs/cftester.log"))
    cf_tester_logger.addHandler(universal_handler)
    cf_tester_logger.propagate = False


def debug_mode():
    main_logger.setLevel(logging.DEBUG)
    temp_logger.setLevel(logging.DEBUG)
    clock_logger.setLevel(logging.DEBUG)
    th_tester_logger.setLevel(logging.DEBUG)
    cf_tester_logger.setLevel(logging.DEBUG)