#!/usr/bin/env python3
"""
Comprehensive Juno Email Connection Test
Tests all possible configurations and provides detailed diagnostics.
"""

import imaplib
import socket
import ssl
import time
import sys

def test_dns_resolution():
    """Test DNS resolution for various Juno domains"""
    print("🔍 DNS Resolution Test")
    print("=" * 50)
    
    domains_to_test = [
        "juno.com",
        "imap.juno.com", 
        "mail.juno.com",
        "pop.juno.com",
        "smtp.juno.com",
        "webmail.juno.com",
        "untd.com",
        "mail.untd.com",
        "imap.untd.com"
    ]
    
    resolved_domains = []
    
    for domain in domains_to_test:
        try:
            ip = socket.gethostbyname(domain)
            print(f"✅ {domain} -> {ip}")
            resolved_domains.append(domain)
        except socket.gaierror as e:
            print(f"❌ {domain} -> DNS resolution failed: {e}")
    
    return resolved_domains

def test_port_connectivity(host, port, timeout=5):
    """Test if a port is open"""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except:
        return False

def test_imap_login(server, port, email, password, use_ssl=True):
    """Test IMAP login"""
    try:
        if use_ssl:
            imap = imaplib.IMAP4_SSL(server, port, timeout=10)
        else:
            imap = imaplib.IMAP4(server, port, timeout=10)
        
        imap.login(email, password)
        print(f"  🎉 LOGIN SUCCESS! {server}:{port}")
        
        # Get basic info
        try:
            capabilities = imap.capabilities
            print(f"     Capabilities: {len(capabilities)} features")
        except:
            pass
        
        try:
            status, mailboxes = imap.list()
            if status == 'OK':
                print(f"     Mailboxes: {len(mailboxes)} folders")
        except:
            pass
        
        imap.logout()
        return True
        
    except imaplib.IMAP4.error as e:
        print(f"  ❌ LOGIN FAILED: {e}")
        return False
    except Exception as e:
        print(f"  ❌ CONNECTION FAILED: {e}")
        return False

def test_pop3_login(server, port, email, password, use_ssl=True):
    """Test POP3 login"""
    try:
        import poplib
        if use_ssl:
            pop = poplib.POP3_SSL(server, port, timeout=10)
        else:
            pop = poplib.POP3(server, port, timeout=10)
        
        pop.user(email)
        pop.pass_(password)
        print(f"  🎉 POP3 LOGIN SUCCESS! {server}:{port}")
        
        try:
            num_messages = len(pop.list()[1])
            print(f"     Messages in mailbox: {num_messages}")
        except:
            pass
        
        pop.quit()
        return True
        
    except Exception as e:
        print(f"  ❌ POP3 FAILED: {e}")
        return False

