# Real-Time Driver Tracking System

A real-time logistics tracking backend system built using FastAPI, Redis, and WebSockets.  
The project simulates live driver tracking workflows similar to logistics and ride-booking platforms like Porter and Uber.

---

# Features

- Real-time driver location updates using WebSockets
- Redis Pub/Sub for event-driven communication
- Asynchronous backend handling using FastAPI
- Live tracking simulation for logistics workflows
- Multiple concurrent client connections
- Lightweight scalable backend architecture

---

# Tech Stack

- FastAPI
- Redis
- WebSockets
- Python
- Docker (for Redis)

---

# Project Structure

```bash
driver-tracking-system/
│
├── main.py
├── redis_service.py
├── requirements.txt
└── README.md