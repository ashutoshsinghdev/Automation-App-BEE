import json
import time
from playwright.sync_api import sync_playwright

def main():
    # 1. Load the payload from your JSON file
    try:
        with open("latest_debit.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            payload = data.get("full_payload", "")
            
        if not payload:
            print("Error: 'full_payload' is empty inside latest_debit.json!")
            return
            
    except FileNotFoundError:
        print("Error: 'latest_debit.json' file not found. Run the scraper first!")
        return

    TARGET_CONTACT = "Atul 3"  # Replace with exact contact name saved in your phone

    print(f"Loaded message payload:\n---\n{payload}\n---")

    with sync_playwright() as playwright:
        # Launch persistent browser context (reuses cookies inside bee_profile)
        context = playwright.chromium.launch_persistent_context(
            user_data_dir="./bee_profile",
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )

        page = context.new_page()

        print("Opening WhatsApp Web...")
        page.goto("https://web.whatsapp.com/")

        # Wait for WhatsApp Web interface to load (#side is the left sidebar)
        print("Waiting for WhatsApp interface to load...")
        page.wait_for_selector("#side", timeout=120000)
        print("WhatsApp authenticated successfully!")

        try:
            # 1. Locate Search Box using placeholder
            search_box = page.get_by_placeholder("Search or start a new chat")
            search_box.wait_for(timeout=10000)
            search_box.click()
            
            # Clear any existing text and type the contact name
            search_box.fill(TARGET_CONTACT)
            page.keyboard.press("Enter")
            
            # Wait a moment for the chat thread to open
            page.wait_for_timeout(2000)

            # 2. Locate Chat Input Box in the main footer
            message_box = page.locator("#main footer div[role='textbox']")
            message_box.wait_for(timeout=10000)
            message_box.click()

            # 3. Handle multi-line strings cleanly
            lines = payload.split("\n")
            for idx, line in enumerate(lines):
                message_box.press_sequentially(line, delay=20)
                if idx < len(lines) - 1:
                    page.keyboard.press("Shift+Enter")

            # 4. Send the message
            page.keyboard.press("Enter")
            print(f"Successfully sent the transaction alert to '{TARGET_CONTACT}'!")
            
            # Brief pause to ensure message transmission completes
            page.wait_for_timeout(3000)

        except Exception as e:
            print(f"Encountered an issue while sending message: {e}")

        finally:
            
            context.close()

if __name__ == "__main__":
    main()