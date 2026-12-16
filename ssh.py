import paramiko
import shodan

api = shodan.Shodan("your_shodan_api_key")


def test_ssh_access(host, port=22, timeout=10):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(
            hostname=host,
            port=port,
            username="root",
            password="",
            timeout=timeout,
            auth_timeout=timeout,
            look_for_keys=False,
            allow_agent=False,
        )

        print(f"SSH login successful: root@{host} with empty password")
        #print(f"{GREEN}SSH login successful: root@{host} with empty password{RESET}")
        return True

    except paramiko.AuthenticationException:
        print("SSH authentication rejected")
        #print(f"{RED}SSH authentication rejected: root@{host} with empty password{RESET}")
        return False
    
    except paramiko.SSHException:
        print("SSH connection failed")
        #print(f"{RED}SSH connection failed: root@{host} with empty password{RESET}")
        return False

    except Exception:
        print("Connection failed")
        #print(f"{RED}Connection failed: root@{host} with empty password{RESET}")
        return False

    finally:
        client.close()


query = input("Enter your Shodan query: ")
results = api.search_cursor(query)
for result in results:
    ip = result.get("ip_str")
    test_ssh_access(ip)
