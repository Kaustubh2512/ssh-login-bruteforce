# SSH Login Brute Forcing

A simple Python script that tries a list of passwords against an SSH server to find a valid login.

## How it works

1. Reads passwords one by one from `sshloginpasswords.txt`.
2. Tries each password to log in to the SSH server (`127.0.0.1`) as the given username.
3. Stops when a valid password is found, or when a connection error occurs.

## Requirements

- Python 3
- Install dependencies:

```bash
pip install pwntools paramiko
```

## Files

| File | Purpose |
| --- | --- |
| `sshloginbruteforcing.py` | The brute force script |
| `sshloginpasswords.txt` | List of passwords to try (one per line) |

## Configuration

Edit the top of `sshloginbruteforcing.py`:

| Variable | Default | Description |
| --- | --- | --- |
| `host` | `127.0.0.1` | SSH server address |
| `username` | `notroot` | Username to attack |

## Usage

```bash
python sshloginbruteforcing.py
```

## Output example

```
[1] Attempting password: '123'
[X] Invalid password!
[2] Attempting password: 'password'
[X] Invalid password!
[3] Attempting password: 'admin'
[>] Valid password found: 'admin'
```

## Add your own passwords

Open `sshloginpasswords.txt` and add one password per line.

## Disclaimer

Use this only on systems you own or have explicit permission to test. Unauthorized brute forcing is illegal.
