from subprocess import run
from shutil import which
from core.sys_backend_template import BackendTemplate
import re

class FedoraBack(BackendTemplate):

    def _check_sys_corruption_command(self) -> list:
        command = ["sudo","-S","rpm", "-Va"]
        return command

    def _check_for_sys_corruption(self) -> list | None:
        path_list = []
        forbidden_flags = ["c", "d"] #filters documents and config files 
        pattern = r"(?P<flags>[.\w]{9})\s+(?P<additional_flag>.)\s(?P<path>\S+)"
        if self.sys_corruption_output:
            for line in self.sys_corruption_output.stdout.splitlines():
                match = re.search(pattern, line)
                if match:
                    flags = str(match.group("flags"))
                    add_flag = str(match.group("additional_flag"))
                    if add_flag not in forbidden_flags and ("5" in flags or "S" in flags):
                        path = match.group("path")
                        path_list.append(path)
            self.path_list = path_list
            return path_list if path_list else None

    def _repair_corrupted_packages(self) -> bool | None:
        for path in self.path_list:
            rpm_query = run(["rpm", "-qf", path], capture_output=True, text=True)
            package_name = rpm_query.stdout.splitlines()
            package_name = package_name[0]
            try:
                run(["sudo", "-S", "dnf", "-Sy", package_name], text=True, capture_output=True)
            except Exception as e:
                pass


def detect_pm():
    if which("dnf"):
        return FedoraBack()