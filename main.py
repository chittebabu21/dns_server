import ssl
from aiohttp import web
from src.doh_server import handle_doh


def main():
    ssl_context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    ssl_context.load_cert_chain(certfile="certs/server.crt", keyfile="certs/server.key")

    app = web.Application()  # create aiohttp web application
    app.router.add_get("*", "/dns-query", handler=handle_doh)  # registers route
    web.run_app(app, port=4433, ssl_context=ssl_context)  # start the server on a non-standard https port


if __name__ == "__main__":
    main()
