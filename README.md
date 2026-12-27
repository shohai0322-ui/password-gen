# password-gen

Simple Python CLI tool that generates secure random passwords using the `secrets` module.

## Features
- Custom password length (default: 12)
- Uppercase letters, digits, and symbols
- Generate multiple passwords at once

## Usage

Interactive mode:
python3 generator.py

CLI flags:
python3 generator.py -l 16 -c 3
python3 generator.py -l 14 --no-symbols
## Installation

### Через pipx
pipx install git+https://github.com/shohai0322-ui/password-gen.git

### Из локальной папки
pipx install -e .

## Usage (pipx)
password-gen -l 16 -c 2


