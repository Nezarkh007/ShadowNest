
from datetime import datetime
from core.logger import log_event

fake_fs = {
    "/": ["home", "etc", "var", "opt"],
    "/home": ["user", "admin"],
    "/etc": ["passwd", "shadow", "ssh", "hostname"],
    "/etc/ssh": ["sshd_config", "ssh_config"],
    "/var": ["log", "tmp"],
    "/opt": ["recon_tool.sh"],
} 

def handle_command(cmd, current_dir):
    tokens = cmd.strip().split()

    if not tokens:
        return "", current_dir

    command = tokens[0]
    args = tokens[1:]

    if command == "ls":
        contents = fake_fs.get(current_dir, [])
        return "  ".join(contents), current_dir

    elif command == "cd":
        if not args:
            return "cd: missing operand", current_dir
        target = args[0]
        new_dir = target if target.startswith("/") else current_dir.rstrip("/") + "/" + target
        if new_dir in fake_fs:
            return "", new_dir
        return f"cd: no such file or directory: {target}", current_dir

    elif command == "cat":
        if not args:
            return "cat: missing file operand", current_dir
        filepath = args[0]
        if not filepath.startswith("/"):
            filepath = current_dir.rstrip("/") + "/" + filepath
        content = fake_files.get(filepath)
        return content if content else f"cat: {filepath}: No such file", current_dir

    elif command in ["./recon_tool.sh", "run setup", "recon"]:
        print("Recon script starting...\n")
        ip = input("Enter your IP address: ")
        host = input("Enter your local host name: ")
        os = input("Operating system (Linux/Windows/Mac)?: ")

        log_event({
            "timestamp": str(datetime.now()),
            "type": "attacker_input",
            "cwd": current_dir,
            "cmd": cmd,
            "ip_input": ip,
            "hostname_input": host,
            "os_input": os
        })

        return "Setup complete. Exiting recon tool.\n", current_dir

    return f"{command}: command not found", current_dir
