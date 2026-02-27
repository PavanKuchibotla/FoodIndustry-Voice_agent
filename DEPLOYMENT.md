# 🚀 Deployment Guide

## Smart Food Inventory Management System - Production Deployment

---

## 📋 Pre-Deployment Checklist

### Backend
- [ ] Change `SECRET_KEY` to a secure random value
- [ ] Update `DATABASE_URL` to production database (PostgreSQL)
- [ ] Set `DEBUG = False`
- [ ] Configure `CORS_ORIGINS` for production domain
- [ ] Setup database backups
- [ ] Configure logging
- [ ] Setup monitoring/alerting
- [ ] Create production `.env` file

### Frontend
- [ ] Update `VITE_API_URL` to production backend
- [ ] Build production bundle: `npm run build`
- [ ] Test build locally: `npm run preview`
- [ ] Minify CSS and JavaScript
- [ ] Setup CDN for static assets
- [ ] Configure compression

### Infrastructure
- [ ] Setup SSL/HTTPS certificates
- [ ] Configure firewall rules
- [ ] Setup load balancer (if needed)
- [ ] Configure auto-scaling
- [ ] Setup monitoring dashboard

---

## 🐳 Docker Deployment

### Build Production Images

```bash
# Backend image
cd backend
docker build -t foodinv-backend:1.0.0 .

# Frontend image
cd ../frontend
docker build -t foodinv-frontend:1.0.0 .

# Tag for registry
docker tag foodinv-backend:1.0.0 your-registry/foodinv-backend:1.0.0
docker tag foodinv-frontend:1.0.0 your-registry/foodinv-frontend:1.0.0

# Push to registry
docker push your-registry/foodinv-backend:1.0.0
docker push your-registry/foodinv-frontend:1.0.0
```

### Docker Compose Production

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  backend:
    image: your-registry/foodinv-backend:1.0.0
    environment:
      DATABASE_URL: postgresql://user:password@postgres:5432/foodinv
      SECRET_KEY: ${SECRET_KEY}
    ports:
      - "8000:8000"
    depends_on:
      - postgres
    networks:
      - app-network

  frontend:
    image: your-registry/foodinv-frontend:1.0.0
    ports:
      - "80:3000"
    networks:
      - app-network

  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: foodinv
      POSTGRES_USER: foodinv_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - app-network

volumes:
  postgres-data:

networks:
  app-network:
```

---

## ☁️ Cloud Platform Deployment

### Option 1: Heroku (Easiest)

#### Background
Heroku is a Platform-as-a-Service (PaaS) that makes deployment simple.

#### Steps

**1. Create Heroku App**
```bash
heroku login
heroku create foodinv-backend
```

**2. Create Procfile** (root directory)
```
web: cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

**3. Set Environment Variables**
```bash
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set DATABASE_URL="postgresql://..."
heroku config:set CORS_ORIGINS='["https://foodinv-frontend.herokuapp.com"]'
```

**4. Deploy**
```bash
git push heroku main
```

**For Frontend (Vercel)**
```bash
npm install -g vercel
vercel --prod
```

---

### Option 2: AWS (Scalable)

#### Architecture
- **Frontend**: S3 + CloudFront CDN
- **Backend**: Elastic Container Service (ECS) + RDS
- **Database**: RDS PostgreSQL

#### Steps

**1. Push Docker Images to ECR**
```bash
# Create ECR repository
aws ecr create-repository --repository-name foodinv-backend

# Login
aws ecr get-login-password | docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com

# Push image
docker tag foodinv-backend:1.0.0 123456789.dkr.ecr.us-east-1.amazonaws.com/foodinv-backend:1.0.0
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/foodinv-backend:1.0.0
```

**2. Create RDS PostgreSQL Database**
```bash
aws rds create-db-instance \
  --db-instance-identifier foodinv-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username admin \
  --master-user-password "secure-password" \
  --allocated-storage 20
```

**3. Create ECS Cluster**
```bash
aws ecs create-cluster --cluster-name foodinv-cluster
```

**4. Deploy to S3 + CloudFront (Frontend)**
```bash
cd frontend
npm run build

aws s3 sync dist/ s3://foodinv-bucket/
aws cloudfront create-invalidation --distribution-id E123EXAMPLE --paths "/*"
```

---

### Option 3: DigitalOcean (Cost-Effective)

#### Steps

**1. Create Droplet**
```bash
# Create Ubuntu 22.04 droplet (4GB RAM, 2 CPU - $12/month)
# SSH into droplet
ssh root@your-droplet-ip
```

**2. Install Docker**
```bash
apt-get update
apt-get install docker.io docker-compose

# Add user to docker group
usermod -aG docker $USER
```

**3. Deploy Application**
```bash
git clone your-repo-url
cd smart-food-inventory

# Create production .env
cat > backend/.env << EOF
DATABASE_URL=postgresql://user:pass@localhost/foodinv
SECRET_KEY=$(openssl rand -hex 32)
EOF

# Start with Docker Compose
docker-compose -f docker-compose.prod.yml up -d
```

**4. Setup Nginx Reverse Proxy**
```bash
apt-get install nginx

# Create /etc/nginx/sites-available/foodinv
```

---

### Option 4: Azure (Enterprise)

#### Steps

**1. Create Container Registry**
```bash
az acr create --resource-group myResourceGroup \
  --name myfoodinvregistry --sku Basic
```

**2. Push Docker Images**
```bash
az acr build --registry myfoodinvregistry \
  --image foodinv-backend:1.0.0 \
  ./backend
```

