# Dynamic Micro-Honeypot CLI

*A fake Linux terminal that logs intruders who try to interact with it.*

## What It Does

This project creates a fake command-line interface (CLI) in Python that mimics a real Linux terminal. It is designed to fool attackers or curious users into thinking they have shell access, while secretly logging all their actions (commands, typing, timestamps). It can also optionally trigger alerts for specific commands and show fake files or command outputs to enhance realism.

## Goal

Trick, monitor, and understand attacker behavior—great for local deception or training in red/blue team scenarios.

## How to Run

1.  Clone this repository.
2.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the main script:
    ```bash
    python main.py
    ```

## Project Structure

```
honeypot-cli/
├── main.py
├── core/
│   ├── commands.py  ← fake command logic
│   ├── logger.py
│   └── alert.py     ← optional
├── logs/
│   └── session_01.json
├── README.md
└── requirements.txt
```


