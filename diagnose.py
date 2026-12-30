"""Quick diagnostic script for Telegram + Create Ticket"""
import urllib.request
import json
import sys

BASE = "http://127.0.0.1:8000"

def api(method, path, payload=None):
    url = BASE + path
    data = json.dumps(payload).encode("utf-8") if payload else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8") if e.fp else ""
        return e.code, body
    except Exception as e:
        return 0, str(e)

# 1. Test Telegram delivery
print("=" * 60)
print("1. TESTING TELEGRAM DIRECT DELIVERY")
print("=" * 60)
code, res = api("POST", "/api/telegram/test-notify", {"text": "Test ping from diagnostic script"})
print(f"   Status: {code}")
print(f"   Response: {json.dumps(res, indent=2)[:400]}")

# 2. Test Create Ticket
print("\n" + "=" * 60)
print("2. TESTING CREATE TICKET")
print("=" * 60)
ticket_payload = {
    "title": "Diagnostic Test Ticket",
    "description": "Testing that create ticket works end-to-end",
    "customer_name": "Test User",
    "customer_email": "test@example.com",
    "customer_city": "London",
    "customer_country": "United Kingdom",
    "category": "Technical",
    "priority": "Medium",
    "assigned_agent": "Unassigned",
    "auto_enrich": False
}
code, res = api("POST", "/api/tickets", ticket_payload)
print(f"   Status: {code}")
print(f"   Response: {json.dumps(res, indent=2)[:400]}")

# 3. Check recent Telegram logs for delivery status
print("\n" + "=" * 60)
print("3. RECENT TELEGRAM LOGS (last 5)")
print("=" * 60)
code, res = api("GET", "/api/telegram/logs")
if isinstance(res, dict):
    logs = res.get("data", [])[:5]
    for l in logs:
        print(f"   [{l['status']}] {l['direction']} | {l['sender'][:40]} | {l['timestamp']}")
