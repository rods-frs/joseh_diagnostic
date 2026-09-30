from abc import ABC, abstractmethod
from subprocess import run

class BackendTemplate(ABC):

    def check_sys_corruption(self, userPassword:str, verbose:bool):
        try:
            if verbose:
                #insert verbose prints
                self.sys_corruption_output = run(self._check_sys_corruption_command(), input=userPassword+"\n", text=True, capture_output=True)
                self.checker_output = self._check_for_sys_corruption()
                if self.checker_output:
                    status = self._repair_corrupted_packages()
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