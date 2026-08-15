# SSH Login Brute Forcing (v2.0)

An improved SSH login brute force script. This version improves on the original with command-line arguments, better error handling, and a lighter dependency (only `paramiko`, no `pwntools`).

## How it works

1. Reads passwords one by one from a password file (default: `sshloginpasswords.txt`).
2. Tries each password to log in to the SSH server as the given username.
3. Stops when a valid password is found, or when a connection error occurs.

## What's new in v2.0

- Host, username, port, password file, timeout, and delay are now command-line arguments instead of hardcoded values
- Removed the heavy `pwntools` dependency (uses only `paramiko`)
- Handles missing files, empty lists, and connection errors with clear messages
- Skips blank lines in the password file
- Exit codes: `0` on success, `1` if no password works, `130` on Ctrl+C

## Requirements

- Python 3
- Install dependencies:

```bash
pip install paramiko
```

## Files

| File | Purpose |
| --- | --- |
| `sshloginbruteforcing.py` | The brute force script |
| `sshloginpasswords.txt` | List of passwords to try (one per line) |

## Usage

```bash
python sshloginbruteforcing.py <host>
```

## Options

| Option | Default | Description |
| --- | --- | --- |
| `host` | *(required)* | SSH server address |
| `-u, --username` | `notroot` | Username to attack |
| `-p, --port` | `22` | SSH server port |
| `-P, --password-file` | `sshloginpasswords.txt` | File containing passwords (one per line) |
| `-t, --timeout` | `3.0` | Connection timeout in seconds |
| `--delay` | `0.0` | Seconds to wait between attempts |

### Examples

Try the default password list against a local server:

```bash
python sshloginbruteforcing.py 127.0.0.1 -u notroot
```

Use a custom password list, port, and delay:

```bash
python sshloginbruteforcing.py 192.168.1.10 -u admin -P wordlist.txt --delay 1
```

## Output example

```
[*] Target: notroot@127.0.0.1:22 (11 passwords)
[1] Trying password: '123'
[X] Invalid password: '123'
[2] Trying password: 'password'
[X] Invalid password: 'password'
[3] Trying password: 'admin'
[+] VALID PASSWORD FOUND: 'admin'
```

## Add your own passwords

Open `sshloginpasswords.txt` (or pass `-P` with your own file) and add one password per line.

## Disclaimer

Use this only on systems you own or have explicit permission to test. Unauthorized brute forcing is illegal.
