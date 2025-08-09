import dns.message  # used to create and parse dns queries and responses
import dns.query  # used to send dns queries over udp or tcp
import dns.rdatatype  # provides constants for dns record types
from dns.message import Message

ROOT_SERVERS = [
    "198.41.0.4",  # a.root-servers.net
    "170.247.170.2",  # b.root-servers.net
    "192.33.4.12",  # c.root-servers.net
    "199.7.91.13",  # d.root-servers.net
    "192.203.230.10"  # e.root-servers.net
]


def resolve(domain: str, record_type: str = "A") -> Message:  # record type 'A' is ipv4
    query = dns.message.make_query(domain, record_type)  # create a dns query for a given record type
    response = None

    for root_server in ROOT_SERVERS:  # loop through the root servers and send dns query using udp
        try:
            response = dns.query.udp(query, root_server, timeout=3)

            if response.answer:
                return response
            break  # exit loop once received successful response
        except dns.exception.Timeout:
            continue

    # follow the chain to authoritative nameservers
    while True:
        if not response:
            raise Exception("No response from root servers")

        ns_records = []

        for rrset in response.additional:  # dns server refers to another dns server with ip in additional
            if rrset.rdtype == dns.rdatatype.A:
                ns_records.append(str(rrset[0]))  # add ip in ns records array

        if not ns_records:
            raise Exception("No nameservers found")

        for ns in ns_records:  # query each nameserver ip for response
            try:
                response = dns.query.udp(query, ns, timeout=3)

                if response.answer:
                    return response
                break
            except dns.exception.Timeout:
                continue



