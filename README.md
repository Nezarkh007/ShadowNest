# 🕷️ ShadowNest

<div align="center">

### Deceive. Observe. Understand.

**A Python-based interactive terminal honeypot designed for cybersecurity research, threat observation, and defensive deception.**

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Cybersecurity](https://img.shields.io/badge/Domain-Cybersecurity-111111?style=for-the-badge)](https://github.com/Nezarkh007/ShadowNest)
[![Honeypot](https://img.shields.io/badge/Security-Honeypot-8B0000?style=for-the-badge)](https://github.com/Nezarkh007/ShadowNest)
[![License](https://img.shields.io/badge/License-Proprietary-C5A059?style=for-the-badge)](./LICENSE.txt)

[![Source Available](https://img.shields.io/badge/Source-Available-blue.svg)](./LICENSE.txt)
[![Commercial Use](https://img.shields.io/badge/Commercial_Use-Restricted-red.svg)](./LICENSE.txt)
[![Redistribution](https://img.shields.io/badge/Redistribution-Prohibited-red.svg)](./LICENSE.txt)
[![Author](https://img.shields.io/badge/Author-Nezar_Khorri-black.svg)](https://github.com/Nezarkh007)

</div>

---

## 📖 Overview

**ShadowNest** is a Python-based cybersecurity honeypot that simulates a Linux command-line environment to observe and analyze potentially suspicious user interactions.

By presenting a simulated terminal, ShadowNest creates a controlled deception environment where researchers can study interaction patterns, command sequences, and suspicious behavior.

The project combines terminal emulation, activity logging, command simulation, and automated email alerts to provide an accessible introduction to defensive cybersecurity and deception technology.

> Sometimes, understanding a threat begins with observing its behavior.

---

## ⚡ Core Features

| Feature | Description |
| :--- | :--- |
| Linux Terminal Simulation | Provides a simulated Linux command-line environment. |
| Command Emulation | Generates simulated responses to supported commands. |
| Activity Logging | Records terminal interactions for security analysis. |
| Session Tracking | Associates recorded activities with timestamps and session logs. |
| Suspicious Command Detection | Identifies configured commands of security interest. |
| Email Alerts | Sends notifications when configured security events are triggered. |
| Simulated Files | Presents simulated files and command outputs to enhance realism. |
| JSON Logging | Stores structured activity records for subsequent analysis. |
| Modular Architecture | Separates command handling, logging, and alerting components. |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Interaction] --> B[ShadowNest Terminal]
    B --> C[Command Handler]
    C --> D[Simulated Command Response]
    C --> E[Activity Logger]
    C --> F{Configured Alert Trigger}
    F -->|Detected| G[Email Alert System]
    F -->|Not Detected| H[Continue Session]
    E --> I[JSON Session Logs]
    G --> J[Security Notification]
    D --> H
```

ShadowNest is conceptually organized around three primary components:

- **Deception Engine:** Simulates terminal interactions and command responses.
- **Monitoring Engine:** Records session activity and security-relevant events.
- **Alert Engine:** Generates email notifications for configured events.

---

## 🎯 Project Objectives

ShadowNest was developed to explore:

- Cybersecurity deception techniques.
- Honeypot architecture and implementation.
- Attacker behavior analysis.
- Security event monitoring.
- Command-line environment simulation.
- Structured security logging.
- Automated security notifications.
- Python-based defensive security development.

---

## 🛠️ Technology Stack

| Technology | Purpose |
| :--- | :--- |
| Python | Core application development |
| CLI | Interactive terminal environment |
| JSON | Structured session logging |
| SMTP | Email alert delivery |
| Linux Command Simulation | Deception environment |
| Event Monitoring | Security activity observation |

---

## 🚀 Getting Started

### Prerequisites

Before installing ShadowNest, ensure that you have:

- Python installed on your system.
- Git installed on your system.
- Pip package manager.
- A controlled and authorized testing environment.
- A Gmail account with an App Password if email alerts are required.

### 1. Clone the Repository

```bash
git clone https://github.com/Nezarkh007/ShadowNest.git
cd ShadowNest
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Email Alerts

Open the following configuration file:

```text
core/alert.py
```

Locate the email configuration variables:

```python
# === EMAIL CONFIGURATION ===

EMAIL_SENDER = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password_here"
EMAIL_RECEIVER = "receiver_email@example.com"
```

Replace the placeholder values with your own configuration.

To configure Gmail authentication:

1. Enable Two-Step Verification on your Google account.
2. Generate a Google App Password, if available for your account.
3. Use the generated App Password instead of your normal Gmail password.

Official documentation:

[Google App Passwords](https://support.google.com/accounts/answer/185833)

> [!IMPORTANT]
> Never commit real email credentials, passwords, API keys, or authentication tokens to GitHub.
>
> Keep credentials local and use environment variables or a secure secrets manager where possible. Environment-variable support may require changes to the current implementation.

### 5. Launch ShadowNest

```bash
python main.py
```

The simulated terminal will start, allowing authorized users to interact with the honeypot environment.

---

## 📂 Project Structure

```text
ShadowNest/
│
├── main.py                 # Application entry point
│
├── core/
│   ├── commands.py         # Simulated command handling
│   ├── logger.py           # Session and activity logging
│   └── alert.py            # Email notification system
│
├── logs/
│   └── session_01.json     # Example session log
│
├── requirements.txt        # Python dependencies
├── LICENSE.txt             # Proprietary software license
└── README.md               # Project documentation
```

---

## 🔍 Intended Use Cases

ShadowNest is designed for:

- Personal cybersecurity laboratories.
- Honeypot experimentation.
- Defensive cybersecurity research.
- Authorized red-team and blue-team exercises.
- Security awareness demonstrations.
- Attacker behavior analysis in controlled environments.
- Python cybersecurity development.
- Educational network security projects.

---

## 🗺️ Development Roadmap

Potential future improvements:

### Phase I — Core Improvements

- [ ] Extended Linux command simulation.
- [ ] Enhanced virtual filesystem.
- [ ] Improved session management.
- [ ] Advanced logging capabilities.
- [ ] Environment-based credential configuration.
- [ ] Configurable alert rules.

### Phase II — Security Intelligence

- [ ] Interactive security monitoring dashboard.
- [ ] Session behavior classification.
- [ ] AI-assisted activity analysis.
- [ ] Automated security reports.
- [ ] Threat intelligence integration.
- [ ] Suspicious behavior scoring.

### Phase III — Advanced Architecture

- [ ] Modern graphical user interface.
- [ ] Secure centralized log management.
- [ ] Multi-session monitoring.
- [ ] Encrypted log storage.
- [ ] Containerized laboratory deployment.
- [ ] Advanced security analytics.
- [ ] Integration with authorized SIEM environments.

---

## 🔒 Security and Privacy

ShadowNest is an experimental defensive cybersecurity tool.

When operating the software:

- Use isolated and authorized testing environments.
- Do not expose experimental deployments to the public internet without appropriate security review.
- Protect all collected session logs.
- Avoid collecting unnecessary personal or sensitive information.
- Never store authentication credentials in public repositories.
- Establish appropriate data retention policies.
- Comply with applicable cybersecurity and data protection laws.

ShadowNest must not be used for credential theft, unauthorized surveillance, unlawful data collection, or unauthorized access.

---

## ⚠️ Disclaimer

ShadowNest is provided for personal education, independent research, and authorized defensive cybersecurity experimentation.

It is not intended to replace professionally audited security monitoring systems, enterprise honeypots, or production-grade security infrastructure.

The software is provided without guarantees regarding security, detection accuracy, availability, or reliability.

The author is not responsible for unauthorized use, unlawful monitoring, data loss, security incidents, or damages resulting from the operation of the software, to the extent permitted by applicable law.

---

## 🔐 License and Intellectual Property

**Copyright © 2025–2026 Nezar Khorri. All rights reserved.**

ShadowNest is distributed under the **ShadowNest Proprietary Source-Available License — Version 2.0**.

The source code is publicly accessible for inspection, education, and permitted non-commercial use.

Public availability does not constitute a transfer of ownership or unrestricted permission to reproduce, redistribute, or commercially exploit the software.

| Activity | Permission |
| :--- | :---: |
| View source code | ✅ |
| Personal use | ✅ |
| Educational use | ✅ |
| Private non-commercial modifications | ✅ |
| Authorized non-commercial research | ✅ |
| Share the official repository link | ✅ |
| Commercial use | ❌ |
| Selling or reselling | ❌ |
| Enterprise deployment | ❌ |
| Governmental deployment | ❌ |
| Commercial redistribution | ❌ |
| Non-commercial redistribution | ❌ |
| Unauthorized source code reuse | ❌ |
| Unauthorized cloning or rebranding | ❌ |
| Distribution of modified versions | ❌ |
| Unauthorized monetization | ❌ |
| Removal of copyright notices | ❌ |

Restrictions are subject to applicable law, binding platform terms, and separate written authorization from the author.

All intellectual property and commercial exploitation rights owned by the author remain reserved.

For complete licensing conditions, consult the [LICENSE.txt](./LICENSE.txt) file.

**Source-available does not mean open-source.**

---

## 💼 Commercial Licensing

Commercial use, enterprise deployment, resale, redistribution, integration into commercial products, and other additional permissions require prior written authorization.

Commercial licensing opportunities may include:

- Enterprise licensing.
- Professional cybersecurity applications.
- Commercial software integration.
- Research partnerships.
- Authorized distribution agreements.
- Custom development agreements.

For licensing and partnership inquiries:

- **Author:** Nezar Khorri
- **Email:** nezar.khourri@gmail.com
- **GitHub:** [Nezarkh007](https://github.com/Nezarkh007)

---

## 👨‍💻 Author

<div align="center">

### Nezar Khorri

**Independent Developer | Cybersecurity Enthusiast**

Exploring cybersecurity, artificial intelligence, software engineering, automation, and innovative technologies.

[![GitHub](https://img.shields.io/badge/GitHub-Nezarkh007-181717?style=for-the-badge&logo=github)](https://github.com/Nezarkh007)
[![Email](https://img.shields.io/badge/Email-Contact_Me-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:nezar.khourri@gmail.com)

</div>

---

<div align="center">

# SHADOWNEST

**Deception is a defense. Knowledge is an advantage.**

*Observe the threat. Understand the behavior. Strengthen the defense.*

⭐ If you appreciate this project, consider starring the official repository.

Copyright © 2025–2026 Nezar Khorri.

All Rights Reserved.

</div>
