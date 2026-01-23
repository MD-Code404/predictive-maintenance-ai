# PredictiveMaint AI - Complete Project Document

**GitHub**: https://github.com/MD-Code404/predictive-maintenance-ai
**Local Path**: C:\Users\dovra\OneDrive\Desktop\Project2 Ai_ML
**Last Updated**: January 22, 2026

---

# SECTION 1: PROJECT STATUS

## 1.1 What We Built

**PredictiveMaint AI** - A real-time industrial monitoring dashboard that predicts equipment failures BEFORE they happen using machine learning.

### The Problem
- Factory machines break unexpectedly -> Production stops -> Money lost
- Offshore oil platforms have fires/explosions -> People die
- User's father works on offshore oil platform at Petronas - had fire incident at workplace

### The Solution
AI that says: "Machine #3 will fail in 47 hours" or "GAS LEAK - EVACUATE NOW" (within SECONDS)

---

## 1.2 Current Status: MVP COMPLETE

| # | Task | Status |
|---|------|--------|
| 1 | Backend structure (FastAPI + WebSocket) | DONE |
| 2 | Sensor simulator (10 sensor types) | DONE |
| 3 | ML prediction service (RUL) | DONE |
| 4 | Frontend structure (React + TypeScript) | DONE |
| 5 | Dashboard components | DONE |
| 6 | WebSocket real-time updates | DONE |
| 7 | Alert system (instant + predictive) | DONE |
| 8 | Dark industrial theme | DONE |
| 9 | Documentation | DONE |
| 10 | Deployment configs | DONE |
| 11 | Local testing | DONE (Jan 22, 2026) |

### Bugs Fixed (Jan 22, 2026):
- Fixed `request_data()` handler missing `data` parameter
- Fixed datetime serialization (changed `model_dump()` to `model_dump(mode='json')`)

---

## 1.3 Two-Version Strategy

### PUBLIC VERSION (GitHub - FREE)
- Open source portfolio piece
- Simulated data only
- No email sending
- README shows "Enterprise version available - contact me"
- Demo for showing what system CAN do

### PRIVATE VERSION (For Selling - PAID)
- Real sensor integration
- Multi-tenant (each company separate)
- User authentication & roles
- Email/SMS alerts
- Admin panel to manage everything
- Custom thresholds per industry
- Historical data storage
- Professional support

---

# SECTION 2: COMPETITOR ANALYSIS

## 2.1 Main Competitor: AVEVA PI Vision (OSIsoft PI System)

**Used by**: Petronas (user's dad's company), Shell, BP, Chevron, 90% of oil/gas industry

**What They Have** (from screenshots):
| Feature | Description |
|---------|-------------|
| Time Navigation | 1 hour, 1 day, 7 days, 30 days, custom range |
| Limit Lines | LimitUpperLimit (red), LimitLowerLimit (red) on graphs |
| Operating Value | Current value shown in yellow/green |
| Equipment Hierarchy | Site > System > Equipment > Component > Sensor |
| P&ID Diagrams | Visual equipment flow diagrams |
| Asset Selector | Dropdown to switch between equipment |
| Multi-Trend Charts | Multiple sensor lines on one graph |
| Zoom In/Out | Pan and zoom on time axis |
| Historical Data | Years of data stored and queryable |

**Their Weaknesses**:
- EXPENSIVE: $50,000 - $500,000+ per year
- Complex setup: 6-12 months deployment
- Needs consultants
- Slow alerts (not real-time like ours)
- Old-fashioned UI

## 2.2 Other Competitors

| Competitor | Price | Strength | Weakness |
|------------|-------|----------|----------|
| AVEVA PI Vision | $50K-500K/yr | Industry standard, huge data | Expensive, slow |
| Siemens MindSphere | $50K+/yr | Siemens integration | Complex, expensive |
| IBM Maximo | $100K+/yr | Enterprise features | Very complex |
| Honeywell Forge | $80K+/yr | Honeywell equipment | Vendor lock-in |
| GE Predix | Discontinued | - | Failed product |

