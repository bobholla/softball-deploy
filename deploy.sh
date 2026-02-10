#!/bin/bash
# Deployment script for Softball Apps on Ubuntu Server
# Run this script with sudo on the Ubuntu server

set -e

# Configuration
SCHEDULE_DOMAIN="schedule.softballdynasty.com"
COLLEGES_DOMAIN="colleges.softballdynasty.com"
SCHEDULE_DIR="/var/www/$SCHEDULE_DOMAIN"
COLLEGES_DIR="/var/www/$COLLEGES_DOMAIN"
DEPLOY_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=========================================="
echo "Softball Apps Deployment Script"
echo "=========================================="
echo ""

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "Please run with sudo: sudo ./deploy.sh"
    exit 1
fi

# Detect the deploy directory (where this script lives)
echo "Deploy directory: $DEPLOY_DIR"
echo ""

# ==========================================
# Step 1: Install required packages
# ==========================================
echo "[1/8] Installing required packages..."
apt update
apt install -y nginx python3 python3-venv python3-pip certbot python3-certbot-nginx

# ==========================================
# Step 2: Create web directories
# ==========================================
echo ""
echo "[2/8] Creating web directories..."
mkdir -p "$SCHEDULE_DIR"
mkdir -p "$COLLEGES_DIR"

# ==========================================
# Step 3: Deploy Schedule app (static files)
# ==========================================
echo ""
echo "[3/8] Deploying Schedule app..."
if [ -d "$DEPLOY_DIR/schedule" ]; then
    cp -r "$DEPLOY_DIR/schedule/"* "$SCHEDULE_DIR/"
    chown -R www-data:www-data "$SCHEDULE_DIR"
    echo "  Schedule app deployed to $SCHEDULE_DIR"
else
    echo "  WARNING: schedule/ directory not found in deploy folder"
fi

# ==========================================
# Step 4: Deploy Colleges app (Flask)
# ==========================================
echo ""
echo "[4/8] Deploying Colleges app..."
if [ -d "$DEPLOY_DIR/colleges" ]; then
    cp -r "$DEPLOY_DIR/colleges/"* "$COLLEGES_DIR/"

    # Create Python virtual environment
    echo "  Creating Python virtual environment..."
    python3 -m venv "$COLLEGES_DIR/venv"

    # Install dependencies
    echo "  Installing Python dependencies..."
    "$COLLEGES_DIR/venv/bin/pip" install --upgrade pip
    "$COLLEGES_DIR/venv/bin/pip" install flask gunicorn

    # Set permissions
    chown -R www-data:www-data "$COLLEGES_DIR"

    echo "  Colleges app deployed to $COLLEGES_DIR"
else
    echo "  WARNING: colleges/ directory not found in deploy folder"
fi

# ==========================================
# Step 5: Configure nginx
# ==========================================
echo ""
echo "[5/8] Configuring nginx..."

# Copy nginx configs
if [ -f "$DEPLOY_DIR/nginx/schedule.conf" ]; then
    cp "$DEPLOY_DIR/nginx/schedule.conf" "/etc/nginx/sites-available/$SCHEDULE_DOMAIN"
    ln -sf "/etc/nginx/sites-available/$SCHEDULE_DOMAIN" "/etc/nginx/sites-enabled/"
    echo "  Schedule nginx config installed"
fi

if [ -f "$DEPLOY_DIR/nginx/colleges.conf" ]; then
    cp "$DEPLOY_DIR/nginx/colleges.conf" "/etc/nginx/sites-available/$COLLEGES_DOMAIN"
    ln -sf "/etc/nginx/sites-available/$COLLEGES_DOMAIN" "/etc/nginx/sites-enabled/"
    echo "  Colleges nginx config installed"
fi

# Remove default site if exists
rm -f /etc/nginx/sites-enabled/default

# Test nginx config
echo "  Testing nginx configuration..."
nginx -t

# Reload nginx
systemctl reload nginx
echo "  nginx reloaded"

# ==========================================
# Step 6: Set up systemd service for Flask
# ==========================================
echo ""
echo "[6/8] Setting up Colleges Flask service..."

if [ -f "$DEPLOY_DIR/colleges.service" ]; then
    cp "$DEPLOY_DIR/colleges.service" /etc/systemd/system/colleges.service
    systemctl daemon-reload
    systemctl enable colleges.service
    systemctl start colleges.service
    echo "  Colleges service started and enabled"
else
    echo "  WARNING: colleges.service file not found"
fi

# ==========================================
# Step 7: Configure firewall
# ==========================================
echo ""
echo "[7/8] Configuring firewall..."

# Check if ufw is active
if ufw status | grep -q "Status: active"; then
    ufw allow 80/tcp
    ufw allow 443/tcp
    echo "  Firewall rules added for HTTP (80) and HTTPS (443)"
else
    echo "  UFW not active, skipping firewall configuration"
fi

# ==========================================
# Step 8: SSL Certificates (optional)
# ==========================================
echo ""
echo "[8/8] SSL Certificates"
echo ""
echo "  Before getting SSL certificates, you need to:"
echo "  1. Set up DNS records pointing to this server"
echo "  2. Set up port forwarding on your router (ports 80 and 443)"
echo ""
read -p "  Have you set up DNS and port forwarding? (y/n): " dns_ready

if [ "$dns_ready" = "y" ] || [ "$dns_ready" = "Y" ]; then
    echo ""
    echo "  Getting SSL certificates..."
    certbot --nginx -d "$SCHEDULE_DOMAIN" -d "$COLLEGES_DOMAIN" --non-interactive --agree-tos --email bobbyholladay08@gmail.com
    echo "  SSL certificates installed!"
else
    echo ""
    echo "  Skipping SSL for now. Run this later when DNS is ready:"
    echo "  sudo certbot --nginx -d $SCHEDULE_DOMAIN -d $COLLEGES_DOMAIN"
fi

# ==========================================
# Summary
# ==========================================
echo ""
echo "=========================================="
echo "Deployment Complete!"
echo "=========================================="
echo ""
echo "Services status:"
systemctl status nginx --no-pager -l | head -5
echo ""
systemctl status colleges --no-pager -l | head -5
echo ""
echo "Your apps should be accessible at:"
echo "  - http://$SCHEDULE_DOMAIN (or https:// if SSL was set up)"
echo "  - http://$COLLEGES_DOMAIN (or https:// if SSL was set up)"
echo ""
echo "Useful commands:"
echo "  - Check Colleges app logs: sudo journalctl -u colleges -f"
echo "  - Restart Colleges app: sudo systemctl restart colleges"
echo "  - Check nginx logs: sudo tail -f /var/log/nginx/error.log"
echo ""
