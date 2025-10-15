#!/usr/bin/env python3
"""
Verify POP3 Connection to mail.juno.com
Test the working POP3 configuration again to confirm it's still active.
"""

import poplib
import socket
import time

def verify_pop3_connection():
    """Verify POP3 connection to mail.juno.com"""
    email = "franklin.benjamin@juno.com"
    password = "AZERTY"
    server = "mail.juno.com"
    port = 995
    
    print("🔍 Verifying POP3 Connection to mail.juno.com")
    print("=" * 50)
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {password}")
    print(f"🌐 Server: {server}")
    print(f"🔌 Port: {port}")
    print(f"🔒 SSL/TLS: Yes")
    print("-" * 50)
    
    # Test 1: Check if port is open
    print("🔍 Step 1: Checking if port 995 is open...")
    try:
        with socket.create_connection((server, port), timeout=10):
            print("✅ Port 995 is open and accessible")
    except Exception as e:
        print(f"❌ Port 995 is closed or filtered: {e}")
        return False
    
    # Test 2: Test POP3 SSL connection
    print("\n🔍 Step 2: Testing POP3 SSL connection...")
    try:
        pop = poplib.POP3_SSL(server, port, timeout=15)
        print("✅ POP3 SSL connection established successfully")
        
        # Test 3: Try login
        print("\n🔍 Step 3: Testing login with credentials...")
        try:
            pop.user(email)
            print("✅ Username accepted")
            
            pop.pass_(password)
            print("🎉 SUCCESS! Login successful!")
            print(f"   Email: {email}")
            print(f"   Server: {server}:{port}")
            print(f"   Authentication: ✅ Verified")
            
            # Test 4: Get mailbox information
            print("\n🔍 Step 4: Getting mailbox information...")
            try:
                # Get message list
                num_messages = len(pop.list()[1])
                print(f"   📬 Total messages in mailbox: {num_messages}")
                
                if num_messages > 0:
                    print(f"   📋 Message details:")
                    for i in range(min(num_messages, 5)):  # Show first 5 messages
                        try:
                            msg_info = pop.list()[1][i].decode('utf-8', errors='ignore')
                            print(f"      Message {i+1}: {msg_info}")
                        except:
                            print(f"      Message {i+1}: [Details unavailable]")
                    
                    if num_messages > 5:
                        print(f"      ... and {num_messages - 5} more messages")
                
                # Get mailbox size
                try:
                    status = pop.stat()
                    print(f"   📊 Mailbox statistics: {status[0]} messages, {status[1]} bytes")
                except:
                    pass
                
            except Exception as e:
                print(f"   ⚠️  Could not get mailbox info: {e}")
            
            # Test 5: Test message retrieval (first message only)
            print("\n🔍 Step 5: Testing message retrieval...")
            try:
                if num_messages > 0:
                    # Get first message header only
                    msg_data = pop.retr(1)[1]
                    msg_text = b'\n'.join(msg_data).decode('utf-8', errors='ignore')
                    
                    # Extract basic info
                    lines = msg_text.split('\n')
                    subject = "Unknown"
                    from_addr = "Unknown"
                    
                    for line in lines[:20]:  # Check first 20 lines
                        if line.lower().startswith('subject:'):
                            subject = line[8:].strip()
                        elif line.lower().startswith('from:'):
                            from_addr = line[5:].strip()
                    
                    print(f"   📧 Sample message (Message 1):")
                    print(f"      From: {from_addr}")
                    print(f"      Subject: {subject}")
                    print(f"      Size: {len(msg_text)} characters")
                else:
                    print("   📭 No messages to retrieve")
                    
            except Exception as e:
                print(f"   ⚠️  Could not retrieve message: {e}")
            
            # Logout
            pop.quit()
            print("\n✅ Logout successful")
            
            # Final success message
            print("\n" + "=" * 50)
            print("🎉 POP3 CONNECTION VERIFICATION SUCCESSFUL!")
            print("=" * 50)
            print("📋 VERIFIED WORKING CONFIGURATION:")
            print(f"   Email: {email}")
            print(f"   Password: {password}")
            print(f"   POP3 Server: {server}")
            print(f"   POP3 Port: {port}")
            print(f"   Security: SSL/TLS")
            print(f"   Authentication: Username/Password")
            print(f"   Status: ✅ ACTIVE AND WORKING")
            
            return True
            
        except poplib.error_proto as e:
            print(f"❌ POP3 protocol error: {e}")
            print("\n🔍 Possible reasons:")
            print("   1. Incorrect email address or password")
            print("   2. Account is locked or suspended")
            print("   3. POP3 access is disabled for this account")
            return False
        except Exception as e:
            print(f"❌ Login failed: {e}")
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

def main():
    """Main function"""
    start_time = time.time()
    
    print("🚀 POP3 Connection Verification for Juno Email")
    print("This will verify that the working configuration is still active")
    print("=" * 60)
    
    success = verify_pop3_connection()
    
    end_time = time.time()
    
    print(f"\n⏱️  Verification completed in {end_time - start_time:.2f} seconds")
    
    if success:
        print("\n🎉 POP3 connection verification successful!")
        print("✅ The email account is active and accessible")
        print("💡 You can confidently use these settings in your email client")
    else:
        print("\n😞 POP3 connection verification failed.")
        print("❌ There may be an issue with the account or server")
        print("🔍 Please check the credentials and try again")

if __name__ == "__main__":
    main()
