from core.commands import handle_command

def main():
    print("Welcome to SecureShell v1.0")
    print("Type 'exit' or 'quit' to leave.\n")

    current_dir = "/"
    while True:
        cmd = input(f"{current_dir} > ").strip()
        if cmd.lower() in ["exit", "quit"]:
            print("Session terminated.")
            break

        response, current_dir = handle_command(cmd, current_dir)
        print(response)

if __name__ == "__main__":
    main()
