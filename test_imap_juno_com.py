#!/usr/bin/env python3
"""
Test IMAP with imap.juno.com specifically
Check if imap.juno.com server is working for IMAP connections.
"""

import imaplib
import socket
import ssl
import time
import dns.resolver

def test_dns_resolution():
    """Test DNS resolution for imap.juno.com"""
    print("🔍 DNS Resolution Test for imap.juno.com")
    print("-" * 50)
    
    try:
        # Try different DNS servers
        resolvers_to_try = [
            ("Default DNS", None),
            ("Google DNS", "8.8.8.8"),
            ("Cloudflare DNS", "1.1.1.1"),
            ("Quad9 DNS", "9.9.9.9")
        ]
        
        for resolver_name, dns_server in resolvers_to_try:
            try:
                if dns_server:
                    resolver = dns.resolver.Resolver()
                    resolver.nameservers = [dns_server]
                    answers = resolver.resolve('imap.juno.com', 'A')
                    ips = [str(rdata) for rdata in answers]
                    print(f"✅ {resolver_name} ({dns_server}): {', '.join(ips)}")
                    return ips
                else:
                    ip = socket.gethostbyname('imap.juno.com')
                    print(f"✅ {resolver_name}: {ip}")
                    return [ip]
            except Exception as e:
                print(f"❌ {resolver_name}: {e}")
        
        print("❌ All DNS resolution attempts failed")
        return []
        
    except Exception as e:
        print(f"❌ DNS test failed: {e}")
        return []

def test_port_connectivity(host, port, timeout=10):
    """Test if a port is open"""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception as e:
        return False

def test_imap_connection(server, port, email, password, use_ssl=True, starttls=False):
    """Test IMAP connection with detailed error reporting"""
    try:
        print(f"  Testing {server}:{port} (SSL: {use_ssl}, STARTTLS: {starttls})...")
        
        if use_ssl:
            imap = imaplib.IMAP4_SSL(server, port, timeout=15)
            print(f"    ✅ SSL connection established")
        else:
            imap = imaplib.IMAP4(server, port, timeout=15)
            print(f"    ✅ Plain connection established")
        
        # Try STARTTLS if requested and not using SSL
        if starttls and not use_ssl:
            try:
                imap.starttls()
                print(f"    ✅ STARTTLS successful")
            except Exception as e:
                print(f"    ⚠️  STARTTLS failed: {e}")
        
        # Try to login
        print(f"    🔐 Attempting login...")
        imap.login(email, password)
        print(f"    🎉 LOGIN SUCCESS!")
        
        # Get server capabilities
        try:
            capabilities = imap.capabilities
            print(f"    📋 Server capabilities: {len(capabilities)} features")
            if b'IMAP4REV1' in capabilities:
                print(f"    ✅ IMAP4 Rev1 supported")
            if b'STARTTLS' in capabilities:
                print(f"    ✅ STARTTLS supported")
            if b'AUTH=PLAIN' in capabilities:
                print(f"    ✅ PLAIN authentication supported")
        except Exception as e:
            print(f"    ⚠️  Could not get capabilities: {e}")
        
        # List mailboxes
        try:
            status, mailboxes = imap.list()
            if status == 'OK':
                print(f"    📁 Mailboxes found: {len(mailboxes)}")
                for i, mailbox in enumerate(mailboxes[:3]):  # Show first 3
                    mailbox_str = mailbox.decode('utf-8', errors='ignore')
                    print(f"       {i+1}. {mailbox_str}")
                if len(mailboxes) > 3:
                    print(f"       ... and {len(mailboxes) - 3} more")
        except Exception as e:
            print(f"    ⚠️  Could not list mailboxes: {e}")
        
        # Test INBOX access
        try:
            status, messages = imap.select('INBOX')
            if status == 'OK':
                message_count = len(messages[0].decode('utf-8').split())
                print(f"    📬 INBOX: {message_count} messages")
        except Exception as e:
            print(f"    ⚠️  Could not access INBOX: {e}")
        
        imap.logout()
        print(f"    ✅ Logout successful")
        return True
        
    except imaplib.IMAP4.error as e:
        print(f"    ❌ IMAP Error: {e}")
        return False
    except socket.timeout:
        print(f"    ❌ Connection timeout")
        return False
    except socket.gaierror as e:
        print(f"    ❌ DNS resolution failed: {e}")
        return False
    except ssl.SSLError as e:
        print(f"    ❌ SSL Error: {e}")
        return False
    except Exception as e:
        print(f"    ❌ Connection failed: {e}")
        return False

