# Python CLI Cybersecurity tookit

A simple Python command-line toolkit for everyday cybersecurity / file / logging / scanning tasks.  
This is a personal / showcase project — mainly intended for demonstrating and showcase — not (yet) a polished production tool.

## Features

Some of the tools included in this CLI:

- `file_checker` — Check files (e.g. existence, extension, maybe content)  
- `log_analyzer` — Parse and analyze log files  
- `password_checker` — Evaluate password strength / common patterns  
- `port_scanner` — Scan open ports on a host  
- (Other small helper scripts / utilities)  

Each of these modules can be run from the main interface or directly (by importing them).

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/ZackDelsnova/cybertoolkit-cli.git
cd cybertoolkit-cli
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
./venv/Scripts/activate # on windows
source venv/bin/activate # on macOS / Linux
```

3. Install dependencies:
```bash
pip install colorama
```

## Usage

Just run the program (in a virtaul environment if one was made)
```bash
python main.py
```

## Demo

<img width="1107" height="583" alt="image" src="https://github.com/user-attachments/assets/10652afa-db38-4c8f-9da5-5bd25f8dc281" />