def comprehensive_juno_test():
    """Comprehensive test of all Juno email configurations"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    
    print("🚀 Comprehensive Juno Email Connection Test")
    print("=" * 60)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print("=" * 60)
    
    # Step 1: DNS Resolution Test
    print("\n📡 Step 1: DNS Resolution Test")
    print("-" * 40)
    resolved_domains = test_dns_resolution()
    
    if not resolved_domains:
        print("\n❌ CRITICAL: No domains resolved!")
        print("This suggests either:")
        print("1. Network connectivity issues")
        print("2. DNS server problems") 
        print("3. Juno domains may be down or changed")
        return False
    
    # Step 2: Port Connectivity Test
    print(f"\n🔌 Step 2: Port Connectivity Test")
    print("-" * 40)
    
    # Test common email ports on resolved domains
    email_ports = [143, 993, 110, 995, 25, 465, 587]
    open_ports = {}
    
    for domain in resolved_domains:
        open_ports[domain] = []
        print(f"\nTesting {domain}:")
        for port in email_ports:
            if test_port_connectivity(domain, port):
                open_ports[domain].append(port)
                print(f"  ✅ Port {port} is open")
            else:
                print(f"  ❌ Port {port} is closed")
    
    # Step 3: IMAP/POP3 Login Tests
    print(f"\n🔐 Step 3: Email Login Tests")
    print("-" * 40)
    
    successful_configs = []
    
    for domain, ports in open_ports.items():
        print(f"\nTesting {domain}:")
        
        # Test IMAP ports
        for port in ports:
            if port == 993:  # SSL IMAP
                if test_imap_login(domain, port, email, password, use_ssl=True):
                    successful_configs.append({
                        'type': 'IMAP',
                        'server': domain,
                        'port': port,
                        'ssl': True
                    })
            elif port == 143:  # Non-SSL IMAP
                if test_imap_login(domain, port, email, password, use_ssl=False):
                    successful_configs.append({
                        'type': 'IMAP', 
                        'server': domain,
                        'port': port,
                        'ssl': False
                    })
            elif port == 995:  # SSL POP3
                if test_pop3_login(domain, port, email, password, use_ssl=True):
                    successful_configs.append({
                        'type': 'POP3',
                        'server': domain,
                        'port': port,
                        'ssl': True
                    })
            elif port == 110:  # Non-SSL POP3
                if test_pop3_login(domain, port, email, password, use_ssl=False):
                    successful_configs.append({
                        'type': 'POP3',
                        'server': domain, 
                        'port': port,
                        'ssl': False
                    })
    
    # Step 4: Results Summary
    print(f"\n📊 Step 4: Final Results")
    print("=" * 60)
    
    if successful_configs:
        print(f"🎉 SUCCESS! Found {len(successful_configs)} working configuration(s):")
        print()
        
        for i, config in enumerate(successful_configs, 1):
            print(f"[{i}] {config['type']} Configuration:")
            print(f"    Server: {config['server']}")
            print(f"    Port: {config['port']}")
            print(f"    Security: {'SSL/TLS' if config['ssl'] else 'None'}")
            print(f"    Username: {email}")
            print(f"    Password: {password}")
            print()
        
        print("💡 RECOMMENDED SETTINGS FOR YOUR EMAIL CLIENT:")
        best_config = successful_configs[0]
        print(f"   Email Type: {best_config['type']}")
        print(f"   Server: {best_config['server']}")
        print(f"   Port: {best_config['port']}")
        print(f"   Security: {'SSL/TLS' if best_config['ssl'] else 'None'}")
        print(f"   Username: {email}")
        print(f"   Password: {password}")
        
        return True
    else:
        print("❌ NO WORKING CONFIGURATIONS FOUND")
        print()
        print("🔍 DIAGNOSTIC SUMMARY:")
        print(f"   Domains resolved: {len(resolved_domains)}")
        print(f"   Open ports found: {sum(len(ports) for ports in open_ports.values())}")
        print()
        
        if not resolved_domains:
            print("❌ DNS ISSUE: No domains could be resolved")
            print("   - Check your internet connection")
            print("   - Try using different DNS servers (8.8.8.8, 1.1.1.1)")
            print("   - Juno domains may be down or changed")
        elif sum(len(ports) for ports in open_ports.values()) == 0:
            print("❌ NETWORK ISSUE: No email ports are open")
            print("   - Check firewall settings")
            print("   - Try from a different network")
            print("   - Juno email servers may be down")
        else:
            print("❌ AUTHENTICATION ISSUE: Ports are open but login fails")
            print("   - Verify email address: franklin.benjamin@juno.com")
            print("   - Verify password: AZERTY")
            print("   - Account may be inactive or suspended")
            print("   - IMAP/POP3 access may be disabled")
            print("   - Try logging in at webmail.juno.com first")
        
        return False

def main():
    """Main function"""
    start_time = time.time()
    
    try:
        success = comprehensive_juno_test()
        
        end_time = time.time()
        print(f"\n⏱️  Total testing time: {end_time - start_time:.2f} seconds")
        
        if success:
            print("\n🎉 Email configuration test completed successfully!")
            sys.exit(0)
        else:
            print("\n😞 Email configuration test failed.")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
