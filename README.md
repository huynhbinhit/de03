# De so 4 - Thuc hanh Phat trien Phan mem Ma nguon mo (repo `de03`)

- **Ho ten:** Le Huynh Phuc Binh
- **MSSV:** DH52300120
- **Ung dung:** Web Python (WSGI) ket noi database voi bang `user(id, name)`.

## 1. Cach chay local
```powershell
python check.py
python app.py
```
Mo trinh duyet: `http://localhost:8000`

## 2. Cach chay bang Docker & Docker Compose
```powershell
docker compose up -d --build
```
Mo trinh duyet: `http://localhost:8184`
Du lieu MySQL duoc luu ben vung trong named volume `mysql_data`.

## 3. Cach deploy (CI/CD)
- GitHub Actions workflow nam tai `.github/workflows/deploy.yml`.
- Khi co `push` len nhanh `main` (hoac merge Pull Request vao `main`), workflow tu dong chay `python check.py` va goi `DEPLOY_HOOK` de deploy len Render.
