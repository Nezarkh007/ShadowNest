
# ShadowNest

*A fake Linux terminal that logs intruders who try to interact with it.*

---

## What It Does

This project creates a fake command-line interface (CLI) in Python that mimics a real Linux terminal. It fools attackers or curious users into thinking they have shell access, while secretly logging all their actions (commands, typing, timestamps). It can also trigger alerts for specific commands and show fake files or outputs to enhance realism.

---

## Goal

Trick, monitor, and understand attacker behavior — ideal for local deception or red/blue team training.

---

## How to Run

1. **Clone this repository:**

    ```bash
    git clone https://github.com/Nezarkh007/ShadowNest.git
    cd ShadowNest
    ```

2. **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3. **Configure Email Alerts (Important!):**

    Before running the honeypot, open the file `core/alert.py` and update the following variables near the top:

    ```python
    # === CONFIG ===
    EMAIL_SENDER = "your_email@gmail.com"              # Your Gmail address used to send alerts
    EMAIL_PASSWORD = "your_app_password_here"          # Your Gmail App Password (not your normal password)
    EMAIL_RECEIVER = "receiver_email@example.com"      # Email address where alerts will be sent
    ```

    > ⚠️ **Note:** You **must** enable Two-Factor Authentication (2FA) on your Gmail account and create an [App Password](https://support.google.com/accounts/answer/185833) to use here.  
    > Do **not** use your normal Gmail password.

4. **Run the honeypot:**

    ```bash
    python main.py
    ```

---

## Project Structure

```
honeypot-cli/
├── main.py
├── core/
│   ├── commands.py  
│   ├── logger.py
│   └── alert.py     
├── logs/
│   └── session_01.json
├── README.md
└── requirements.txt
```
## License

This project, **ShadowNest**, is protected under a strict proprietary license. Usage is **limited to personal use or academic use by cybersecurity students for educational purposes only**.

**Commercial, governmental, or any profit-generating use is strictly prohibited without explicit prior written permission from the author.**

For full license details, please see the [`LICENSE`](./LICENSE.txt) file.

---

## Contact for Licensing

If you wish to use this software outside the permitted scope, you must contact the author to request a license agreement:

**Nezar Khorri**  
Email: nezar.khourri@gmail.com

---

**By using this software, you agree to comply with all license terms. Unauthorized use may result in legal action.**


