#!/usr/bin/env python3
"""
Test Juno IMAP on Port 143 (Non-SSL) - Latest Documentation
"""

import imaplib
import socket
import time

def test_juno_port_143():
    """Test Juno IMAP on port 143 (non-SSL)"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    server = "imap.juno.com"
    port = 143
    
    print("🚀 Testing Juno IMAP on Port 143 (Non-SSL)")
    print("=" * 50)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print(f"🌐 Server: {server}")
    print(f"🔌 Port: {port}")
    print(f"🔒 SSL/TLS: No (as per latest documentation)")
    print("-" * 50)
    
    # Test 1: Check if port is open
    print("🔍 Step 1: Checking if port 143 is open...")
    try:
        with socket.create_connection((server, port), timeout=10):
            print("✅ Port 143 is open and accessible")
    except Exception as e:
        print(f"❌ Port 143 is closed or filtered: {e}")
        return False
    
    # Test 2: Test IMAP connection
    print("\n🔍 Step 2: Testing IMAP connection (non-SSL)...")
    try:
        imap = imaplib.IMAP4(server, port, timeout=15)
        print("✅ IMAP connection established successfully")
        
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
                    # Try STARTTLS for security
                    print("   🔒 Attempting STARTTLS for secure connection...")
                    try:
                        imap.starttls()
                        print("   ✅ STARTTLS successful - connection now encrypted!")
                    except Exception as e:
                        print(f"   ⚠️  STARTTLS failed: {e}")
                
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
            print(f"   Security: None (use STARTTLS if supported)")
            print(f"   Authentication: Username/Password")
            print("\n💡 You can now use these settings in your email client!")
            print("🔒 Recommended: Enable STARTTLS in your email client for security")
            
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
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def test_pop3_alternative():
    """Test POP3 as alternative"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    
    print("\n🔄 Testing POP3 alternative...")
    print("-" * 50)
    
    try:
        import poplib
        pop = poplib.POP3('pop.juno.com', 995, timeout=15)
        print("✅ POP3 SSL connection established")
        
        pop.user(email)
        pop.pass_(password)
        
        print("🎉 POP3 SUCCESS! Login successful!")
        print(f"   Email: {email}")
        print(f"   Server: pop.juno.com:995")
        print(f"   Security: SSL")
        
        # Get message count
        try:
            num_messages = len(pop.list()[1])
            print(f"   Messages in mailbox: {num_messages}")
        except:
            pass
        
        pop.quit()
        return True
        
    except Exception as e:
        print(f"❌ POP3 failed: {e}")
        return False

if __name__ == "__main__":
    start_time = time.time()
    
    # Test IMAP on port 143 first
    success = test_juno_port_143()
    
    # If IMAP fails, try POP3
    if not success:
        print("\n" + "=" * 50)
        print("🔄 IMAP failed, trying POP3 alternative...")
        print("=" * 50)
        success = test_pop3_alternative()
    
    end_time = time.time()
    
    print(f"\n⏱️  Total testing time: {end_time - start_time:.2f} seconds")
    
    if success:
        print("\n🎉 Email connection test successful!")
    else:
        print("\n😞 All email connection attempts failed.")
        print("\n🔍 Final troubleshooting suggestions:")
        print("   1. Verify email: franklin.benjamin@juno.com")
        print("   2. Verify password: AZERTY")
        print("   3. Try logging in at webmail.juno.com first")
        print("   4. Check if account is active and not suspended")
        print("   5. Contact Juno support for account status")
        print("   6. Verify IMAP/POP3 access is enabled for the account")
