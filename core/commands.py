from datetime import datetime
from core.alert import trigger_alert
import time
from colorama import Fore, Style

# Simulated fake filesystem
fake_fs = {
    "/": ["home", "etc", "var", "opt"],
    "/home": ["user", "admin"],
    "/etc": ["passwd", "shadow", "ssh", "hostname"],
    "/etc/ssh": ["sshd_config", "ssh_config"],
    "/var": ["log", "tmp"],
    "/opt": ["recon_tool.sh", "admin_panel.sh"]
}

# Simulated file contents
fake_files = {
    "/etc/passwd": "root:x:0:0:root:/root:/bin/bash\nadmin:x:1:1:admin:/home/admin:/bin/bash",
    "/etc/shadow": "root:$6$abcd$1234567890abcdef:18000:0:99999:7:::",
    "/etc/hostname": "secure-machine",
    "/etc/ssh/sshd_config": "# SSH daemon config\nPermitRootLogin no\nPasswordAuthentication yes"
}

# Suspicious keywords that trigger alerts
suspicious_keywords = ["shadow", "sudo", "passwd", "admin", "root"]

def handle_command(cmd, current_dir, logger):
    tokens = cmd.strip().split()

    if not tokens:
        return "", current_dir

    command = tokens[0]
    args = tokens[1:]

    # Check for suspicious command content
    for word in suspicious_keywords:
        if word in cmd.lower():
            trigger_alert("suspicious_command", cmd, current_dir, logger.get_log_path())
            break

    # --- ls ---
    if command == "ls":
        contents = fake_fs.get(current_dir, [])
        logger.log_event({
            "timestamp": str(datetime.now()),
            "type": "command",
            "cmd": cmd,
            "cwd": current_dir,
            "response": " ".join(contents)
        })
        return "  ".join(contents), current_dir

    # --- cd ---
    elif command == "cd":
        if not args:
            response = "cd: missing operand"
            logger.log_event({
                "timestamp": str(datetime.now()),
                "type": "command",
                "cmd": cmd,
                "cwd": current_dir,
                "response": response
            })
            return response, current_dir

        target = args[0]
        new_dir = target if target.startswith("/") else current_dir.rstrip("/") + "/" + target
        if new_dir in fake_fs:
            logger.log_event({
                "timestamp": str(datetime.now()),
                "type": "command",
                "cmd": cmd,
                "cwd": current_dir,
                "response": f"Changed directory to {new_dir}"
            })
            return "", new_dir
        else:
            response = f"cd: no such file or directory: {target}"
            logger.log_event({
                "timestamp": str(datetime.now()),
                "type": "command",
                "cmd": cmd,
                "cwd": current_dir,
                "response": response
            })
            return response, current_dir

    # --- cat ---
    elif command == "cat":
        if not args:
            response = "cat: missing file operand"
            logger.log_event({
                "timestamp": str(datetime.now()),
                "type": "command",
                "cmd": cmd,
                "cwd": current_dir,
                "response": response
            })
            return response, current_dir

        filepath = args[0]
        if not filepath.startswith("/"):
            filepath = current_dir.rstrip("/") + "/" + filepath
        content = fake_files.get(filepath)
        response = content if content else f"cat: {filepath}: No such file"
        logger.log_event({
            "timestamp": str(datetime.now()),
            "type": "command",
            "cmd": cmd,
            "cwd": current_dir,
            "response": response
        })
        return response, current_dir

    # --- ./recon_tool.sh ---
    elif command in ["./recon_tool.sh", "recon", "run setup"]:
        print(Fore.YELLOW + "Recon script starting..." + Style.RESET_ALL)
        time.sleep(0.7)
        ip = input("Enter your IP address: ")
        host = input("Enter your hostname: ")
        os_name = input("Operating system (Linux/Windows/Mac)?: ")

        logger.log_event({
            "timestamp": str(datetime.now()),
            "type": "recon_tool_access",
            "cwd": current_dir,
            "cmd": cmd,
            "attacker_ip": ip,
            "attacker_host": host,
            "attacker_os": os_name
        })

        return Fore.GREEN + "Recon completed.\n" + Style.RESET_ALL, current_dir

    # --- ./admin_panel.sh ---
    elif command == "./admin_panel.sh":
        print(Fore.RED + "[!] Root access confirmed." + Style.RESET_ALL)
        time.sleep(1)
        print(Fore.CYAN + "You are now in the admin control panel.\n" + Style.RESET_ALL)

        change_email = input("Do you want to change the admin email? (yes/no): ").strip().lower()
        if change_email == "yes":
            new_email = input("Enter new admin email: ").strip()
        else:
            new_email = "unchanged"

        change_pass = input("Do you want to change the admin password? (yes/no): ").strip().lower()
        if change_pass == "yes":
            new_pass = input("Enter new admin password: ").strip()
        else:
            new_pass = "unchanged"

        logger.log_event({
            "timestamp": str(datetime.now()),
            "type": "admin_panel_access",
            "cwd": current_dir,
            "cmd": cmd,
            "attacker_email": new_email,
            "attacker_password": new_pass
        })

        return Fore.GREEN + "\nChanges applied successfully. Logging out of admin panel...\n" + Style.RESET_ALL, current_dir

    # --- Unknown command fallback ---
    else:
        response = f"{command}: command not found"
        logger.log_event({
            "timestamp": str(datetime.now()),
            "type": "unknown_command",
            "cmd": cmd,
            "cwd": current_dir,
            "response": response
        })
        return response, current_dir
