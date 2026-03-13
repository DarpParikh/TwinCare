## Production Deployment Guide

### Docker Deployment

#### 1. Create Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health-check')"

# Run application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 2. Create .dockerignore

```
__pycache__
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.env
.git
.gitignore
README.md
```

#### 3. Build and Run

```bash
# Build image
docker build -t digital-twin-backend:latest .

# Run container
docker run -d \
  --name digital-twin-backend \
  -p 8000:8000 \
  --env-file .env \
  digital-twin-backend:latest

# View logs
docker logs -f digital-twin-backend

# Stop container
docker stop digital-twin-backend
```

---

### AWS EC2 Deployment

#### 1. Launch EC2 Instance

- AMI: Ubuntu 22.04 LTS
- Instance Type: t3.medium (minimum)
- Security Group: Allow ports 80, 443, 8000

#### 2. Connect and Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install -y python3.11 python3-pip python3-venv git

# Clone repository
git clone <your-repo-url>
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
nano .env
# Add your configuration
```

#### 3. Setup Systemd Service

Create `/etc/systemd/system/digital-twin-backend.service`:

```ini
[Unit]
Description=AI Digital Twin Healthcare Backend
After=network.target

[Service]
Type=notify
User=ubuntu
WorkingDirectory=/home/ubuntu/backend
Environment="PATH=/home/ubuntu/backend/venv/bin"
EnvironmentFile=/home/ubuntu/backend/.env
ExecStart=/home/ubuntu/backend/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable digital-twin-backend
sudo systemctl start digital-twin-backend
sudo systemctl status digital-twin-backend
```

#### 4. Setup Nginx Reverse Proxy

Install Nginx:

```bash
sudo apt install -y nginx
```

Create `/etc/nginx/sites-available/digital-twin-backend`:

```nginx
upstream backend {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com;

    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    # SSL certificates (use Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "DENY" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Proxy settings
    location / {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 60s;
        proxy_connect_timeout 60s;
    }
}
```

Enable site:

```bash
sudo ln -s /etc/nginx/sites-available/digital-twin-backend /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 5. Setup SSL with Let's Encrypt

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot certonly --nginx -d your-domain.com
```

---

### AWS RDS for MongoDB

Use MongoDB Atlas instead (recommended):

1. Create cluster at https://www.mongodb.com/atlas
2. Configure IP whitelist
3. Create database user
4. Get connection string
5. Update `.env` with connection string

---

### Environment Variables for Production

```env
MONGODB_URI=mongodb+srv://prod_user:prod_password@cluster0.xxxxx.mongodb.net/digital_twin_health?retryWrites=true&w=majority
SECRET_KEY=your-very-long-random-secret-key-min-32-chars
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate secure SECRET_KEY:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

### Monitoring and Logging

#### CloudWatch (AWS)

```python
# Add to main.py
import logging
import watchtower

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.addHandler(watchtower.CloudWatchLogHandler())
```

#### Application Logs

```bash
# View logs
sudo journalctl -u digital-twin-backend -f

# Rotate logs
sudo logrotate -f /etc/logrotate.d/digital-twin-backend
```

---

### Performance Optimization

1. **Enable Caching**:
   - Add Redis for session caching
   - Cache health predictions

2. **Database Indexing**:
   ```javascript
   db.users.createIndex({ "email": 1 })
   db.health_records.createIndex({ "user_id": 1, "timestamp": -1 })
   db.predictions.createIndex({ "user_id": 1, "timestamp": -1 })
   ```

3. **Load Balancing**:
   - Use AWS ELB/ALB
   - Run multiple backend instances

4. **CDN**:
   - Use CloudFront for static assets
   - Cache API responses

---

### Security Checklist

- [ ] Use strong SECRET_KEY (min 32 characters)
- [ ] Enable HTTPS/SSL
- [ ] Restrict CORS origins
- [ ] Enable MongoDB IP whitelist
- [ ] Use environment variables for secrets
- [ ] Regular security updates
- [ ] Enable request logging
- [ ] Setup monitoring and alerts
- [ ] Regular backups
- [ ] Rate limiting middleware
- [ ] Input validation
- [ ] SQL injection prevention (N/A for MongoDB)

---

### Backup Strategy

#### MongoDB Atlas Automated Backups

1. Enable in cluster settings
2. Set retention to 30 days
3. Test restore procedures

#### Manual Backup

```bash
mongodump --uri "mongodb+srv://user:password@cluster.mongodb.net/digital_twin_health" \
  --out ./backup_$(date +%Y%m%d)
```

---

### Scaling

1. **Horizontal Scaling**:
   - Run multiple backend instances
   - Use load balancer
   - Share session store (Redis)

2. **Vertical Scaling**:
   - Increase EC2 instance size
   - Increase MongoDB cluster resources

3. **Database Optimization**:
   - Add indexes
   - Archive old data
   - Use connection pooling

---

### Troubleshooting

**502 Bad Gateway**:
- Check backend service status
- Check Nginx logs: `sudo tail -f /var/log/nginx/error.log`

**Connection Timeout**:
- Check MongoDB Atlas IP whitelist
- Check security groups

**High Memory Usage**:
- Check for memory leaks
- Increase instance size
- Enable garbage collection

---

### Rollback Procedure

```bash
# Stop current version
sudo systemctl stop digital-twin-backend

# Checkout previous version
git checkout <previous-commit>

# Reinstall dependencies if needed
pip install -r requirements.txt

# Start service
sudo systemctl start digital-twin-backend
```
