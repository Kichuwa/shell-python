import sys, os

commands = {
    "exit": lambda exit_code: os._exit(int(exit_code)),
    "echo": lambda *args: print(" ".join(args))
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
