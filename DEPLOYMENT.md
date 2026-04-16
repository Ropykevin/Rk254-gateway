# Flask Payment Integrations Deployment Guide (Docker + CI/CD)

This guide deploys the app by shipping Docker images only. No source code is copied to the VPS.

## 1) What is included

- `Dockerfile`: Production image with Gunicorn (`app:app`) on internal port `5000`.
- `docker-compose.yml`: Runs app + Nginx with `restart: always`.
- `nginx.conf`: Reverse proxy from port `80` to Flask container.
- `.github/workflows/deploy.yml`: CI/CD pipeline on push to `main`.
- `.env.example`: Template for runtime secrets.

## 2) One-time local setup

1. Ensure `requirements.txt` contains `gunicorn`.
2. Commit and push this repository to GitHub.
3. Create Docker Hub repository: `payment-integrations`.

## 3) One-time GitHub setup (Secrets)

In GitHub repository settings, add:

- `DOCKER_USERNAME`
- `DOCKER_PASSWORD`
- `VPS_HOST`
- `VPS_USER`
- `VPS_SSH_KEY`

`VPS_SSH_KEY` should be your private key content (the matching public key must be on the VPS in `~/.ssh/authorized_keys` for `VPS_USER`).

## 4) One-time VPS setup

SSH into the VPS and run:

```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Create deployment folder:

```bash
sudo mkdir -p /opt/payment-integrations
sudo chown -R $USER:$USER /opt/payment-integrations
cd /opt/payment-integrations
```

Copy only these files into `/opt/payment-integrations`:

- `docker-compose.yml`
- `nginx.conf`
- `.env` (create from `.env.example` with real values)

Example `.env` keys:

- `SECRET_KEY`
- `PAYSTACK_SECRET_KEY`
- `MPESA_CONSUMER_KEY_ID`
- `MPESA_CONSUMER_SECRET_KEY`
- `DOCKER_USERNAME`

## 5) First run on VPS

After your first successful GitHub Actions image push:

```bash
cd /opt/payment-integrations
docker compose pull
docker compose up -d
docker compose ps
```

App flow:

- Nginx listens on `80` (and `443` reserved for future SSL)
- Nginx proxies traffic to `web:5000`
- Flask runs under Gunicorn inside the `web` container

## 6) CI/CD update flow

Every push to `main` triggers:

1. Build Docker image
2. Tag image with `latest` and short commit SHA
3. Push image to Docker Hub
4. SSH into VPS
5. Run:
   - `docker compose pull`
   - `docker compose up -d`

This guarantees the VPS deploys containers from Docker Hub only (no source-code sync/copy step).

## 7) SSL later with Certbot

`nginx.conf` is HTTP-ready now. Later you can add Certbot and update Nginx server blocks for HTTPS (`443`) without changing app container internals.
