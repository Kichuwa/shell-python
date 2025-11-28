import sys,os
from pathlib import Path


def type_cmd(cmd):
    if cmd in commands:
        print(f"{cmd} is a shell builtin")
        return
    
    paths = os.environ.get("PATH", "").split(os.pathsep)
    for path in paths:
        file_path = Path(path) / cmd
        if file_path.is_file() and os.access(file_path, os.X_OK):
            print(f"{cmd} is {file_path}")
            return
        
    print(f"{cmd}: not found")


commands = {
    "exit": lambda: sys.exit(0),
    "echo": lambda *args: print(" ".join(args)),
    "type": type_cmd
}


def main():
    while True:
        sys.stdout.write("$ ")
        sys.stdout.flush()
        
        command_with_args = input().split()
        command = command_with_args[0]

        if not command in commands:
            print(f"{command}: command not found")
            continue

        commands[command](*command_with_args[1:])


if __name__ == "__main__":
    main()