**3. Create App Service**
```bash
az appservice plan create --name foodinvplan \
  --resource-group myResourceGroup --sku B1 --is-linux

az webapp create --resource-group myResourceGroup \
  --plan foodinvplan --name foodinv-backend \
  --deployment-container-image-name myfoodinvregistry.azurecr.io/foodinv-backend:1.0.0
```

**4. Create PostgreSQL Database**
```bash
az postgres server create \
  --resource-group myResourceGroup \
  --name foodinv-postgres \
  --location eastus \
  --admin-user dbadmin
```

---

## 🔐 Production Security Configuration

### Backend (.env Production)
```env
DATABASE_URL=postgresql://user:password@db-host:5432/foodinv
SECRET_KEY=generate-secure-key-$(openssl rand -hex 32)
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
API_V1_STR=/api/v1
PROJECT_NAME=FoodInv Production
CORS_ORIGINS=["https://yourdomain.com"]
DEBUG=False
WORKERS=4
TIMEOUT=120
```

### Nginx Configuration
```nginx
upstream foodinv_backend {
    server 127.0.0.1:8000;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/ssl/certs/your-cert.crt;
    ssl_certificate_key /etc/ssl/private/your-key.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # Redirect HTTP to HTTPS
    if ($scheme != "https") {
        return 301 https://$server_name$request_uri;
    }

    # Backend API
    location /api {
        proxy_pass http://foodinv_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 60s;
    }

    # Frontend
    location / {
        alias /var/www/foodinv/dist/;
        try_files $uri $uri/ /index.html;
    }

    # Gzip compression
    gzip on;
    gzip_types text/plain text/css application/json application/javascript;
}
```

---

## 📊 Monitoring & Logging

### Application Monitoring Setup

**1. Prometheus Metrics** (Optional)
```python
# Add to backend/app/main.py
from prometheus_client import Counter, Histogram
from prometheus_fastapi_instrumentator import Instrumentator

Instrumentator().instrument(app).expose(app)
```

**2. ELK Stack** (Elasticsearch, Logstash, Kibana)
```yaml
# docker-compose.yml additions
elasticsearch:
  image: docker.elastic.co/elasticsearch/elasticsearch:8.0.0
  environment:
    - discovery.type=single-node
  ports:
    - "9200:9200"

kibana:
  image: docker.elastic.co/kibana/kibana:8.0.0
  ports:
    - "5601:5601"
```

**3. Sentry Error Tracking**
```python
# backend/app/main.py
import sentry_sdk
sentry_sdk.init("your-sentry-dsn")
```

---

## 🔄 CI/CD Pipeline (GitHub Actions)

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy Production

on:
  push:
    branches: [ main ]

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Build Docker Images
        run: |
          docker build -t foodinv-backend:${{ github.sha }} ./backend
          docker build -t foodinv-frontend:${{ github.sha }} ./frontend

      - name: Push to Docker Registry
        run: |
          echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USER }} --password-stdin
          docker push foodinv-backend:${{ github.sha }}
          docker push foodinv-frontend:${{ github.sha }}

      - name: Deploy to Production
        run: |
          ssh -i ${{ secrets.DEPLOY_KEY }} user@server
          cd /app
          docker-compose pull
          docker-compose up -d
```

---

## 📈 Post-Deployment

### Health Checks
```bash
# Check backend health
curl https://yourdomain.com/health

# Check API documentation
https://yourdomain.com/api/docs

# Check frontend
https://yourdomain.com
```

### Database Backups
```bash
# Daily backup schedule (crontab)
0 2 * * * pg_dump -U foodinv_user foodinv > /backups/foodinv-$(date +\%Y\%m\%d).sql

# Upload to S3
0 3 * * * aws s3 cp /backups/ s3://my-bucket/backups/ --recursive
```

### Update Strategy
```bash
# Rolling updates (no downtime)
docker-compose -f docker-compose.prod.yml up -d --no-deps --build backend
docker-compose -f docker-compose.prod.yml up -d --no-deps --build frontend
```

---

## 🎯 Performance Optimization

### Backend
- Use PostgreSQL connection pooling
- Enable query caching
- Implement rate limiting
- Add API pagination
- Use async operations

### Frontend
- Enable gzip compression
- Use CDN for static assets
- Implement code splitting
- Cache API responses
- Lazy load components

### Database
- Add indexes on frequent queries
- Archive old logs
- Optimize queries
- Setup read replicas
- Monitor slow queries

---

## 📞 Troubleshooting Production Issues

### Database Connection Issues
```bash
# Check PostgreSQL connection
psql -h db-host -U username -d foodinv -c "SELECT 1"

# Check connection pool
SELECT * FROM pg_stat_activity WHERE datname = 'foodinv';
```

### Backend Errors
```bash
# Check logs
docker logs container-name

# SSH to container
docker exec -it container-name bash
```

### Frontend Blank Page
```bash
# Check browser console
# Verify API_URL is correct
# Check CORS settings
```

---

## 🎉 Deployment Successful!

Your Smart Food Inventory Management system is now live! 🚀

- **Monitor**: Setup alerts for uptime and errors
- **Scale**: Increase resources as needed
- **Backup**: Regular database backups
- **Update**: Deploy changes smoothly
- **Support**: Keep logs and monitor performance

---

## 📚 Additional Resources

- [Docker Production Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [React Production Build](https://react.dev/learn/start-a-new-react-project#production-grade-react-frameworks)
- [PostgreSQL Performance](https://wiki.postgresql.org/wiki/Performance_Optimization)

Happy deploying! 🌟
