import base64
import dns.message
import requests

domain = "google.com"
query = dns.message.make_query(domain, "A")
encoded_query = base64.urlsafe_b64encode(query.to_wire()).decode()

url = f"https://192.168.56.1:4433/dns-query?dns={encoded_query}"
headers = {
    "Accept": "application/dns-message"
}

response = requests.get(url, headers=headers, verify=False)

if response.status_code == 200:
    dns_response = dns.message.from_wire(response.content)
    for answer in dns_response.answer:
        print(answer.to_text())
else:
    print(f"Failed: {response.status_code} - {response.text}")
