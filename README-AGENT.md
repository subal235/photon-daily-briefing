# 🧠 Daily Briefing iMessage Agent

> A text-native agent for daily decision-making, powered by [Photon iMessage Kit](https://github.com/photon-hq/imessage-kit).

**Daily Briefing** is an AI-powered morning assistant that lives entirely inside your iMessage. It compresses your fragmented inputs (weather, calendar, tasks) into a single, clear priority for the day.

---

## 🧩 The Core Problem

Most AI tools require users to open apps and ask structured questions. We're building agents that come to you — inside messaging — and proactively simplify decisions.

- **Pull-based to Push-based**: No more context switching. Just text "good morning".
- **Decision Bottleneck**: The morning is full of too many inputs. We provide one clear direction.

## 🚀 Features

- **☀️ Smart Weather**: Hyper-local weather data (Bangalore by default).
- **📅 Calendar Integration**: Summarizes your upcoming events.
- **🔥 AI Priority (GPT-4o)**: Reason through your busy schedule to pick the *one thing* that matters most.
- **🐳 Docker Ready**: Zero-config deployment for the agent brain.

---

## 🛠️ Setup

### 1. Prerequisites
- **macOS** (Required for iMessage Kit)
- **Node.js 20+** or **Bun**
- **Docker**
- **Full Disk Access**: Grant permission to your terminal/IDE in *System Settings → Privacy & Security → Full Disk Access*.

### 2. Configure Environment
Create `imessage-agent/.env`:
```bash
WEATHER_API_KEY=your_openweathermap_key
OPENAI_API_KEY=your_openai_key  # Optional for AI priority
```

### 3. Start the Agent Brain
```bash
cd imessage-agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 4. Start the iMessage Bridge
In a new terminal:
```bash
bun run agent
```

---

## 📱 Usage

Just send **"good morning"** or **"gm"** to yourself (or have a friend send it to you).

**Example Output:**
> Good morning ☀️
> 
> Bangalore: 28°C, Clear
> 
> You have:
> • 10:00 AM — Team Standup
> • 1:00 PM — Investor Call
> • 4:30 PM — Deep Work Session
> 
> Priority:
> Prepare for the Investor Call. It's the most critical meeting for today's funding goals.

---

## 🏗️ Architecture

- **Photon iMessage Kit**: The bridge between macOS iMessage and the agent.
- **FastAPI (Python)**: The "brain" of the agent, handling logic and API integrations.
- **Docker**: Ensures the agent environment is reproducible and isolated.

---

## 📄 License
MIT

---

### About the SDK
This agent is built using the [Photon iMessage Kit](./docs). Check out the [original README](./docs/README-SDK.md) for more details on building your own agents.
