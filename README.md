# 🎧 Customer Support & Telegram Integration System

A modern, full-stack, enterprise-grade Customer Support Desk and bidirectional Telegram Integration system built with **Python 3**, **FastAPI**, **SQLite**, and responsive **Vanilla CSS3 / ES6+ JavaScript**.

---

## 📑 Table of Contents
1. [Overview](#-overview)
2. [Technologies Used & Step-by-Step Technical Explanation](#-technologies-used--step-by-step-technical-explanation)
   - [Step 1: Python 3.10+ (Core Runtime & Async Architecture)](#step-1-python-310-core-runtime--async-architecture)
   - [Step 2: FastAPI (High-Performance REST Web Framework)](#step-2-fastapi-high-performance-rest-web-framework)
   - [Step 3: Uvicorn (ASGI Production Web Server)](#step-3-uvicorn-asgi-production-web-server)
   - [Step 4: SQLite3 (Embedded Relational Database Engine)](#step-4-sqlite3-embedded-relational-database-engine)
   - [Step 5: Pydantic v2 (Data Validation & Schema Modeling)](#step-5-pydantic-v2-data-validation--schema-modeling)
   - [Step 6: HTTPX & Requests (Asynchronous & Synchronous HTTP Clients)](#step-6-httpx--requests-asynchronous--synchronous-http-clients)
   - [Step 7: Third-Party External REST APIs (Open-Meteo & GitHub Status)](#step-7-third-party-external-rest-apis-open-meteo--github-status)
   - [Step 8: Telegram Bot API & Interactive Simulator Engine](#step-8-telegram-bot-api--interactive-simulator-engine)
   - [Step 9: Webhook Ingestion Engine & Server-Sent Events (SSE) Live Feed](#step-9-webhook-ingestion-engine--server-sent-events-sse-live-feed)
   - [Step 10: Creative Feature Suite (Duplicate Detection, AI Priority Suggestion, Overdue SLA Escalation)](#step-10-creative-feature-suite)
   - [Step 11: Frontend Architecture (HTML5, Modern CSS3 & Vanilla ES6+ JS)](#step-11-frontend-architecture-html5-modern-css3--vanilla-es6-js)
   - [Step 12: Testing Suite & Quality Assurance (Starlette TestClient)](#step-12-testing-suite--quality-assurance-starlette-testclient)
3. [Commands to Run the Project (Step-by-Step)](#-commands-to-run-the-project-step-by-step)
   - [1. Navigate to Project Directory](#1-navigate-to-project-directory)
   - [2. Create & Activate Virtual Environment (Recommended)](#2-create--activate-virtual-environment-recommended)
   - [3. Install Dependencies](#3-install-dependencies)
   - [4. Run Automated Verification Tests](#4-run-automated-verification-tests)
   - [5. Start the Server](#5-start-the-server)
   - [6. Access the Application](#6-access-the-application)
4. [Project Directory Layout](#-project-directory-layout)
5. [REST API Endpoints Reference](#-rest-api-endpoints-reference)
6. [Telegram Bot Commands Cheat Sheet](#-telegram-bot-commands-cheat-sheet)

---

## 🌟 Overview

The **Customer Support & Telegram Integration System** bridges real-time customer care operations with external communication channels and intelligent 3rd-party data enrichment:
- **Full Support Ticket Lifecycle (CRUD):** Create, view, update status/priority, search, filter, and delete tickets.
- **Audit Log & History Timeline:** Complete chronological record of every ticket interaction, change actor, and timestamp.
- **Smart Geo & Timezone Intelligence:** Automatically detects customer timezone, local weather, and working-hours status so support agents know the ideal time to communicate.
- **Bidirectional Telegram Bot:** Outbound notification alerts when tickets are created/updated and inbound bot commands to inspect or manage tickets.
- **In-Browser Bot Simulator Console:** Allows testing and running Telegram bot commands directly in the web UI without needing a live bot token.

---

## 🛠️ Technologies Used & Step-by-Step Technical Explanation

### Step 1: Python 3.10+ (Core Runtime & Async Architecture)
- **What it is:** A modern, high-level, interpreted programming language featuring strong native support for asynchronous programming (`asyncio`).
- **Why it was chosen:**
  - Provides native coroutines and event-loop concurrency required to run both background Telegram polling and fast HTTP request handling simultaneously.
  - Rich standard library (built-in `sqlite3`, `datetime`, `re`, `json`, `os`, `sys`).
- **How it is used in the project:**
  - Manages background tasks via `asyncio.create_task()` to poll the Telegram Bot API continuously without blocking incoming web requests.
  - Implements cross-platform console encoding fixes in [`run.py`](run.py) for clean execution on Windows terminals.

---

### Step 2: FastAPI (High-Performance REST Web Framework)
- **What it is:** A modern, high-performance web framework for building APIs with Python based on standard Python type hints and Starlette.
- **Why it was chosen:**
  - Extremely fast execution speed comparable to NodeJS and Go.
  - Automatic interactive documentation generation ([OpenAPI / Swagger UI](http://127.0.0.1:8000/docs) and Redoc).
  - Native asynchronous endpoint support (`async def`) and built-in background task processing.
- **How it is used in the project:**
  - Located in [`backend/main.py`](backend/main.py).
  - Defines all REST API endpoints for ticket CRUD operations (`GET /api/tickets`, `POST /api/tickets`, `PUT /api/tickets/{id}`, `DELETE /api/tickets/{id}`).
  - Provides endpoints for Telegram configuration, message simulation, external geocoding enrichment, and metrics reporting.
  - Mounts static files to serve the frontend web dashboard seamlessly from the root URL `/`.

---

### Step 3: Uvicorn (ASGI Production Web Server)
- **What it is:** A lightning-fast ASGI (Asynchronous Server Gateway Interface) web server implementation for Python, powered by `uvloop` and `httptools`.
- **Why it was chosen:**
  - Standard ASGI server for FastAPI.
  - Handles concurrent network connections with minimal resource overhead.
- **How it is used in the project:**
  - Serves the application on `http://127.0.0.1:8000`.
  - Configured and launched in [`run.py`](run.py) as well as directly via CLI (`uvicorn backend.main:app`).

---

### Step 4: SQLite3 (Embedded Relational Database Engine)
- **What it is:** A self-contained, serverless, zero-configuration, transactional SQL database engine.
- **Why it was chosen:**
  - Requires no external database daemon (such as MySQL or PostgreSQL) to be installed, making the project portable and instantly runnable on any machine.
  - Supports ACID transactions, foreign keys, and structured table queries.
- **How it is used in the project:**
  - Located in [`backend/database.py`](backend/database.py) with database file stored at [`backend/support_tickets.db`](backend/support_tickets.db).
  - **Relational Tables:**
    1. `tickets`: Stores core ticket fields (`id`, `ticket_code`, `title`, `description`, `customer_name`, `customer_email`, `customer_city`, `customer_country`, `category`, `priority`, `status`, `assigned_agent`, `external_metadata`, `created_at`, `updated_at`).
    2. `ticket_activities`: Audit log tracking every action (Create, Update Status, Update Priority, etc.), actor (`Agent`, `System`, `Telegram Bot`), and timestamp.
    3. `telegram_config`: Persists bot token, chat ID, and notification trigger settings.
    4. `telegram_logs`: Records all inbound and outbound bot messages with delivery status.
  - **Auto-Seeding:** Automatically seeds realistic enterprise support tickets on initial startup if the database is clean.

---

### Step 5: Pydantic v2 (Data Validation & Schema Modeling)
- **What it is:** A data validation library using Python type annotations that validates and parses data payloads.
- **Why it was chosen:**
  - Guarantees strict type safety on API inputs, returning descriptive HTTP 422 errors if invalid payloads are supplied.
  - Provides easy JSON serialization and deserialization.
- **How it is used in the project:**
  - Located in [`backend/models.py`](backend/models.py).
  - Models include:
    - `TicketCreateRequest`: Validates required fields (`title`, `description`, `customer_name`, `customer_email`) and default values for new tickets.
    - `TicketUpdateRequest`: Validates partial updates for status, priority, category, and agent.
    - `TelegramSettingsRequest`: Validates bot token and notification toggles.
    - `TelegramCommandSimulateRequest`: Validates simulator text commands.
    - `ExternalEnrichRequest`: Validates geocoding lookups.

---

### Step 6: HTTPX & Requests (Asynchronous & Synchronous HTTP Clients)
- **What it is:** Next-generation HTTP client libraries for Python. `httpx` provides async HTTP requests with connection pooling; `requests` provides straightforward synchronous requests.
- **Why it was chosen:**
  - Asynchronous non-blocking network calls are vital when contacting external APIs (Telegram Bot API, Open-Meteo, GitHub) so that server responses remain instantaneous.
- **How it is used in the project:**
  - Located in [`backend/external_api.py`](backend/external_api.py) and [`backend/telegram_bot.py`](backend/telegram_bot.py).
  - Calls Telegram endpoints (`https://api.telegram.org/bot<TOKEN>/sendMessage` and `getUpdates`).
  - Calls Open-Meteo Geocoding and Weather APIs with safe timeout handling and fallback defaults.

---

### Step 7: Third-Party External REST APIs (Open-Meteo & GitHub Status)
- **1. Open-Meteo Geocoding & Weather REST API:**
  - **Endpoints:**
    - `https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1`
    - `https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code`
  - **Functionality:** Resolves customer city and country to latitude, longitude, and timezone. Pulls real-time temperature and weather conditions (e.g. *Clear sky*, *Overcast*, *Rain*). Computes customer local time and working-hours status (e.g. *In Working Hours (09:00 - 18:00)* vs *Late Night / Off-Hours*).
- **2. GitHub Public System Status API:**
  - **Endpoint:** `https://www.githubstatus.com/api/v2/summary.json`
  - **Functionality:** Fetches ecosystem status (Git Operations, API Requests, Webhooks) so support agents can instantly verify if incoming tickets are related to broader platform outages.
- **3. Lightweight NLP Sentiment & Urgency Analyzer:**
  - Custom rule-based NLP engine analyzing ticket text for urgency signals (`down`, `urgent`, `critical`, `broken`, `crash`, `charge`, `unauthorized`) to compute urgency scores and suggest support playbook actions.

---

### Step 8: Telegram Bot API & Interactive Simulator Engine
- **What it is:** The official Telegram Bot HTTP API combined with a custom dual-mode bot controller.
- **Why it was chosen:**
  - Allows customer support agents or managers to monitor ticket queues and execute administrative actions remotely from mobile devices.
- **How it is used in the project:**
  - Located in [`backend/telegram_bot.py`](backend/telegram_bot.py).
  - **Dual-Mode Operation:**
    1. **Production Mode:** Supports official Telegram bots via token and background long-polling or webhook receiver (`POST /api/telegram/webhook`).
    2. **Interactive Web Simulator:** Built directly into the web dashboard. Evaluators can type bot commands into a simulated terminal and view real-time HTML-formatted responses without needing an active Telegram account.
  - **Supported Inbound Commands:**
    - `/tickets` - Lists all open and in-progress tickets.
    - `/ticket <id>` - Displays full details, customer information, and audit timeline for a ticket.
    - `/status <id> <status>` - Updates ticket status (`Open`, `In Progress`, `Resolved`, `Closed`).
    - `/new <title> | <priority> | <description>` - Creates a new ticket directly from Telegram.
    - `/stats` - Returns queue metrics (open, urgent, in-progress, resolution rate).
    - `/sys` - Checks external infrastructure health.
    - `/start` and `/help` - Help message and command guide.
  - **Outbound Notifications:** Dispatches notification cards when tickets are created or modified.

---

### Step 9: Webhook Ingestion Engine & Server-Sent Events (SSE) Live Feed
- **What it is:** An external event receiver and real-time event distribution pipeline allowing third-party tools (payment gateways, monitoring alerts, CI/CD pipelines) to create or update tickets dynamically.
- **Why it was chosen:**
  - Modern enterprise customer support systems must ingest external events automatically (e.g. failed payments from Stripe or outages from PagerDuty).
  - Server-Sent Events (SSE) provide lightweight, native one-way streaming from server to browser without the complexity of WebSocket handshakes.
- **How it is used in the project:**
  - **Receiver (`POST /api/webhooks/incoming`):**
    - Ingests external JSON payloads with an `event_type`, `source`, and `data` payload.
    - Automatically maps `payment_failed` into an **Urgent Billing Ticket** and notifies Telegram.
    - Automatically maps `server_outage` into a **Critical Incident Ticket** and notifies Telegram.
    - Automatically maps `ticket_update` into an in-place status resolution (e.g., GitHub commit closing an issue).
    - Persists every received event into the `webhook_events` database table.
  - **Server-Sent Events Stream (`GET /api/feed/stream`):**
    - Clients subscribe to an asynchronous streaming channel using `EventSource('/api/feed/stream')`.
    - Live broadcasts trigger UI updates, toast notifications, and feed card insertions in real time without refreshing.
  - **Live Feed & Webhook Center in Web UI:**
    - Live feed stream panel displaying incoming events with real-time connection status (`STREAMING ACTIVE`).
    - 1-click test simulation buttons for **Stripe**, **PagerDuty**, and **GitHub**.
    - Interactive custom JSON webhook payload editor allowing manual testing with custom parameters.

---

### Step 10: Creative Feature Suite (Duplicate Detection, AI Priority Suggestion, Overdue SLA Escalation)
- **1. Automatic AI Priority Suggestions:**
  - When typing a ticket description in the Create Ticket modal, an intelligent NLP urgency detector analyzes sentiment and urgency tokens (`urgent`, `critical`, `server down`, `charged twice`, `deadline`, etc.).
  - Displays a suggestion card with the recommended priority (e.g., `Urgent` or `High`) and a 1-click **Apply** button that updates the priority dropdown automatically.
- **2. Intelligent Duplicate Ticket Detection:**
  - Evaluates new ticket titles against existing open tickets in real-time using tokenized Jaccard similarity and customer email matching (`POST /api/tickets/check-duplicate`).
  - Warns support agents before submission if an existing ticket covers the same issue (e.g. `⚠️ Potential duplicate detected: TCK-15 ("Payment Failure Alert")`).
- **3. SLA Overdue Tracking & Escalation Engine:**
  - Calculates real-time elapsed hours against strict SLA targets based on ticket priority:
    - **Urgent:** 2 hours
    - **High:** 8 hours
    - **Medium:** 24 hours
    - **Low:** 48 hours
  - Highlights breached tickets in the table with dynamic `⏱️ OVERDUE SLA (+X.Xh)` warning badges.
  - Features an **Escalate Alert** button (`POST /api/tickets/alert-overdue`) that sends high-priority escalation warnings directly to the connected Telegram account.

---

### Step 11: Frontend Architecture (HTML5, Modern CSS3 & Vanilla ES6+ JS)
- **HTML5:**
  - Located in [`frontend/index.html`](frontend/index.html).
  - Clean semantic layout with accessible modals, drawer panels, metric stat cards, and interactive tables.
- **Modern Vanilla CSS3:**
  - Located in [`frontend/css/style.css`](frontend/css/style.css).
  - Custom dark-mode color palette (`hsl(222, 47%, 11%)`, `hsl(217, 33%, 17%)`, violet/cyan gradients).
  - Glassmorphic panels with `backdrop-filter: blur(12px)`.
  - Micro-animations (hover elevations, button glow, modal transitions).
  - 100% responsive design adapting smoothly from 1920px desktop displays to mobile viewports.
- **Vanilla JavaScript (ES6+):**
  - Located in [`frontend/js/app.js`](frontend/js/app.js).
  - Uses asynchronous `fetch` calls to communicate with the FastAPI backend.
  - Client-side search with debounce, multi-column sorting, and filter combinations.
  - Interactive ticket inspection drawer with live customer local time calculation.
  - Live Telegram Bot Simulator UI with command history and pre-set quick command chips.
  - Non-intrusive toast notification system.

---

### Step 12: Testing Suite & Quality Assurance (Starlette TestClient)
- **What it is:** An automated testing script leveraging `starlette.testclient.TestClient` and Python `assert` tests.
- **How it is used in the project:**
  - Located in [`test_system.py`](test_system.py).
  - Automatically executes a 5-stage test pipeline:
    1. Database initialization and table seeding.
    2. Full ticket CRUD operations (Create, Read, Update, Delete) and audit trail verification.
    3. External API connectivity (Open-Meteo, GitHub Status, Sentiment Analyzer).
    4. Telegram bot command processor and simulation.
    5. REST API endpoint responses via FastAPI `TestClient`.

---

## 💻 Commands to Run the Project (Step-by-Step)

Follow these steps to set up, test, and run the project locally.

### 1. Navigate to Project Directory
Open your terminal (PowerShell, Command Prompt, or Bash) and navigate to the project directory:

**Windows PowerShell:**
```powershell
cd "c:\Users\ASTHA\OneDrive\Desktop\customer support"
```

**Command Prompt (cmd):**
```cmd
cd /d "c:\Users\ASTHA\OneDrive\Desktop\customer support"
```

**macOS / Linux:**
```bash
cd ~/Desktop/"customer support"
```

---

### 2. Create & Activate Virtual Environment (Recommended)
Creating an isolated virtual environment keeps your Python packages clean:

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
*(If PowerShell restricts script execution, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)*

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies
Install all required libraries using `pip`:

```bash
pip install -r requirements.txt
```

*Packages installed:*
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `httpx` - Async HTTP client
- `requests` - Sync HTTP client
- `pydantic` - Data modeling and validation
- `python-dotenv` - Environment variable management

---

### 4. Run Automated Verification Tests
Verify that all database tables, CRUD operations, external APIs, and REST endpoints are 100% operational:

```bash
python test_system.py
```

*Expected output:*
```
>>> 1. Testing Database Initialization & Seeding...
    [OK] Found tickets in SQLite database.
>>> 2. Testing CRUD Operations...
    [OK] Created, Retrieved, Updated, Audited, and Deleted tickets cleanly.
>>> 3. Testing Third-Party External APIs...
    [OK] Location Enrichment & Upstream GitHub Status operational.
>>> 4. Testing Telegram Bot Commands & Simulation...
    [OK] Bot commands verified.
>>> 5. Testing FastAPI REST Endpoints via TestClient...
    [OK] HTTP 200 responses verified.
============================================================
 ALL TESTS PASSED SUCCESSFULLY! SYSTEM IS 100% OPERATIONAL.
============================================================
```

---

### 5. Start the Server
Launch the application server using either of the following methods:

#### Method A: Using the Launcher Script (Recommended)
```bash
python run.py
```

#### Method B: Direct Uvicorn Command
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

---

### 6. Access the Application
Once the server is running, open your web browser:

| Resource | URL | Description |
|---|---|---|
| **Web Dashboard** | [http://127.0.0.1:8000/](http://127.0.0.1:8000/) | Live customer support dashboard and Telegram hub |
| **Interactive API Docs (Swagger)** | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) | Test REST endpoints interactively |
| **Alternative API Docs (ReDoc)** | [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) | Detailed API specification view |

---

## 📁 Project Directory Layout

```
customer support/
├── backend/
│   ├── database.py         # SQLite schema, CRUD operations, auto-seeding & audit activity logs
│   ├── external_api.py     # Open-Meteo Weather/Geocoding, GitHub System Status & NLP Sentiment
│   ├── main.py             # FastAPI REST endpoints, middleware, and static mounting
│   ├── models.py           # Pydantic data validation schemas
│   ├── support_tickets.db  # SQLite database file
│   └── telegram_bot.py     # Telegram Bot service (polling, webhook, command parser & simulator)
├── frontend/
│   ├── css/
│   │   └── style.css       # Design tokens, dark-mode styling, glassmorphism, responsive grid
│   ├── js/
│   │   └── app.js          # Asynchronous controller, UI reactivity, ticket drawer, simulator
│   └── index.html          # HTML5 dashboard and Telegram Bot Hub
├── README.md               # Complete project documentation & guide
├── requirements.txt        # Python dependencies manifest
├── run.py                  # Server entry-point launcher
└── test_system.py          # 5-stage automated integration test suite
```

---

## 🌐 REST API Endpoints Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves the frontend web dashboard |
| `GET` | `/api/tickets` | Query and filter support tickets (supports `search`, `status`, `priority`, `category`) |
| `GET` | `/api/tickets/{id}` | Retrieve single ticket details with full activity audit trail |
| `POST` | `/api/tickets` | Create a new support ticket |
| `PUT` | `/api/tickets/{id}` | Update ticket status, priority, description, or assigned agent |
| `DELETE` | `/api/tickets/{id}` | Permanently delete a ticket |
| `GET` | `/api/tickets/overdue` | Retrieve tickets actively violating priority SLA thresholds |
| `POST` | `/api/tickets/alert-overdue` | Escalate SLA breach warnings to Telegram and Live Feed |
| `POST` | `/api/tickets/check-duplicate` | Real-time fuzzy duplicate ticket detection by title and email |
| `POST` | `/api/webhooks/incoming` | Ingest external webhooks (Stripe, PagerDuty, GitHub) and auto-create/update tickets |
| `GET` | `/api/feed/stream` | Real-time Server-Sent Events (SSE) live event stream |
| `GET` | `/api/feed/events` | Historical unified event feed of webhooks and system updates |
| `GET` | `/api/stats` | Retrieve queue metrics (total, open, in progress, urgent, resolved rate) |
| `POST` | `/api/external/enrich` | Fetch geocoding, local weather, and timezone intelligence for a city |
| `POST` | `/api/external/sentiment` | Run sentiment analysis and suggest urgency playbook |
| `GET` | `/api/external/system-health` | Fetch upstream GitHub public service availability |
| `GET` | `/api/telegram/config` | Get Telegram bot configuration |
| `POST` | `/api/telegram/config` | Save Telegram bot token and alert toggles |
| `POST` | `/api/telegram/verify` | Verify bot token validity against Telegram API |
| `POST` | `/api/telegram/test-notify` | Dispatch test notification to Telegram chat |
| `POST` | `/api/telegram/simulate` | Execute bot command inside the interactive simulator console |
| `GET` | `/api/telegram/logs` | Fetch recent inbound and outbound Telegram communication logs |
| `POST` | `/api/telegram/webhook` | Production webhook receiver for real Telegram servers |

---

## 🤖 Telegram Bot Commands Cheat Sheet

You can run these commands directly inside the **Interactive Bot Simulator Console** in the web dashboard, or send them to your live bot in Telegram:

| Command | Syntax | Example | Action |
|---|---|---|---|
| `/tickets` | `/tickets` | `/tickets` | Lists all active (Open & In Progress) tickets |
| `/ticket` | `/ticket <id>` | `/ticket 1` or `/ticket TCK-1001` | Displays full ticket dossier, customer info & audit trail |
| `/status` | `/status <id> <new_status>` | `/status 1 Resolved` | Updates status (`Open`, `In Progress`, `Resolved`, `Closed`) |
| `/new` | `/new <title> \| <priority> \| <desc>` | `/new DB Outage \| Urgent \| Database timeout on write` | Creates a new support ticket |
| `/stats` | `/stats` | `/stats` | Generates summary metrics of the current queue |
| `/sys` | `/sys` | `/sys` | Checks upstream cloud system health (GitHub Status API) |
| `/start` | `/start` | `/start` | Displays welcome message and agent options |
| `/help` | `/help` | `/help` | Displays command directory and formatting instructions |

---

## 💡 Setting Up a Live Telegram Bot (Optional)

1. Open Telegram and search for `@BotFather`.
2. Send `/newbot` and follow the prompts to choose a bot name and username.
3. Copy the HTTP API token provided by BotFather.
4. In the web dashboard, click the **Telegram Bot Hub** tab in the sidebar.
5. Paste your token and specify your chat ID (you can get your chat ID from `@userinfobot`).
6. Click **Verify Token** to test connectivity, then click **Save Configuration**.
7. The system will start background long-polling and send real-time notification cards to your Telegram chat whenever tickets are created or updated!
