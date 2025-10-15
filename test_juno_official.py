#!/usr/bin/env python3
"""
Official Juno IMAP Connection Test
Tests the official Juno IMAP server configuration.
"""

import imaplib
import socket
import ssl
import time

def test_juno_official_imap():
    """Test official Juno IMAP configuration"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    server = "imap.juno.com"
    port = 993
    
    print("🚀 Testing Official Juno IMAP Configuration")
    print("=" * 50)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print(f"🌐 Server: {server}")
    print(f"🔌 Port: {port}")
    print(f"🔒 SSL/TLS: Yes")
    print("-" * 50)
    
    # Test 1: Check if port is open
    print("🔍 Step 1: Checking if port 993 is open...")
    try:
        with socket.create_connection((server, port), timeout=10):
            print("✅ Port 993 is open and accessible")
    except Exception as e:
        print(f"❌ Port 993 is closed or filtered: {e}")
        return False
    
    # Test 2: Test IMAP connection
    print("\n🔍 Step 2: Testing IMAP SSL connection...")
    try:
        imap = imaplib.IMAP4_SSL(server, port, timeout=15)
        print("✅ SSL connection established successfully")
        
        # Test 3: Try login
        print("\n🔍 Step 3: Testing login with credentials...")
        try:
            imap.login(email, password)
            print("🎉 SUCCESS! Login successful!")
            print(f"   Email: {email}")
            print(f"   Server: {server}:{port}")
            print(f"   Authentication: ✅ Verified")
            
            # Test 4: Get server info
            print("\n🔍 Step 4: Getting server information...")
            try:
                # Get capabilities
                capabilities = imap.capabilities
                print(f"   Server capabilities: {len(capabilities)} features")
                if b'IMAP4REV1' in capabilities:
                    print("   ✅ IMAP4 Rev1 supported")
                if b'STARTTLS' in capabilities:
                    print("   ✅ STARTTLS supported")
                if b'AUTH=PLAIN' in capabilities:
                    print("   ✅ PLAIN authentication supported")
                
                # List mailboxes
                status, mailboxes = imap.list()
                if status == 'OK':
                    print(f"   📁 Mailboxes found: {len(mailboxes)}")
                    for i, mailbox in enumerate(mailboxes[:5]):  # Show first 5
                        mailbox_str = mailbox.decode('utf-8', errors='ignore')
                        print(f"      {i+1}. {mailbox_str}")
                    if len(mailboxes) > 5:
                        print(f"      ... and {len(mailboxes) - 5} more mailboxes")
                
                # Get INBOX status
                status, messages = imap.status('INBOX', '(MESSAGES)')
                if status == 'OK':
                    print(f"   📬 INBOX status: {messages[0].decode('utf-8')}")
                
            except Exception as e:
                print(f"   ⚠️  Could not get server info: {e}")
            
            # Test 5: Test folder access
            print("\n🔍 Step 5: Testing folder access...")
            try:
                imap.select('INBOX')
                print("   ✅ INBOX access successful")
                
                # Get message count
                status, data = imap.search(None, 'ALL')
                if status == 'OK':
                    message_count = len(data[0].split())
                    print(f"   📧 Total messages in INBOX: {message_count}")
                
            except Exception as e:
                print(f"   ⚠️  Could not access INBOX: {e}")
            
            # Logout
            imap.logout()
            print("\n✅ Logout successful")
            
            # Final success message
            print("\n" + "=" * 50)
            print("🎉 IMAP CONNECTION TEST SUCCESSFUL!")
            print("=" * 50)
            print("📋 WORKING CONFIGURATION:")
            print(f"   Email: {email}")
            print(f"   Password: {password}")
            print(f"   IMAP Server: {server}")
            print(f"   IMAP Port: {port}")
            print(f"   Security: SSL/TLS")
            print(f"   Authentication: Username/Password")
            print("\n💡 You can now use these settings in your email client!")
            
            return True
            
        except imaplib.IMAP4.error as e:
            print(f"❌ Login failed: {e}")
            print("\n🔍 Possible reasons:")
            print("   1. Incorrect email address or password")
            print("   2. Account is locked or suspended")
            print("   3. IMAP access is disabled for this account")
            print("   4. Account requires app-specific password")
            return False
            
    except socket.timeout:
        print("❌ Connection timeout - server may be slow or unreachable")
        return False
    except socket.gaierror as e:
        print(f"❌ DNS resolution failed: {e}")
        return False
    except ssl.SSLError as e:
        print(f"❌ SSL connection failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def test_alternative_configurations():
    """Test alternative IMAP configurations if official fails"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    
    print("\n🔄 Testing alternative configurations...")
    print("-" * 50)
    
    # Alternative configurations to try
    alternatives = [
        {"server": "imap.juno.com", "port": 143, "ssl": False, "desc": "Juno IMAP (non-SSL)"},
        {"server": "mail.juno.com", "port": 993, "ssl": True, "desc": "Juno Mail (SSL)"},
        {"server": "mail.juno.com", "port": 143, "ssl": False, "desc": "Juno Mail (non-SSL)"},
        {"server": "pop.juno.com", "port": 995, "ssl": True, "desc": "Juno POP3 (SSL)"},
        {"server": "pop.juno.com", "port": 110, "ssl": False, "desc": "Juno POP3 (non-SSL)"},
    ]
    
    for i, config in enumerate(alternatives, 1):
        print(f"\n[{i}] Testing {config['desc']}")
        print(f"    Server: {config['server']}:{config['port']} (SSL: {config['ssl']})")
        
        try:
            if config['ssl']:
                imap = imaplib.IMAP4_SSL(config['server'], config['port'], timeout=10)
            else:
                imap = imaplib.IMAP4(config['server'], config['port'], timeout=10)
            
            imap.login(email, password)
            print(f"    ✅ SUCCESS! {config['desc']} works!")
            imap.logout()
            return True
            
        except Exception as e:
            print(f"    ❌ Failed: {e}")
    
    return False

if __name__ == "__main__":
    start_time = time.time()
    
    # Test official configuration first
    success = test_juno_official_imap()
    
    # If official fails, try alternatives
    if not success:
        print("\n" + "=" * 50)
        print("🔄 Official configuration failed, trying alternatives...")
        print("=" * 50)
        success = test_alternative_configurations()
    
    end_time = time.time()
    
    print(f"\n⏱️  Total testing time: {end_time - start_time:.2f} seconds")
    
    if success:
        print("\n🎉 IMAP connection test completed successfully!")
    else:
        print("\n😞 All IMAP connection attempts failed.")
        print("\n🔍 Troubleshooting suggestions:")
        print("   1. Verify email address: franklin.benjamin@juno.com")
        print("   2. Verify password: AZERTY")
        print("   3. Check if account is active at webmail.juno.com")
        print("   4. Contact Juno support for IMAP access")
        print("   5. Try using webmail interface instead")
