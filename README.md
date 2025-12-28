# Distributed Log Processing, Parsing & Visualization System

## Project Overview

This project demonstrates a simplified distributed logging pipeline designed for scalable microservices environments.

It simulates **multiple application instances writing logs to STDOUT**, which are then:

1. **Captured** via shared pipe files  
2. **Parsed** by a Python log parser  
3. **Transformed into structured JSON**  
4. **Pushed into Loki** for centralized log storage  
5. **Visualized in Grafana** for analysis and monitoring

This architecture showcases log aggregation, normalization, and observability, skills relevant for production-grade distributed systems.

---

## Tech Stack & Design Rationale

### Docker Compose
We containerize all components to simulate real-world microservices deployment and simplify setup.

### Application Services (3 replicas)
Three identical app containers write logs to stdout to simulate a scaled-out service.

### Python Parser
Chosen for:
- rapid development
- simple JSON manipulation
- wide ecosystem (`requests`, parsing libs)

It:
- consumes raw stdout logs
- parses them into structured JSON
- pushes to Loki using `/loki/api/v1/push`

### Grafana Loki
Used as log storage because:
- Loki is optimized for log indexing
- natively integrates with Grafana
- cheaper & lighter than Elasticsearch

### Grafana
Chosen for:
- powerful visualization
- first-class support for Loki
- dashboarding capabilities

This stack reflects modern observability tooling widely adopted across the industry.

### Directory Structure

```
.
├── app/
├── parser/ <------ This is where the parser is located
├── pipe/
├── logs/ <----- This is where the parsed log is located
├── loki-data/
└── docker-compose.yml
```

---

## ▶How to Run the System

### 1. Start Entire Stack

```bash
docker compose up -d --build
```

This will:

- Start 3 app containers
- Start the parser
- Start Loki
- Start Grafana

### 2. Confirm Containers

```bash
docker ps
```

Expected:

- app1, app2, app3
- parser
- loki
- grafana

---

## Visualizing Logs in Grafana

### 1️⃣ Access UI

```
http://localhost:3000
```

Default login:

```
admin / admin
```

### 2️⃣ Add Loki as Data Source

- Connection → Data Sources → Add
- Choose Loki
- URL:

```
http://loki:3100
```

Click **Save & Test**

### 3️⃣ Create Dashboard

- Dashboards → New Dashboard
- Add visualization
- Choose Loki

### 4️⃣ Example Queries

#### All Logs

```
{job="app"}
```

#### Total logs per minute

```
sum(rate({job="app"}[1m]))
```

#### Logs by service

```
sum by(service) (rate({job="app"} | json | __error__="" [1m]))
```

#### Status breakdown

```
count_over_time({job="app"} | json | unwrap status [1m]) by (status)
```

#### Error rate

```
sum(rate({job="app"} | json | status>=500 [1m]))
/
sum(rate({job="app"}[1m]))
```

#### Latency p95

```
quantile_over_time(
  0.95,
  {job="app"} | json | unwrap response | __error__="" [1m]
)
```

---

## 📍 Example Parsed Log

```json
{
  "timestamp": "2025-12-21T19:46:16.321+07:00",
  "service": "service_4",
  "status": 200,
  "response": 11,
  "version": "v1.0.1",
  "user": "user_488",
  "trx": "trx_1138827569",
  "error": false,
  "timestamp_parsed": "2025-12-21T12:46:16.321162"
}
```

Because we push structured JSON to Loki, we can query by fields such as:

- service
- status
- error
- user
- trx
- response latency

---

## ✔️ Outcomes

This project demonstrates:

- log streaming from distributed services
- log aggregation piping
- parsing and structuring into JSON
- pushing logs into Loki
- visualization using Grafana
- building dashboards and LogQL queries

Successfully achieving the required goals:

- capture stdout logs
- parse to JSON
- ingest into Loki
- visualize insights in Grafana

---