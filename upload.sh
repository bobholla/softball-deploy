#!/bin/bash
# Upload script for deploying softball apps to Ubuntu server
# Run this from the Windows machine (WSL)

set -e

SERVER="bobby@192.168.1.138"
REMOTE_STAGING="/home/bobby/softball-deploy"

echo "=========================================="
echo "Softball Apps Deployment - Upload Script"
echo "=========================================="
echo ""

# Check if we can reach the server
echo "[1/5] Testing SSH connection to $SERVER..."
if ! ssh -o ConnectTimeout=5 $SERVER "echo 'Connection successful'" 2>/dev/null; then
    echo "ERROR: Cannot connect to $SERVER"
    echo "Make sure:"
    echo "  - The Ubuntu server is running"
    echo "  - You can SSH to it (try: ssh $SERVER)"
    echo "  - Your SSH key is set up"
    exit 1
fi

echo "[2/5] Creating staging directory on server..."
ssh $SERVER "mkdir -p $REMOTE_STAGING/schedule $REMOTE_STAGING/colleges $REMOTE_STAGING/nginx"

echo "[3/5] Uploading Schedule app (React build)..."
# Upload the built dist folder from softball-calendar
scp -r /mnt/d/personal/2026_schedules/softball-calendar/dist/* $SERVER:$REMOTE_STAGING/schedule/

echo "[4/5] Uploading Colleges app (Flask)..."
# Upload the Flask app folder
scp -r /mnt/d/personal/softball/colleges/app/* $SERVER:$REMOTE_STAGING/colleges/

echo "[5/5] Uploading deployment scripts and configs..."
# Upload nginx configs
scp /mnt/d/personal/2026_schedules/deploy/nginx/*.conf $SERVER:$REMOTE_STAGING/nginx/
# Upload systemd service file
scp /mnt/d/personal/2026_schedules/deploy/colleges.service $SERVER:$REMOTE_STAGING/
# Upload the deploy script
scp /mnt/d/personal/2026_schedules/deploy/deploy.sh $SERVER:$REMOTE_STAGING/
# Make deploy script executable
ssh $SERVER "chmod +x $REMOTE_STAGING/deploy.sh"

echo ""
echo "=========================================="
echo "Upload Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "  1. SSH to the server:  ssh $SERVER"
echo "  2. Run the deploy script:"
echo "     cd ~/softball-deploy"
echo "     sudo ./deploy.sh"
echo ""
