import sys

commands = {
    "exit": lambda: sys.exit(0),
    "echo": lambda *args: print(" ".join(args)),
    "type": lambda cmd: print(
        f"{cmd} is a shell builtin" if cmd in commands else f"{cmd}: not found"
    ),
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
