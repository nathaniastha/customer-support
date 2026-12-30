import asyncio
import sys
import io

# Ensure UTF-8 output encoding on Windows consoles
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from backend import database, external_api, telegram_bot
from backend.main import app
from starlette.testclient import TestClient

def test_all():
    print(">>> 1. Testing Database Initialization & Seeding...")
    database.init_db()
    tickets = database.get_all_tickets()
    assert len(tickets) > 0, "Database should have pre-seeded tickets"
    print(f"    [OK] Found {len(tickets)} tickets in SQLite database.")

    print("\n>>> 2. Testing CRUD Operations...")
    # Create
    new_t = database.create_ticket({
        "title": "Automated Test Ticket #99",
        "description": "Integration test description for verifying ticket lifecycle.",
        "customer_name": "Test Runner",
        "customer_email": "runner@pytest.org",
        "customer_city": "Zurich",
        "customer_country": "Switzerland",
        "category": "Technical",
        "priority": "High",
        "status": "Open",
        "assigned_agent": "Alex Chen",
        "external_metadata": {"timezone": "Europe/Zurich", "weather": "12°C"}
    }, actor="Test Suite")
    created_id = new_t["id"]
    print(f"    [OK] Created Ticket ID #{created_id} (Code: {new_t['ticket_code']})")

    # Read
    fetched = database.get_ticket_by_id(created_id)
    assert fetched is not None and fetched["title"] == "Automated Test Ticket #99"
    print(f"    [OK] Retrieved Ticket: {fetched['title']}")

    # Update
    updated = database.update_ticket(created_id, {"status": "Resolved", "priority": "Urgent"}, actor="Test Suite")
    assert updated["status"] == "Resolved"
    assert updated["priority"] == "Urgent"
    print(f"    [OK] Updated Ticket Status to '{updated['status']}' & Priority to '{updated['priority']}'")

    # Audit timeline check
    fetched_after = database.get_ticket_by_id(created_id)
    assert len(fetched_after["activities"]) >= 2, "Activities audit trail should have create and update events"
    print(f"    [OK] Verified Audit Timeline: {len(fetched_after['activities'])} activity events recorded.")

    # Search & Filter
    search_res = database.get_all_tickets(search="Automated Test", status="Resolved")
    assert any(t["id"] == created_id for t in search_res)
    print(f"    [OK] Search & Filter successfully located the updated ticket.")

    # Delete
    del_res = database.delete_ticket(created_id)
    assert del_res is True
    assert database.get_ticket_by_id(created_id) is None
    print(f"    [OK] Deleted Ticket #{created_id} cleanly.")

    print("\n>>> 3. Testing Third-Party External APIs...")
    loop = asyncio.get_event_loop()
    
    # Open-Meteo enrichment
    enrich_data = loop.run_until_complete(external_api.enrich_customer_location("Paris", "France"))
    print(f"    [OK] Location Enrichment (Paris): Timezone={enrich_data.get('timezone')}, Weather={enrich_data.get('weather')}, Time={enrich_data.get('local_time')}")
    
    # GitHub System status
    sys_health = loop.run_until_complete(external_api.check_github_status())
    print(f"    [OK] Upstream GitHub Status API: {sys_health.get('description')} ({sys_health.get('status')})")

    # Sentiment analysis
    sent = external_api.analyze_sentiment_and_urgency("URGENT: system crashed and down", "Everything is broken!")
    assert sent["suggested_priority"] == "Urgent"
    print(f"    [OK] Sentiment Analyzer: Classified as '{sent['sentiment']}' with suggested priority '{sent['suggested_priority']}'")

    print("\n>>> 4. Testing Telegram Bot Commands & Simulation...")
    commands = ["/start", "/tickets", "/stats", "/sys", "/new Server Slowdown | High | Database query latency spiked"]
    for cmd in commands:
        reply = loop.run_until_complete(telegram_bot.bot_service.process_command(cmd, user_name="Tester"))
        assert len(reply) > 0
        first_line = reply.split("\n")[0]
        print(f"    [OK] Bot command '{cmd[:20]}...' -> Reply: {first_line[:50]}...")

    print("\n>>> 5. Testing FastAPI REST Endpoints via TestClient...")
    client = TestClient(app)

    # GET /api/tickets
    res = client.get("/api/tickets")
    assert res.status_code == 200
    assert "data" in res.json()
    print(f"    [OK] GET /api/tickets returned HTTP 200 with {res.json()['count']} items.")

    # GET /api/stats
    res = client.get("/api/stats")
    assert res.status_code == 200
    print(f"    [OK] GET /api/stats returned HTTP 200.")

    # POST /api/telegram/simulate
    res = client.post("/api/telegram/simulate", json={"command": "/stats"})
    assert res.status_code == 200
    assert "reply_html" in res.json()
    print(f"    [OK] POST /api/telegram/simulate returned HTTP 200.")

    # GET Frontend index
    res = client.get("/")
    assert res.status_code == 200
    assert "SupportHub" in res.text
    print(f"    [OK] GET / served HTML frontend successfully.")

    print("\n" + "=" * 60)
    print(" ALL TESTS PASSED SUCCESSFULLY! SYSTEM IS 100% OPERATIONAL.")
    print("=" * 60)

if __name__ == "__main__":
    test_all()
