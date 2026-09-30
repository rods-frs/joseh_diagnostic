from subprocess import run
import re

bla = run(["sudo","-S","rpm", "-Va"], capture_output=True, text=True, input="Herocraft\n")
path_list = []
pattern = r"(?P<flags>[.\w]{9})\s+(?P<additional_flag>.)\s(?P<path>\S+)"
if bla:
    forbidden_flags = ["c", "d"] #filters documents and config files 
    for line in bla.stdout.splitlines():
        match = re.search(pattern, line)
        if match:
            flags = str(match.group("flags"))
            add_flag = str(match.group("additional_flag"))
            if add_flag not in forbidden_flags and ("5" in flags or "S" in flags):
                path = match.group("path")
                path_list.append(path)
for item in path_list:
    print(item)

