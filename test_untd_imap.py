#!/usr/bin/env python3
"""
United Online (Juno) IMAP Connection Test
Tests the actual United Online infrastructure that Juno uses.
"""

import imaplib
import socket
import ssl
import time

def test_imap_connection(server, port, email, password, use_ssl=True):
    """Test IMAP connection and login"""
    try:
        print(f"  Testing {server}:{port} (SSL: {use_ssl})...")
        
        if use_ssl:
            imap = imaplib.IMAP4_SSL(server, port, timeout=10)
        else:
            imap = imaplib.IMAP4(server, port, timeout=10)
        
        # Try to login
        imap.login(email, password)
        
        # If we get here, login was successful
        print(f"  🎉 SUCCESS! Connected to {server}:{port}")
        print(f"     Email: {email}")
        print(f"     Server: {server}")
        print(f"     Port: {port}")
        print(f"     SSL: {use_ssl}")
        
        # Get server capabilities
        try:
            capabilities = imap.capabilities
            print(f"     Capabilities: {len(capabilities)} features")
        except:
            pass
        
        # List mailboxes
        try:
            status, mailboxes = imap.list()
            if status == 'OK':
                print(f"     Mailboxes found: {len(mailboxes)}")
                for mailbox in mailboxes[:3]:  # Show first 3
                    print(f"       - {mailbox.decode('utf-8', errors='ignore')}")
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

def test_untd_infrastructure():
    """Test United Online infrastructure for IMAP services"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    
    print("🚀 Testing United Online Infrastructure for Juno Email")
    print("=" * 60)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print(f"🏢 Infrastructure: United Online (untd.com)")
    print("-" * 60)
    
    # Test servers based on MX records and common patterns
    servers_to_test = [
        # Based on MX records
        "mail.untd.com",
        "mx.dca.untd.com", 
        "mx.vgs.untd.com",
        
        # Common IMAP patterns for untd.com
        "imap.untd.com",
        "imap.mail.untd.com",
        "pop.untd.com",
        "pop3.untd.com",
        
        # Try the MX servers directly as IMAP servers
        "mx1.untd.com",
        "mx2.untd.com",
        
        # Legacy Juno patterns that might still work
        "imap.juno.com",
        "mail.juno.com",
        "pop.juno.com",
        
        # Try some other common patterns
        "webmail.untd.com",
        "secure.untd.com",
        "secureimap.untd.com"
    ]
    
    successful_connections = []
    
    for i, server in enumerate(servers_to_test, 1):
        print(f"\n[{i}/{len(servers_to_test)}] Testing {server}")
        
        # Test both SSL (993) and non-SSL (143) ports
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
    
    return successful_connections

def test_pop3_alternative():
    """Test POP3 as alternative to IMAP"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    
    print("\n🔄 Testing POP3 as alternative to IMAP...")
    print("-" * 60)
    
    pop_servers = [
        "mail.untd.com",
        "pop.untd.com", 
        "pop3.untd.com",
        "pop.juno.com",
        "pop3.juno.com"
    ]
    
    for server in pop_servers:
        print(f"\nTesting POP3 on {server}")
        for port in [995, 110]:  # SSL POP3, then non-SSL POP3
            use_ssl = (port == 995)
            try:
                print(f"  Testing {server}:{port} (SSL: {use_ssl})...")
                
                if use_ssl:
                    import poplib
                    pop = poplib.POP3_SSL(server, port, timeout=10)
                else:
                    pop = poplib.POP3(server, port, timeout=10)
                
                pop.user(email)
                pop.pass_(password)
                
                print(f"  🎉 POP3 SUCCESS! Connected to {server}:{port}")
                print(f"     Email: {email}")
                print(f"     Server: {server}")
                print(f"     Port: {port}")
                print(f"     SSL: {use_ssl}")
                
                # Get message count
                try:
                    num_messages = len(pop.list()[1])
                    print(f"     Messages in mailbox: {num_messages}")
                except:
                    pass
                
                pop.quit()
                return True
                
            except Exception as e:
                print(f"  ❌ POP3 failed: {e}")
    
    return False

if __name__ == "__main__":
    start_time = time.time()
    
    print("🔍 Testing United Online Infrastructure for Juno Email")
    print("This will test the actual servers that Juno uses for email")
    print("=" * 60)
    
    # Test IMAP first
    imap_success = test_untd_infrastructure()
    
    # If IMAP fails, try POP3
    pop3_success = False
    if not imap_success:
        pop3_success = test_pop3_alternative()
    
    end_time = time.time()
    
    print("\n" + "=" * 60)
    print("📊 FINAL RESULTS")
    print("=" * 60)
    
    if imap_success:
        print(f"✅ SUCCESS! Found {len(imap_success)} working IMAP configuration(s):")
        for config in imap_success:
            print(f"   Server: {config['server']}:{config['port']} (SSL: {config['ssl']})")
        
        print(f"\n🎯 RECOMMENDED IMAP CONFIGURATION:")
        best_config = imap_success[0]
        print(f"   IMAP Server: {best_config['server']}")
        print(f"   Port: {best_config['port']}")
        print(f"   Security: {'SSL/TLS' if best_config['ssl'] else 'None (not recommended)'}")
        print(f"   Username: franklin.benjamin@juno.com")
        print(f"   Password: AZERTY")
        
    elif pop3_success:
        print("✅ SUCCESS! Found working POP3 configuration!")
        print("   Note: POP3 is an alternative to IMAP but has limitations")
        print("   POP3 downloads emails to your device and may not sync across devices")
        
    else:
        print("❌ No working email configurations found.")
        print("\n🔍 Troubleshooting suggestions:")
        print("   1. Verify the email address and password are correct")
        print("   2. Check if the account is active at webmail.juno.com")
        print("   3. Try logging in through the web interface first")
        print("   4. Contact Juno/United Online support for email settings")
        print("   5. Check if the account requires app-specific passwords")
        print("   6. Verify that IMAP/POP3 access is enabled for the account")
    
    print(f"\n⏱️  Total testing time: {end_time - start_time:.2f} seconds")
