from core.commands import handle_command
from core.logger import Logger

def main():
    print("Welcome to SecureShell v1.0 (Deceptive Honeypot)")
    print("Type 'exit' or 'quit' to leave.\n")

    logger = Logger()
    current_dir = "/"

    while True:
        try:
            cmd = input(f"{current_dir} > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSession interrupted. Exiting.")
            break

        if cmd.lower() in ["exit", "quit"]:
            print("Session terminated.")
            break
        response, current_dir = handle_command(cmd, current_dir, logger)

        if response:
            print(response)

if __name__ == "__main__":
    main()
