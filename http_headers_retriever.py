# HTTP-Socket-Explorer
A Python script that demonstrates the low-level HTTP Request-Response cycle using the socket library to retrieve headers and data.
# HTTP Socket Explorer

This project is a low-level Python implementation of a web client. Instead of using high-level libraries, it uses the `socket` library to manually connect to a server, send an HTTP GET request, and parse the response.

## How it Works
1. Creates a TCP socket.
2. Connects to `data.pr4e.org` on port 80.
3. Sends a formatted `HTTP/1.0` GET request.
4. Receives and decodes the server's response headers and content.

## Usage
Run the script using Python:
```bash
python simple_http_request.py
