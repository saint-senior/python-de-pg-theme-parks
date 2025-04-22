from http.server import BaseHTTPRequestHandler, HTTPServer
 
class MyRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("Handling a GET request")
        self.send_response(200)
        self.send_response("Content-Type", "text/html")
        self.end_headers() 
        self.wfile.write("<h1>message<h1>",encode("utf-8"))

def run(server_class=HTTPServer, handler_class=BaseHTTPRequestHandler):
    server_class = ("localhost", 8000)
    my_server = server_class(server_address, handler_class)
    my_server.serve_forever()

run(handler_class=MyRequestHandler)