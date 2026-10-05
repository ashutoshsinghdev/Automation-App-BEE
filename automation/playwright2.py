import json
from datetime import datetime
from playwright.sync_api import sync_playwright

from automation.playwright3 import main as whatsapp_main

def main():

    message_saved = False
    with sync_playwright() as playwright:
        # Launching persistent context
        context = playwright.chromium.launch_persistent_context(
            user_data_dir="./bee_profile",
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
# msg reading automation:-
        page = context.new_page()
        page.goto("https://messages.google.com/web/")

        print("Waiting for page load...")
        
        # We increase timeout to 2 minutes for the initial setup run
        # Wake up the element locator
        try:
            page.wait_for_selector("mws-conversations-list", timeout=120000)
            print("Authenticated and loaded successfully!")#here selector means pointer or could say a tag to load.
        
            bank_chat = page.locator("mws-conversation-list-item:has-text('UPGB'):has-text('VPA')").first
            bank_chat.click()#this tag stores all covo in list that contain rows of theses convo.

            # 1. Wait a moment for the conversation window to load up the messages
            # 1. Wait a moment for the conversation window to settle
            page.wait_for_timeout(4000) 
            print("Chat opened. Fetching the latest message...")

            # 2. Target all message containers on the screen
            all_messages = page.locator("mws-message-wrapper")#this tag store all msgs in a list  that contain theses msges.
            
            # Target the absolute last message bubble at the bottom
            last_message = all_messages.last
            
            # FIXED: Instead of hunting for internal classes like .text-msg or .timestamp,
            # we pull the complete text bundle right out of the main container bubble.
            raw_full_content = last_message.inner_text().strip()
            
            print(f"\n--- DEBUG RAW WRAPPER OUTPUT ---\n{raw_full_content}\n--------------------------------\n")

            # 3. Check for your keywords inside the full text block
            # Since we pulled the whole container, it will catch 'debited' and 'vpa' easily
            message_text_lower = raw_full_content.lower()
            
            if "debited" in message_text_lower or "vpa" in message_text_lower:
                print("Found matching transaction signature! Archiving to JSON...")
                
                alert_data = {
                    "sender": "UPGB",
                    "full_payload": raw_full_content,
                    "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                # Python will build this automatically now!
                with open("latest_debit.json", "w", encoding="utf-8") as file:
                    json.dump(alert_data, file, indent=4)
                    
                print("Successfully saved to 'latest_debit.json'!")
                message_saved = True
            else:
                print("The last message content did not match your tracking filters.")
            
        except Exception as e:
            print(f"Timed out or encountered an issue: {e}")
            print("Make sure 'Remember this computer' is checked under the QR code!")

       

        # Using the context block closing sequence ensures Playwright flushes profiles to disk
        context.close()

         # Start WhatsApp automation
    if message_saved:
        print("Starting WhatsApp automation...")
        whatsapp_main()

if __name__ == "__main__":
    main()

