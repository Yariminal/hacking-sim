#!/usr/bin/env python3
"""
Simple HTTP server for testing the Hacking Sim game.
This allows the Game.html file to load JSON files without CORS issues.
"""

import http.server
import socketserver
import os
import sys

def main():
    PORT = 8000
    
    # Change to the directory containing this script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Create a simple HTTP server
    Handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"Server started at http://localhost:{PORT}")
            print(f"Open your browser and go to: http://localhost:{PORT}/Game.html")
            print("Press Ctrl+C to stop the server")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"Port {PORT} is already in use. Try a different port:")
            print(f"python run_server.py --port {PORT + 1}")
        else:
            print(f"Error starting server: {e}")

if __name__ == "__main__":
    main() 