from modules.corruption_checker import main_checker

pm = main_checker.detect_pm()

pm.check_sys_corruption(userPassword="Herocraft", verbose=True)