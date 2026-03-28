#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   ./setup_server.sh <github_repo_url>
# Example:
#   ./setup_server.sh https://github.com/your-user/blockchain_certificate_system.git

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <github_repo_url>"
  exit 1
fi

REPO_URL="$1"
APP_DIR="/opt/blockchain_certificate_system"

sudo apt-get update -y
sudo apt-get install -y python3 python3-venv python3-pip git nginx

if [ -d "$APP_DIR" ]; then
  sudo rm -rf "$APP_DIR"
fi

sudo git clone "$REPO_URL" "$APP_DIR"
sudo chown -R "$USER":"$USER" "$APP_DIR"

cd "$APP_DIR"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

# Install and start systemd service
sudo cp deploy/oracle/certchain-streamlit.service /etc/systemd/system/certchain-streamlit.service
sudo sed -i "s|^User=.*|User=$USER|" /etc/systemd/system/certchain-streamlit.service
sudo systemctl daemon-reload
sudo systemctl enable certchain-streamlit
sudo systemctl restart certchain-streamlit

# Configure nginx reverse proxy
sudo tee /etc/nginx/sites-available/certchain >/dev/null <<'EOF'
server {
  listen 80;
  server_name _;

  location / {
    proxy_pass http://127.0.0.1:8501;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_cache_bypass $http_upgrade;
  }
}
EOF

sudo ln -sf /etc/nginx/sites-available/certchain /etc/nginx/sites-enabled/certchain
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx

echo "Deployment complete. Visit: http://<your-vm-public-ip>/"
