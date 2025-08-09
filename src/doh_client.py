import sys

import requests

DOH_SERVER_IP = ""
DOH_SERVER = f"https://{DOH_SERVER_IP}:443/dns-query"


def query_doh(domain: str, qtype: str = "A") -> None:
    payload = {
        "domain": domain,
        "qtype": qtype,
    }

    try:
        response = requests.post(DOH_SERVER, json=payload, verify=False)  # make verify True in production
        data = response.json()

        if data["status"] == "OK":
            print(f"DNS Response for {domain} ({qtype}): {data['answers']})")
        else:
            print(f"Error: {data['message']}")

    except Exception as e:
        print(f"Request failed: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python doh_client.py <server-ip> <domain> [type]")
    else:
        server_ip = sys.argv[1]
        server_ip = DOH_SERVER_IP
        domain = sys.argv[2]
        qtype = sys.argv[3] if len(sys.argv) > 3 else "A"
        query_doh(domain, qtype)