def test_imap_juno_com():
    """Test IMAP with imap.juno.com specifically"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    server = "imap.juno.com"
    
    print("🚀 Testing IMAP with imap.juno.com")
    print("=" * 50)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print(f"🌐 Server: {server}")
    print("-" * 50)
    
    # Step 1: DNS Resolution
    print("\n📡 Step 1: DNS Resolution")
    print("-" * 30)
    ips = test_dns_resolution()
    
    if not ips:
        print("\n❌ CRITICAL: imap.juno.com cannot be resolved!")
        print("This means:")
        print("1. The domain doesn't exist")
        print("2. DNS servers are blocking it")
        print("3. The server is down")
        return False
    
    # Step 2: Port Connectivity Test
    print(f"\n🔌 Step 2: Port Connectivity Test")
    print("-" * 30)
    
    imap_ports = [993, 143]  # SSL IMAP, then non-SSL IMAP
    open_ports = []
    
    for port in imap_ports:
        print(f"\nTesting port {port}...")
        if test_port_connectivity(server, port):
            open_ports.append(port)
            print(f"  ✅ Port {port} is open and accessible")
        else:
            print(f"  ❌ Port {port} is closed or filtered")
    
    if not open_ports:
        print(f"\n❌ No IMAP ports are open on {server}")
        print("This suggests IMAP is not available on this server")
        return False
    
    # Step 3: IMAP Connection Tests
    print(f"\n🔐 Step 3: IMAP Connection Tests")
    print("-" * 30)
    
    successful_configs = []
    
    for port in open_ports:
        print(f"\n--- Testing Port {port} ---")
        
        if port == 993:  # SSL IMAP
            if test_imap_connection(server, port, email, password, use_ssl=True):
                successful_configs.append({
                    'server': server,
                    'port': port,
                    'ssl': True,
                    'starttls': False
                })
        elif port == 143:  # Non-SSL IMAP
            # Try plain connection first
            if test_imap_connection(server, port, email, password, use_ssl=False, starttls=False):
                successful_configs.append({
                    'server': server,
                    'port': port,
                    'ssl': False,
                    'starttls': False
                })
            else:
                # Try STARTTLS
                print(f"\n  Trying STARTTLS on port {port}...")
                if test_imap_connection(server, port, email, password, use_ssl=False, starttls=True):
                    successful_configs.append({
                        'server': server,
                        'port': port,
                        'ssl': False,
                        'starttls': True
                    })
    
    return successful_configs

def main():
    """Main function"""
    start_time = time.time()
    
    print("🔍 IMAP Test for imap.juno.com")
    print("Testing the specific IMAP server configuration")
    print("=" * 60)
    
    successful_configs = test_imap_juno_com()
    
    end_time = time.time()
    
    print("\n" + "=" * 60)
    print("📊 IMAP TEST RESULTS")
    print("=" * 60)
    
    if successful_configs:
        print(f"🎉 SUCCESS! Found {len(successful_configs)} working IMAP configuration(s):")
        print()
        
        for i, config in enumerate(successful_configs, 1):
            print(f"[{i}] IMAP Configuration:")
            print(f"    Server: {config['server']}")
            print(f"    Port: {config['port']}")
            print(f"    SSL/TLS: {config['ssl']}")
            print(f"    STARTTLS: {config['starttls']}")
            print(f"    Username: franklin.benjamin@juno.com")
            print(f"    Password: AZERTY")
            print()
        
        print("💡 RECOMMENDED IMAP CONFIGURATION:")
        best_config = successful_configs[0]
        print(f"   IMAP Server: {best_config['server']}")
        print(f"   Port: {best_config['port']}")
        print(f"   Security: {'SSL/TLS' if best_config['ssl'] else 'STARTTLS' if best_config['starttls'] else 'None'}")
        print(f"   Username: franklin.benjamin@juno.com")
        print(f"   Password: AZERTY")
        
    else:
        print("❌ No working IMAP configurations found on imap.juno.com")
        print("\n🔍 Analysis:")
        print("   - imap.juno.com may not exist or be accessible")
        print("   - IMAP service may not be running on this server")
        print("   - The server may be blocking connections")
        print("\n💡 Alternative:")
        print("   Use the verified POP3 configuration:")
        print("   - Server: mail.juno.com")
        print("   - Port: 995")
        print("   - Security: SSL/TLS")
        print("   - Username: franklin.benjamin@juno.com")
        print("   - Password: AZERTY")
    
    print(f"\n⏱️  Testing completed in {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()
