#!/usr/bin/env python3
"""
Simple HTTP Server for PathForge Frontend
Serves static files from the frontend directory
"""

import http.server
import socketserver
import os
from pathlib import Path

# Configuration
PORT = 8000
DIRECTORY = Path(__file__).parent / "frontend"

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)

    def end_headers(self):
        # Add CORS headers for development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_GET(self):
        # Handle root path - serve index.html
        if self.path == '/':
            self.path = '/index.html'
        return super().do_GET()

def main():
    print("🚀 Starting PathForge Frontend Server...")
    print(f"📁 Serving files from: {DIRECTORY}")
    print(f"🌐 Server will be available at: http://localhost:{PORT}")
    print("💡 Make sure the backend server is running on port 8001")
    print("Press Ctrl+C to stop the server\n")

    # Change to the frontend directory
    os.chdir(DIRECTORY)

    try:
        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            print("✅ Server started successfully!")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main()