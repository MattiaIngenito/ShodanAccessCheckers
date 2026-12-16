import shodan
from ftplib import FTP, error_perm

api = shodan.Shodan("your_shodan_api_key")

def test_ftp_access(host, port=21, timeout=10):
    try:
        with FTP() as ftp:
            ftp.connect(host, port, timeout=timeout)
            ftp.login("anonymous", "ftp@access.test")

            print(f"FTP login successful: {host}")
            #print(f"Server: {ftp.getwelcome()}")

            return True

    except error_perm as e:
        #print(f"FTP login rejected: {e}")
        return False
    except Exception as e:
        #print(f"FTP connection failed: {e}")
        return False


query = input("Enter your Shodan query: ")
results = api.search_cursor(query)
for result in results:
    ip = result.get("ip_str")
    test_ftp_access(ip)
