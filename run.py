import uvicorn
import os
import sys

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

def main():
    print("=" * 65)
    print(" [>] CUSTOMER SUPPORT & TELEGRAM INTEGRATION SYSTEM")
    print("=" * 65)
    print(" [OK] Database: SQLite (support_tickets.db)")
    print(" [OK] External APIs: Open-Meteo Geocoding/Weather & GitHub Status")
    print(" [OK] Telegram Bot: Bidirectional Webhook & Polling & Interactive Simulator")
    print(" [OK] Web Dashboard: http://127.0.0.1:8000")
    print(" [OK] REST API Docs: http://127.0.0.1:8000/docs")
    print("=" * 65)
    print(" Starting server on http://127.0.0.1:8000 ...")
    print(" Press Ctrl+C to terminate.")
    print("=" * 65)

    uvicorn.run(
        "backend.main:app",
        host="127.0.0.1",
        port=8000,
        reload=False,
        log_level="info"
    )

if __name__ == "__main__":
    main()
