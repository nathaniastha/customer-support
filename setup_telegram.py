import asyncio
import sys
import argparse
import httpx
from backend import database
from backend.telegram_bot import TELEGRAM_API_BASE, bot_service

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

async def test_and_save(bot_token: str, chat_id: str):
    bot_token = bot_token.strip()
    chat_id = chat_id.strip()

    print("\n" + "=" * 60)
    print(" 🤖 TELEGRAM BOT INTEGRATION SETUP & VERIFICATION")
    print("=" * 60)

    # 1. Verify Bot Token with Telegram
    print(f"\n[1/3] Verifying Bot Token with Telegram API...")
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            res = await client.get(f"{TELEGRAM_API_BASE}{bot_token}/getMe")
            data = res.json()
            if res.status_code != 200 or not data.get("ok"):
                err = data.get("description", f"HTTP {res.status_code}")
                print(f" [X] Error: Invalid Bot Token! ({err})")
                return False
            bot_info = data.get("result", {})
            print(f" [OK] Bot Verified! Name: '{bot_info.get('first_name')}' (@{bot_info.get('username')})")
        except Exception as e:
            print(f" [X] Network Error connecting to Telegram: {e}")
            return False

    # 2. Send Test Alert Message
    print(f"\n[2/3] Sending test alert message to Chat ID: {chat_id}...")
    test_msg = (
        "🚀 <b>Customer Support Desk Connected!</b>\n\n"
        "✅ This Telegram account is now linked to receive live support alerts:\n"
        "• 🆕 New Ticket Creation notifications\n"
        "• 🔄 Status & Priority change alerts\n"
        "• 🚨 Urgent escalation warnings\n\n"
        "<i>You can also send commands like <code>/tickets</code> or <code>/stats</code> to this bot anytime!</i>"
    )

    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            url = f"{TELEGRAM_API_BASE}{bot_token}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": test_msg,
                "parse_mode": "HTML",
                "disable_web_page_preview": True
            }
            res = await client.post(url, json=payload)
            data = res.json()
            if res.status_code != 200 or not data.get("ok"):
                err = data.get("description", f"HTTP {res.status_code}")
                print(f" [X] Error: Could not send message to Chat ID {chat_id}! ({err})")
                print("     Make sure you have opened a chat with your bot in Telegram and clicked 'Start'.")
                return False
            print(f" [OK] Alert message delivered successfully to your Telegram account!")
        except Exception as e:
            print(f" [X] Error sending message: {e}")
            return False

    # 3. Save Configuration in SQLite Database
    print(f"\n[3/3] Saving configuration to SQLite database...")
    database.update_telegram_config({
        "bot_token": bot_token,
        "chat_id": chat_id,
        "enabled": 1,
        "notify_on_create": 1,
        "notify_on_status_change": 1,
        "notify_on_urgent": 1
    })
    database.add_telegram_log("OUTGOING", f"SupportBot → {chat_id}", test_msg, "SUCCESS")

    print(" [OK] Configuration saved successfully!")
    print("=" * 60)
    print(" 🎉 ALL SET! You will now receive instant alerts on your Telegram account.")
    print("=" * 60 + "\n")
    return True

def main():
    parser = argparse.ArgumentParser(description="Configure Telegram Bot alerts for Customer Support System")
    parser.add_argument("--token", help="Telegram Bot Token from @BotFather")
    parser.add_argument("--chat-id", help="Your Telegram numeric Chat ID")
    args = parser.parse_args()

    token = args.token
    chat_id = args.chat_id

    if not token:
        print("\n=== Telegram Bot Setup ===")
        token = input("Enter your Telegram Bot Token (from @BotFather): ").strip()
    if not chat_id:
        chat_id = input("Enter your Telegram Chat ID: ").strip()

    if not token or not chat_id:
        print("Error: Both Bot Token and Chat ID are required.")
        sys.exit(1)

    success = asyncio.run(test_and_save(token, chat_id))
    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
