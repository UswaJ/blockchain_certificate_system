# Free Deployment Guide (Recruiter-Ready)

This project can be deployed for free using one of these options:

1. Streamlit Community Cloud (fastest and easiest)
2. Oracle Cloud Always Free VM (more control)

## Option 1: Streamlit Community Cloud (recommended first)

### 1. Push code to GitHub

```bash
git add .
git commit -m "Prepare app for free deployment"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

### 2. Deploy from Streamlit Cloud

1. Open `https://share.streamlit.io`
2. Sign in with GitHub
3. Click `New app`
4. Select your repository and branch `main`
5. Set main file path to `app.py`
6. Click `Deploy`

### 3. Share with recruiters

Use the generated public URL in your CV, LinkedIn, and portfolio.

### Important notes for free tier

- App can sleep/restart based on platform load.
- Startup can be slow (cold start).
- Local files (`ledger.json`, generated PDFs) are not guaranteed to persist forever.

## Option 2: Oracle Cloud Always Free VM (best free uptime control)

This repository includes helper files:

- `deploy/oracle/setup_server.sh`
- `deploy/oracle/certchain-streamlit.service`

### 1. Create VM

1. Create an Oracle Cloud account
2. Create an Always Free Ubuntu VM
3. Open inbound TCP port `80` in security rules

### 2. Connect and deploy

```bash
ssh ubuntu@<vm_public_ip>

# Run on VM
curl -O https://raw.githubusercontent.com/<your-user>/<your-repo>/main/deploy/oracle/setup_server.sh
chmod +x setup_server.sh
./setup_server.sh https://github.com/<your-user>/<your-repo>.git
```

### 3. Verify

- Open `http://<vm_public_ip>/`
- Check service logs if needed:

```bash
sudo journalctl -u certchain-streamlit -f
```

## Optional: custom domain with free SSL

After VM deployment, add a domain and run:

```bash
sudo apt-get install -y certbot python3-certbot-nginx
sudo certbot --nginx -d <your-domain>
```

## Reliability checklist

1. Keep `.venv` and caches out of git.
2. Never commit private keys or secrets.
3. Expect ephemeral local storage on hosted free platforms.
4. Back up `ledger.json` regularly if you rely on it.
