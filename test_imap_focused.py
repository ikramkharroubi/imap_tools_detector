#!/usr/bin/env python3
"""
Focused IMAP Test for Juno Email
Try different IMAP configurations to get IMAP working.
"""

import imaplib
import socket
import ssl
import time

def test_imap_connection(server, port, email, password, use_ssl=True, starttls=False):
    """Test IMAP connection with various options"""
    try:
        print(f"  Testing {server}:{port} (SSL: {use_ssl}, STARTTLS: {starttls})...")
        
        if use_ssl:
            imap = imaplib.IMAP4_SSL(server, port, timeout=15)
        else:
            imap = imaplib.IMAP4(server, port, timeout=15)
        
        # Try STARTTLS if requested and not using SSL
        if starttls and not use_ssl:
            try:
                imap.starttls()
                print(f"    ✅ STARTTLS successful")
            except Exception as e:
                print(f"    ⚠️  STARTTLS failed: {e}")
        
        # Try to login
        imap.login(email, password)
        
        # If we get here, login was successful
        print(f"  🎉 IMAP SUCCESS! Connected to {server}:{port}")
        print(f"     Email: {email}")
        print(f"     Server: {server}")
        print(f"     Port: {port}")
        print(f"     SSL: {use_ssl}")
        print(f"     STARTTLS: {starttls}")
        
        # Get server capabilities
        try:
            capabilities = imap.capabilities
            print(f"     Capabilities: {len(capabilities)} features")
            if b'IMAP4REV1' in capabilities:
                print(f"     ✅ IMAP4 Rev1 supported")
            if b'STARTTLS' in capabilities:
                print(f"     ✅ STARTTLS supported")
        except:
            pass
        
        # List mailboxes
        try:
            status, mailboxes = imap.list()
            if status == 'OK':
                print(f"     📁 Mailboxes found: {len(mailboxes)}")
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

def test_imap_configurations():
    """Test various IMAP configurations"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    
    print("🔍 Focused IMAP Testing for Juno Email")
    print("=" * 50)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print("-" * 50)
    
    # Test configurations based on what we know works for POP3
    test_configs = [
        # Try the same servers that work for POP3
        {"server": "mail.juno.com", "port": 993, "ssl": True, "starttls": False, "desc": "mail.juno.com SSL IMAP"},
        {"server": "mail.juno.com", "port": 143, "ssl": False, "starttls": True, "desc": "mail.juno.com STARTTLS IMAP"},
        {"server": "mail.juno.com", "port": 143, "ssl": False, "starttls": False, "desc": "mail.juno.com Plain IMAP"},
        
        {"server": "pop.juno.com", "port": 993, "ssl": True, "starttls": False, "desc": "pop.juno.com SSL IMAP"},
        {"server": "pop.juno.com", "port": 143, "ssl": False, "starttls": True, "desc": "pop.juno.com STARTTLS IMAP"},
        
        # Try other servers we found
        {"server": "smtp.juno.com", "port": 993, "ssl": True, "starttls": False, "desc": "smtp.juno.com SSL IMAP"},
        {"server": "smtp.juno.com", "port": 143, "ssl": False, "starttls": True, "desc": "smtp.juno.com STARTTLS IMAP"},
        
        # Try common alternatives
        {"server": "imap.juno.com", "port": 993, "ssl": True, "starttls": False, "desc": "imap.juno.com SSL"},
        {"server": "imap.juno.com", "port": 143, "ssl": False, "starttls": True, "desc": "imap.juno.com STARTTLS"},
        
        # Try United Online infrastructure
        {"server": "mail.untd.com", "port": 993, "ssl": True, "starttls": False, "desc": "mail.untd.com SSL IMAP"},
        {"server": "mail.untd.com", "port": 143, "ssl": False, "starttls": True, "desc": "mail.untd.com STARTTLS IMAP"},
    ]
    
    successful_configs = []
    
    for i, config in enumerate(test_configs, 1):
        print(f"\n[{i}/{len(test_configs)}] {config['desc']}")
        
        # First check if port is open
        if check_port_open(config['server'], config['port']):
            print(f"  Port {config['port']} is open, testing IMAP...")
            
            if test_imap_connection(
                config['server'], 
                config['port'], 
                email, 
                password, 
                use_ssl=config['ssl'],
                starttls=config['starttls']
            ):
                successful_configs.append({
                    'server': config['server'],
                    'port': config['port'],
                    'ssl': config['ssl'],
                    'starttls': config['starttls'],
                    'desc': config['desc']
                })
                print(f"  🎉 FOUND WORKING IMAP CONFIGURATION!")
                print(f"     Use this configuration in your email client:")
                print(f"     Server: {config['server']}")
                print(f"     Port: {config['port']}")
                print(f"     SSL/TLS: {config['ssl']}")
                print(f"     STARTTLS: {config['starttls']}")
                print(f"     Username: {email}")
                print(f"     Password: {password}")
                break  # Found working config, can stop
        else:
            print(f"  Port {config['port']} is closed or filtered")
    
    return successful_configs

def main():
    """Main function"""
    start_time = time.time()
    
    print("🚀 Focused IMAP Testing for Juno Email")
    print("Testing various IMAP configurations to find working setup")
    print("=" * 60)
    
    successful_configs = test_imap_configurations()
    
    end_time = time.time()
    
    print("\n" + "=" * 60)
    print("📊 IMAP TEST RESULTS")
    print("=" * 60)
    
    if successful_configs:
        print(f"🎉 SUCCESS! Found {len(successful_configs)} working IMAP configuration(s):")
        print()
        
        for i, config in enumerate(successful_configs, 1):
            print(f"[{i}] {config['desc']}")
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
        print("❌ No working IMAP configurations found.")
        print("\n🔍 Analysis:")
        print("   - IMAP ports (143, 993) may be blocked or not available")
        print("   - Juno may only support POP3 for this account")
        print("   - IMAP access may need to be enabled separately")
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
