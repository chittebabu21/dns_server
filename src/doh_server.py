import base64  # used to decode get requests
import dns.message
from aiohttp import web  # used to build async http server to handle doh requests
from .dns_resolver import resolve


async def handle_doh(request: web.Request) -> web.Response:
    if request.method == "POST":
        body = await request.read()  # read raw dns query
    elif request.method == "GET":
        dns_param = request.rel_url.query.get("dns")  # extract dns

        if not dns_param:
            return web.Response(status=400)

        body = base64.urlsafe_b64decode(dns_param + "==")  # decode dns query
    else:
        return web.Response(status=405)  # return 405 not allowed http status if neither get or post

    dns_query = dns.message.from_wire(body)  # parse raw binary message

    # extract qname and qtype from query
    qname = dns_query.question[0].name.to_text()
    qtype = dns.rdatatype.to_text(dns_query.question[0].rdtype)

    try:
        response = resolve(qname, qtype)  # recursively resolve dns
        wire = response.to_wire()  # convert back to raw binary format
        return web.Response(body=wire, content_type="application/dns-message")  # return doh response
    except dns.exception.DNSException as e:
        return web.Response(status=500, text=f"DNS resolution failed for {qname}: {str(e)}")

