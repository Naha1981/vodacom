# Vodacom AI Suite - Docker Startup Guide

## 🚀 Quick Start

### Prerequisites
- Docker Desktop installed and running
- 8GB+ RAM available
- Ports 3000, 5432, 6000, 8001-8004 available

### Start Everything
```bash
docker-compose up --build
```

### Check Status
```bash
docker-compose ps
```

### Stop Everything
```bash
docker-compose down
```

### Reset Database
```bash
docker-compose down -v
docker-compose up --build
```

## 🌐 Access Points

Once all services are running:

- **Dashboard**: http://localhost:3000
- **Fraud Service**: http://localhost:8001
- **Churn Service**: http://localhost:8002  
- **Maintenance Service**: http://localhost:8003
- **Aggregator**: http://localhost:8004
- **Vodacom Simulator**: http://localhost:6000
- **PostgreSQL**: localhost:5432 (user: vodacom_user, db: vodacom_ai)

## 🔧 Development

### View logs for specific service
```bash
docker-compose logs -f fraud_service
docker-compose logs -f dashboard
```

### Rebuild single service
```bash
docker-compose build fraud_service
docker-compose up -d fraud_service
```

### Connect to database
```bash
docker-compose exec postgres psql -U vodacom_user -d vodacom_ai
```

## 📊 Testing

### Health checks
- http://localhost:8001/health (Fraud)
- http://localhost:8002/health (Churn)
- http://localhost:8003/health (Maintenance)
- http://localhost:8004/health (Aggregator)
- http://localhost:6000/health (Simulator)

### API endpoints
- http://localhost:8001/vodacom/alerts (Fraud data)
- http://localhost:8002/vodacom/predictions (Churn data)
- http://localhost:8003/vodacom/devices (Maintenance data)
- http://localhost:6000/realtime/dashboard (Live simulator data)

## 🎯 For Your Vodacom Pitch

1. **Start the system**: `docker-compose up --build`
2. **Open dashboard**: http://localhost:3000
3. **Show live data**: The dashboard updates with realistic Lesotho telecom data
4. **Demonstrate integration**: Point to simulator endpoints showing "Vodacom API" structure
5. **Explain transition**: "When you provide real APIs, we just change these URLs"

## 🐛 Troubleshooting

### If services won't start
```bash
docker-compose down
docker system prune -f
docker-compose up --build
```

### If database connection fails
```bash
docker-compose restart postgres
sleep 10
docker-compose restart fraud_service churn_service maintenance_service
```

### If ports are in use
Check what's using the ports:
```bash
netstat -ano | findstr :8001
netstat -ano | findstr :3000
```

Stop any conflicting services or change ports in docker-compose.yml