## 2.3 Our Competitive Advantages

| Their Problem | Our Advantage |
|---------------|---------------|
| $50K-500K/year | We price at $500-5,000/month |
| 6-12 months deployment | We deploy in 1-2 weeks |
| Needs consultants | Self-service admin panel |
| Complex, bloated | Simple, focused |
| Slow alerts (minutes) | **3-SECOND ALERTS** (life-saving) |
| Generic AI | Industry-specific ML models |
| Old UI | Modern React dashboard |

---

# SECTION 3: INDUSTRIES WE SUPPORT

## 3.1 Primary Industries

### Oil & Gas (Dad's Industry - Priority #1)
**Equipment**: Compressors, turbines, pumps, pipelines, separators, gas detectors
**Sensors**:
- Temperature (bearings, process)
- Vibration (axial, radial, horizontal, vertical)
- Pressure (inlet, outlet, differential)
- Gas concentration (H2S, methane, CO)
- Flow rate
- Oil quality

**Critical Thresholds** (from Petronas screenshots):
| Sensor | Normal | Warning | Critical |
|--------|--------|---------|----------|
| Vibration | <2.0 mm/s | 2.0-4.0 mm/s | >4.0 mm/s |
| Temperature | <70C | 70-85C | >85C |
| Pressure | 50-55 PSI | 55-60 PSI | >60 PSI |
| Gas (H2S) | 0-10 ppm | 10-50 ppm | >50 ppm |

### Manufacturing
**Equipment**: CNC machines, robots, conveyors, presses
**Key Metrics**: OEE (Overall Equipment Effectiveness), cycle time, defect rate

### Power Generation
**Equipment**: Turbines, generators, transformers, boilers
**Key Metrics**: Efficiency, load, frequency

### Mining
**Equipment**: Excavators, drills, conveyors, ventilation
**Key Metrics**: Ground stability, air quality, equipment health

### Data Centers
**Equipment**: Servers, cooling, UPS, PDU
**Key Metrics**: Temperature, humidity, power draw

### Aviation
**Equipment**: Engines, hydraulics, landing gear
**Key Metrics**: Vibration signatures, oil debris, temperature

### Water/Wastewater
**Equipment**: Pumps, filters, chemical dosing
**Key Metrics**: Flow, pressure, chemical levels

### Food & Beverage
**Equipment**: Refrigeration, mixers, packaging
**Key Metrics**: Temperature (critical for safety), humidity

---

# SECTION 4: ENTERPRISE FEATURES ROADMAP

## Phase 1: Authentication & Multi-Tenant (Week 1-2)
- [ ] User registration/login (JWT tokens)
- [ ] Company accounts (multi-tenant isolation)
- [ ] Role-based access control:
  - Super Admin (us - manage all companies)
  - Company Admin (add sites, users, machines)
  - Site Manager (manage one site)
  - Technician (view assigned zones, acknowledge alerts)
  - Viewer (read-only)
- [ ] Password reset, email verification
- [ ] Session management

## Phase 2: Organization Structure (Week 2-3)
- [ ] Company > Site > Zone > Machine > Sensor hierarchy
- [ ] Admin panel to manage:
  - Add/edit/delete sites
  - Add/edit/delete zones (Block A, Block B, etc.)
  - Add/edit/delete machines
  - Add/edit/delete sensors
  - Assign users to zones
- [ ] Asset tree navigation (like AVEVA)

## Phase 3: Advanced Dashboard (Week 3-4)
- [ ] Time range selector (1h, 1d, 7d, 30d, custom)
- [ ] Zoom in/out on charts
- [ ] Limit lines on graphs (Upper/Lower limits)
- [ ] Multiple trend lines overlay
- [ ] Historical vs real-time toggle
- [ ] Clean, professional UI (less colorful, more industrial)
- [ ] Export to CSV/PDF

