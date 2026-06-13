# Redis-Lite Package Setup

This is a complete, containerized package for Redis-Lite, including a functional Python backend and a beautiful React frontend UI.

## Features
- **TCP Server**: A Redis-like TCP server running on port 6379.
- **REST API**: A Flask application that communicates with the KV store and provides an HTTP endpoint (`/api/command`).
- **React UI**: A beautiful, modern interface to interact with your Redis-lite server.
- **Dockerized**: Easy to spin up using a single container.

## Getting Started

1. **Build the container**:
   ```bash
   docker build -t redis-lite .
   ```

2. **Run the container**:
   ```bash
   docker run -p 8080:8080 -p 6379:6379 redis-lite
   ```

3. **Access the Web UI**:
   Open your browser and navigate to `http://localhost:8080`.

4. **Raw TCP Access**:
   You can also connect to the raw TCP server using telnet or netcat:
   ```bash
   telnet localhost 6379
   ```

## Supported Commands
- `SET key value`
- `GET key`
- `DEL key`
- `INFO`
- `QUIT` (Raw TCP only)

## Working Proof

### Web App
![Web App](./web-app.png)

### Query Execution
![Query Execution](./query.png)

### Logs
![Logs](./logs.png)
