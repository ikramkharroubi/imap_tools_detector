#!/usr/bin/env python3
"""
Specific IMAP Connection Tester for franklin.benjamin@juno.com
Tests various IMAP configurations until a successful connection is found.
"""

import imaplib
import socket
import ssl
import dns.resolver
import time

def test_imap_connection(server, port, email, password, use_ssl=True):
    """Test IMAP connection and login"""
    try:
        print(f"  Testing {server}:{port} (SSL: {use_ssl})...")
        
        if use_ssl:
            # SSL connection
            imap = imaplib.IMAP4_SSL(server, port, timeout=10)
        else:
            # Non-SSL connection
            imap = imaplib.IMAP4(server, port, timeout=10)
        
        # Try to login
        imap.login(email, password)
        
        # If we get here, login was successful
        print(f"  ✅ SUCCESS! Connected to {server}:{port}")
        print(f"     Email: {email}")
        print(f"     Server: {server}")
        print(f"     Port: {port}")
        print(f"     SSL: {use_ssl}")
        
        # Get server capabilities
        try:
            capabilities = imap.capabilities
            print(f"     Capabilities: {capabilities}")
        except:
            pass
        
        # List mailboxes
        try:
            status, mailboxes = imap.list()
            if status == 'OK':
                print(f"     Mailboxes found: {len(mailboxes)}")
                for mailbox in mailboxes[:5]:  # Show first 5
                    print(f"       - {mailbox.decode('utf-8', errors='ignore')}")
                if len(mailboxes) > 5:
                    print(f"       ... and {len(mailboxes) - 5} more")
        except:
            pass
        
        imap.logout()
        return True
        
    except imaplib.IMAP4.error as e:
        print(f"  ❌ IMAP Error: {e}")
        return False
    except socket.timeout:
        print(f"  ❌ Connection timeout")
        return False
    except socket.gaierror as e:
        print(f"  ❌ DNS Error: {e}")
        return False
    except Exception as e:
        print(f"  ❌ Connection failed: {e}")
        return False

def check_port_open(host, port):
    """Quick check if port is open"""
    try:
        with socket.create_connection((host, port), timeout=5):
            return True
    except:
        return False

def find_mx_records(domain):
    """Get MX records for domain"""
    try:
        answers = dns.resolver.resolve(domain, 'MX')
        mx_records = sorted([(r.preference, str(r.exchange).strip('.')) for r in answers])
        return [mx for _, mx in mx_records]
    except Exception as e:
        print(f"  No MX records found: {e}")
        return []

def test_juno_imap():
    """Test IMAP connection for franklin.benjamin@juno.com"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    domain = "juno.com"
    
    print(f"🔍 Testing IMAP connection for {email}")
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print(f"🌐 Domain: {domain}")
    print("-" * 60)
    
    # Get MX records
    print("📡 Getting MX records...")
    mx_records = find_mx_records(domain)
    if mx_records:
        print(f"  MX Records found: {mx_records}")
    else:
        print("  No MX records found")
    
    # Generate IMAP server candidates
    candidates = []
    
    # Juno-specific patterns (Juno is owned by United Online)
    juno_candidates = [
        "imap.juno.com",
        "mail.juno.com", 
        "imap.mail.juno.com",
        "pop.juno.com",
        "pop3.juno.com",
        "juno.com",
        "webmail.juno.com",
        "secure.juno.com",
        "imaps.juno.com"
    ]
    
    # Add MX-based patterns
    for mx in mx_records:
        mx_root = ".".join(mx.split('.')[-2:])  # Get root domain
        juno_candidates.extend([
            f"imap.{mx_root}",
            f"mail.{mx_root}",
            f"imap.mail.{mx_root}",
            mx  # Use MX record directly
        ])
    
    # Common IMAP patterns
    common_patterns = [
        f"imap.{domain}",
        f"mail.{domain}",
        f"imap.mail.{domain}",
        f"pop.{domain}",
        f"pop3.{domain}",
        domain
    ]
    
    candidates = juno_candidates + common_patterns
    
    # Remove duplicates while preserving order
    seen = set()
    unique_candidates = []
    for candidate in candidates:
        if candidate not in seen:
            seen.add(candidate)
            unique_candidates.append(candidate)
    
    print(f"\n🎯 Testing {len(unique_candidates)} IMAP server candidates...")
    print("=" * 60)
    
    successful_connections = []
    
    for i, server in enumerate(unique_candidates, 1):
        print(f"\n[{i}/{len(unique_candidates)}] Testing {server}")
        
        # Try both SSL (993) and non-SSL (143) ports
        for port in [993, 143]:
            use_ssl = (port == 993)
            
            # First check if port is open
            if check_port_open(server, port):
                print(f"  Port {port} is open, testing IMAP connection...")
                
                if test_imap_connection(server, port, email, password, use_ssl):
                    successful_connections.append({
                        'server': server,
                        'port': port,
                        'ssl': use_ssl
                    })
                    print(f"  🎉 FOUND WORKING CONFIGURATION!")
                    print(f"     Use this configuration in your email client:")
                    print(f"     Server: {server}")
                    print(f"     Port: {port}")
                    print(f"     SSL/TLS: {use_ssl}")
                    print(f"     Username: {email}")
                    print(f"     Password: {password}")
                    break  # Found working config for this server
            else:
                print(f"  Port {port} is closed or filtered")
        
        # If we found a working connection, we can stop
        if successful_connections:
            break
    
    print("\n" + "=" * 60)
    print("📊 FINAL RESULTS")
    print("=" * 60)
    
    if successful_connections:
        print(f"✅ SUCCESS! Found {len(successful_connections)} working IMAP configuration(s):")
        for config in successful_connections:
            print(f"   Server: {config['server']}:{config['port']} (SSL: {config['ssl']})")
        
        print(f"\n🎯 RECOMMENDED CONFIGURATION:")
        best_config = successful_connections[0]
        print(f"   IMAP Server: {best_config['server']}")
        print(f"   Port: {best_config['port']}")
        print(f"   Security: {'SSL/TLS' if best_config['ssl'] else 'None (not recommended)'}")
        print(f"   Username: {email}")
        print(f"   Password: {password}")
        
    else:
        print("❌ No working IMAP configurations found.")
        print("\n🔍 Troubleshooting suggestions:")
        print("   1. Verify the email address and password are correct")
        print("   2. Check if the account has IMAP access enabled")
        print("   3. Try using POP3 instead of IMAP")
        print("   4. Contact Juno support for IMAP settings")
        print("   5. Check if the account requires app-specific passwords")
    
    return successful_connections

if __name__ == "__main__":
    print("🚀 Juno IMAP Connection Tester")
    print("=" * 60)
    
    start_time = time.time()
    results = test_juno_imap()
    end_time = time.time()
    
    print(f"\n⏱️  Testing completed in {end_time - start_time:.2f} seconds")
    
    if results:
        print("\n🎉 Connection test successful!")
    else:
        print("\n😞 Connection test failed. Please check credentials and try again.")
