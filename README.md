# Softball Apps Deployment

This repository contains everything needed to deploy the softball apps to an Ubuntu server.

## Apps Included

1. **Schedule App** (`schedule/`) - Softball calendar built with React
   - URL: https://schedule.softballdynasty.com

2. **Colleges App** (`colleges/`) - College coaches database built with Flask
   - URL: https://colleges.softballdynasty.com

## Directory Structure

```
deploy/
├── schedule/           # React app build files (static)
├── colleges/           # Flask application
├── nginx/
│   ├── schedule.conf   # nginx config for schedule subdomain
│   └── colleges.conf   # nginx config for colleges subdomain
├── colleges.service    # systemd service for Flask app
├── deploy.sh           # Main deployment script
└── README.md           # This file
```

## Deployment Instructions

### Prerequisites

- Ubuntu server (tested on 24.04 LTS)
- SSH access to the server
- Domain pointing to your server's public IP
- Router port forwarding for ports 80 and 443

### Step 1: Clone on Ubuntu Server

```bash
ssh bobby@192.168.1.138
cd ~
git clone https://github.com/YOUR_USERNAME/softball-deploy.git
cd softball-deploy
```

### Step 2: Run the Deploy Script

```bash
sudo ./deploy.sh
```

This script will:
- Install nginx, Python, certbot
- Copy app files to `/var/www/`
- Configure nginx virtual hosts
- Set up the Flask app with gunicorn as a systemd service
- Configure the firewall
- Optionally set up SSL certificates

### Step 3: DNS Configuration

Add these DNS records at your domain registrar:

| Type  | Name     | Value                       |
|-------|----------|------------------------------|
| CNAME | schedule | minecraft-holla.duckdns.org |
| CNAME | colleges | minecraft-holla.duckdns.org |

Or use A records pointing to your public IP.

### Step 4: Router Port Forwarding

Forward these ports to your Ubuntu server (192.168.1.138):
- Port 80 (HTTP)
- Port 443 (HTTPS)

### Step 5: Get SSL Certificates (after DNS propagates)

If you skipped SSL during deployment:
```bash
sudo certbot --nginx -d schedule.softballdynasty.com -d colleges.softballdynasty.com
```

## Updating the Apps

To update after making changes:

1. Push changes to this repo
2. On the server:
   ```bash
   cd ~/softball-deploy
   git pull
   sudo ./deploy.sh
   ```

## Useful Commands

```bash
# Check Colleges app status
sudo systemctl status colleges

# View Colleges app logs
sudo journalctl -u colleges -f

# Restart Colleges app
sudo systemctl restart colleges

# Check nginx status
sudo systemctl status nginx

# View nginx error logs
sudo tail -f /var/log/nginx/error.log
```

## Troubleshooting

### Can't access the sites
1. Check nginx is running: `sudo systemctl status nginx`
2. Check firewall: `sudo ufw status`
3. Check DNS propagation: `nslookup schedule.softballdynasty.com`
4. Check router port forwarding

### Colleges app not working
1. Check service status: `sudo systemctl status colleges`
2. Check logs: `sudo journalctl -u colleges -f`
3. Restart: `sudo systemctl restart colleges`

### SSL certificate issues
1. Make sure DNS is pointing to your server
2. Make sure ports 80 and 443 are open
3. Try: `sudo certbot certonly --nginx -d schedule.softballdynasty.com`
