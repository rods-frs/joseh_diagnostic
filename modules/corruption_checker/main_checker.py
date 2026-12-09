from subprocess import run
from shutil import which
from core.sys_backend_template import BackendTemplate
import re

class FedoraBack(BackendTemplate):

    def _check_sys_corruption_command(self) -> list:
        command = ["sudo","-S","rpm", "-Va"]
        return command

    def _check_for_sys_corruption(self) -> list | None:
        print("Checkpoint 2.1 - Running detection")
        path_list = []
        forbidden_add_flags = ["d"] #filters documents and config files 
        pattern = r"(?P<flags>[.\w]{9})\s+(?P<additional_flag>.)\s(?P<path>\S+)"
        if self.sys_corruption_output:
            print("Checkpoint 2.2 - Output detected")
            for line in self.sys_corruption_output.stdout.splitlines():
                match = re.search(pattern, line)
                if match:
                    print("Checkpoint 3.1 - pattern match")
                    flags = str(match.group("flags"))
                    add_flags = str(match.group("additional_flag"))
                    #check if theres a forbidden additional flag in the additional flags and if the flags are important
                    if not any(add_flag in f_flags for add_flag in add_flags for f_flags in forbidden_add_flags) and ("5" in flags or "S" in flags):
                        print("Checkpoint 3.2 - important flag detected")
                        path = match.group("path")
                        path_list.append(path)
            self.path_list = path_list
            print("Checkpoint 4 - returning path_list")
            return path_list if path_list else None

    def _repair_corrupted_packages(self) -> bool | None:
        print("Checkpoint 5 - Starting the repair")
        for path in self.path_list:
            print(f"Checkpoint 6.1 - Getting the program name from path {path}")
            rpm_query = run(["rpm", "-qf", path], capture_output=True, text=True)
            package_name = rpm_query.stdout.splitlines()
            package_name = package_name[0]
            print(f"Checkpoint 6.2 - Program name: {package_name}")
            try:
                print(f"Checkpoint 7 - Reinstalling program {package_name}")
                results = run(["sudo", "-S", "dnf", "-Sy", package_name], input=self.user_password+"\n",text=True, capture_output=True)
                print(results.stdout)
            except Exception as e:
                print(e)
        print("Done!")


def detect_pm():
    if which("dnf"):
        return FedoraBack()