## Phase 4: Sensor Configuration (Week 4-5)
- [ ] Custom sensor types (not just our 10)
- [ ] Custom thresholds per sensor
- [ ] Custom units (PSI, Bar, kPa, etc.)
- [ ] Industry templates (Oil/Gas preset, Manufacturing preset, etc.)
- [ ] Alarm levels: Low-Low, Low, Normal, High, High-High
- [ ] Import sensors from CSV/Excel

## Phase 5: Real Sensor Integration (Week 5-6)
- [ ] REST API for external sensors
- [ ] MQTT broker for IoT sensors
- [ ] Modbus TCP/IP connector
- [ ] OPC-UA connector
- [ ] Webhook for custom integrations
- [ ] API documentation for customers
- [ ] Rate limiting & security

## Phase 6: Advanced Alerts (Week 6-7)
- [ ] Email alerts (Resend/SendGrid)
- [ ] SMS alerts (Twilio)
- [ ] Webhook alerts (Slack, Teams, custom)
- [ ] Alert escalation:
  - If not acknowledged in 5 min -> notify supervisor
  - If not acknowledged in 15 min -> call manager
- [ ] Alert schedules (different contacts for day/night/weekend)
- [ ] Alert grouping (don't spam 100 emails for same issue)
- [ ] Alert history and audit log

## Phase 7: Historical Data & Analytics (Week 7-8)
- [ ] Data historian (store 30/90/365 days)
- [ ] Data compression (OSIsoft swinging door algorithm)
- [ ] Trend analysis charts
- [ ] Anomaly detection improvements
- [ ] Failure pattern recognition
- [ ] Export reports (PDF, CSV, Excel)
- [ ] Scheduled reports (weekly email summary)

## Phase 8: Scale & Performance (Week 8-9)
- [ ] PostgreSQL database (not SQLite)
- [ ] Redis caching for real-time data
- [ ] Handle 10,000+ sensors per company
- [ ] WebSocket optimization
- [ ] Load balancing ready
- [ ] 99.9% uptime architecture

## Phase 9: Business Features (Week 9-10)
- [ ] Subscription billing (Stripe)
- [ ] Usage tracking (sensors, alerts, users)
- [ ] Customer onboarding wizard
- [ ] White-label option (customer's logo, domain)
- [ ] Mobile app (React Native) - basic view

## Phase 10: Enterprise & Compliance (Week 10-11)
- [ ] Audit logs (who did what, when)
- [ ] Data export (GDPR compliance)
- [ ] SSO integration (for big companies)
- [ ] On-premise deployment option
- [ ] SLA documentation
- [ ] Security certifications prep

---

# SECTION 5: DAY-BY-DAY PLAN

## TODAY (January 22, 2026)
- [x] Test locally - WORKING
- [x] Fix bugs (datetime, request_data)
- [ ] Push to GitHub (public repo)
- [ ] Write professional README
- [ ] Update this document

## TOMORROW (January 23, 2026)
- [ ] Research complete - review competitor features
- [ ] Plan Phase 1 (Authentication) in detail
- [ ] Set up private repo for enterprise version

## THIS WEEK (Jan 22-28)
- [ ] Phase 1: Authentication system
- [ ] Basic login/register pages
- [ ] JWT token implementation
- [ ] Database schema for users/companies

## NEXT WEEK (Jan 29 - Feb 4)
- [ ] Phase 2: Organization structure
- [ ] Admin panel basics
- [ ] Company > Site > Zone > Machine hierarchy

## WEEK 3 (Feb 5-11)
- [ ] Phase 3: Advanced dashboard
- [ ] Time range selector
- [ ] Limit lines on charts
- [ ] UI cleanup (professional industrial look)

---

# SECTION 6: TECHNICAL DETAILS

## 6.1 Current Tech Stack

**Frontend:**
- React 18 + Vite + TypeScript
- TailwindCSS (dark theme)
- Socket.IO client (real-time)
- Zustand (state management)
- Recharts (graphs)

**Backend:**
- Python 3.12 + FastAPI
- python-socketio (WebSocket)
- SQLite (will upgrade to PostgreSQL)
- Pydantic (validation)

**Hosting (Current):**
- Vercel (frontend) - FREE
- Railway (backend) - $5 free credit

## 6.2 Enterprise Tech Stack (Planned)

**Database:**
- PostgreSQL (main database)
- Redis (caching, real-time)
- TimescaleDB (time-series data) - optional

**Authentication:**
- JWT tokens
- bcrypt password hashing
- Refresh token rotation

**Protocols to Support:**
- REST API (primary)
- WebSocket (real-time)
- MQTT (IoT sensors)
- Modbus TCP (industrial)
- OPC-UA (industrial standard)

---

# SECTION 7: HOW TO RUN

## 7.1 Run Backend
```bash
cd "C:\Users\dovra\OneDrive\Desktop\Project2 Ai_ML\backend"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m uvicorn app.main:socket_app --reload --port 8000
```

## 7.2 Run Frontend (New Terminal)
```bash
cd "C:\Users\dovra\OneDrive\Desktop\Project2 Ai_ML\frontend"
npm install
npm run dev
```

## 7.3 Open Browser
Go to: http://localhost:5173

---

# SECTION 8: FILE STRUCTURE

```
predictive-maintenance-ai/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── layout/Header.tsx
│   │   │   ├── dashboard/Dashboard.tsx, MachineCard.tsx, StatsCard.tsx
│   │   │   ├── sensors/SensorCard.tsx
│   │   │   ├── predictions/RULClock.tsx
│   │   │   └── alerts/AlertPanel.tsx
│   │   ├── hooks/useWebSocket.ts
│   │   ├── stores/sensorStore.ts
│   │   ├── lib/socket.ts, utils.ts, api.ts
│   │   ├── types/index.ts
│   │   └── App.tsx, main.tsx, index.css
│   ├── package.json
│   └── vercel.json
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── api/routes.py, websocket.py
│   │   ├── models/schemas.py, database.py
│   │   └── services/sensor_simulator.py, alert_service.py, prediction_service.py
│   ├── requirements.txt
│   └── Dockerfile, railway.json
├── docs/
│   ├── SESSION_HANDOFF.md (this file)
│   └── DEPLOYMENT.md
└── README.md
```

---

# SECTION 9: FOR NEW AI SESSION

Tell the AI:
> "Read docs/SESSION_HANDOFF.md in C:\Users\dovra\OneDrive\Desktop\Project2 Ai_ML and continue where we left off. Check the progress tracker and day-by-day plan to see what's next."

---

# SECTION 10: QUESTIONS TO ASK DAD

When talking to your father about his work at Petronas:

1. **Equipment**: What types of compressors/pumps do you monitor?
2. **Sensors**: What vibration sensors are installed? (DE_VER_VIB, NDE_AX_VIB style?)
3. **Thresholds**: What are the normal, warning, and critical limits?
4. **Current System**: What do you like/dislike about PI Vision?
5. **Missing Features**: What does PI Vision NOT do that you wish it did?
6. **Fire Incident**: What equipment was involved? What sensors could have warned earlier?
7. **Speed**: How fast do current alerts reach you?

---

# SECTION 11: PRICING STRATEGY

## Pricing Tiers (Draft)

| Tier | Price | Sensors | Users | Features |
|------|-------|---------|-------|----------|
| Starter | $500/mo | Up to 100 | 5 | Basic dashboard, email alerts |
| Professional | $2,000/mo | Up to 500 | 20 | + Historical data, reports |
| Enterprise | $5,000+/mo | Unlimited | Unlimited | + SSO, on-premise, SLA |

## Compared to Competitors
- AVEVA PI: $50,000-500,000/year
- Our Enterprise: $60,000/year (maximum)
- **We are 10x cheaper minimum**

---

# SECTION 12: CONTACT & BUSINESS

For enterprise inquiries: [Add email later]
GitHub: https://github.com/MD-Code404/predictive-maintenance-ai

---

*This document is automatically updated. Last update: January 22, 2026*
