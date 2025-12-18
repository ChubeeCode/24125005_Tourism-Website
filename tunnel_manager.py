#!/usr/bin/env python3
"""
Tunnel Service Manager for FastAPI Backend
Supports: ngrok, pinggy.io, and tailscale
"""

import subprocess
import sys
import time
import requests
from typing import Optional

class TunnelManager:
    def __init__(self, service: str = "ngrok", port: int = 8000):
        self.service = service.lower()
        self.port = port
        self.process = None
        self.public_url = None
    
    def start_ngrok(self):
        """Start ngrok tunnel"""
        print(f"🚀 Starting ngrok tunnel on port {self.port}...")
        try:
            # Start ngrok
            self.process = subprocess.Popen(
                ["ngrok", "http", str(self.port)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            # Wait for ngrok to start
            time.sleep(3)
            
            # Get public URL from ngrok API
            try:
                response = requests.get("http://127.0.0.1:4040/api/tunnels")
                tunnels = response.json()["tunnels"]
                self.public_url = tunnels[0]["public_url"]
                print(f"✅ Ngrok tunnel established!")
                print(f"🌐 Public URL: {self.public_url}")
                return self.public_url
            except:
                print("⚠️  Could not get ngrok URL from API. Check http://127.0.0.1:4040")
                return None
                
        except FileNotFoundError:
            print("❌ ngrok not found! Install it from: https://ngrok.com/download")
            print("   Or run: sudo snap install ngrok")
            return None
    
    def start_pinggy(self):
        """Start pinggy.io tunnel"""
        print(f"🚀 Starting pinggy.io tunnel on port {self.port}...")
        print("📋 Copy the URL from the output below:")
        
        try:
            # Start pinggy via SSH
            self.process = subprocess.Popen(
                ["ssh", "-p", "443", "-R0:localhost:" + str(self.port), "a.pinggy.io"],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            # Read output to get URL
            for line in self.process.stdout:
                print(line, end='')
                if "https://" in line:
                    # Extract URL
                    parts = line.split()
                    for part in parts:
                        if part.startswith("https://"):
                            self.public_url = part.strip()
                            print(f"\n✅ Pinggy tunnel established!")
                            print(f"🌐 Public URL: {self.public_url}")
                            break
            
            return self.public_url
            
        except FileNotFoundError:
            print("❌ SSH not found! Make sure OpenSSH client is installed.")
            return None
    
    def start_tailscale(self):
        """Instructions for Tailscale Funnel"""
        print(f"🚀 Setting up Tailscale Funnel on port {self.port}...")
        print("\n📋 Manual steps required:")
        print("1. Install Tailscale: https://tailscale.com/download")
        print("2. Run: tailscale up")
        print("3. Run: tailscale funnel " + str(self.port))
        print("\nYour FastAPI will be accessible via your Tailscale domain.")
        return None
    
    def start(self) -> Optional[str]:
        """Start the selected tunnel service"""
        if self.service == "ngrok":
            return self.start_ngrok()
        elif self.service == "pinggy":
            return self.start_pinggy()
        elif self.service == "tailscale":
            return self.start_tailscale()
        else:
            print(f"❌ Unknown tunnel service: {self.service}")
            print("   Supported: ngrok, pinggy, tailscale")
            return None
    
    def stop(self):
        """Stop the tunnel"""
        if self.process:
            self.process.terminate()
            print("🛑 Tunnel stopped")

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Tunnel manager for FastAPI backend")
    parser.add_argument("--service", choices=["ngrok", "pinggy", "tailscale"], 
                       default="ngrok", help="Tunnel service to use")
    parser.add_argument("--port", type=int, default=8000, 
                       help="Local port to expose")
    
    args = parser.parse_args()
    
    tunnel = TunnelManager(service=args.service, port=args.port)
    
    try:
        public_url = tunnel.start()
        if public_url:
            print(f"\n{'='*60}")
            print(f"🎉 Backend is now publicly accessible!")
            print(f"🌐 URL: {public_url}")
            print(f"📝 Update your frontend to use this URL")
            print(f"{'='*60}\n")
        
        print("Press Ctrl+C to stop the tunnel...")
        
        # Keep running
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down...")
        tunnel.stop()

if __name__ == "__main__":
    main()
