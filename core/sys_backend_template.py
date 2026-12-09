from abc import ABC, abstractmethod
from subprocess import run
import logging

logger = logging.getLogger("cf_tester_logger")

class BackendTemplate(ABC):

    def check_sys_corruption(self, userPassword:str, verbose:bool):
        try:
            if verbose:
                logger.info("Starting corruption checker")
                self.verbose = verbose
                self.user_password = userPassword
                try:
                    logger.debug("Running corruption checker command")
                    self.sys_corruption_output = run(self._check_sys_corruption_command(), input=self.user_password+"\n", text=True, capture_output=True)
                except Exception as e:
                    raise logger.critical(f"Failed to run the corruption checker command: {e}")
                print("Checkpoint 1 - Command was ran.")
                self.checker_output = self._check_for_sys_corruption()
                if self.checker_output:
                    status = self._repair_corrupted_packages()
                    if status: print("Success")
                    else: print("Failed")
                else:
                    print("No corrupted files were detected.")
        except Exception as e:
            pass

    @abstractmethod
    def _check_sys_corruption_command(self) -> list:
        #returns the correct command to check for corruption. Variables between distros or OS's
        pass

    @abstractmethod
    def _check_for_sys_corruption(self) -> list | None:
        #check if the corrupution checker returned a corrupted package and return the packages to re-install. Returns None if nothing is corrupted
        pass

    @abstractmethod
    def _repair_corrupted_packages(self) -> bool:
        #reinstall corrupted packages, return the status: 0 for error, 1 for success
        pass