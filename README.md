# Async Dir Scanner [gocat]

A lightweight, fast asynchronous directory and file brute-forcer built with Python and `aiohttp`.

## Installation

```bash
git clone https://github.com/Nikola-Prljic/gocat
cd YOUR_REPO_NAME
pip install -r requirements.txt
```

## Usage

```bash
python gocat.py -u http://example.com -w wordlist.txt -t 20 -x php html txt
```

### Options
* `-u, --url`: Target base URL (required)
* `-w, --wordlist`: Path to the wordlist file (required)
* `-t, --threads`: Number of concurrent requests (default: `10`)
* `-x, --extensions`: Optional file extensions to append (with or without leading dots)

## Disclaimer
This tool is intended for educational purposes and authorized security testing only.
