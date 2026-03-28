# Quick Fix: "Failed to fetch" Error

## The Problem
When you click "Start Building" in the dashboard, you see "Failed to fetch" error.

## The Solution (3 Steps)

### Step 1: Get GitHub Token
1. Visit: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it "CodePilot AI"
4. Don't select any scopes
5. Click "Generate token"
6. **Copy the token** (starts with `ghp_`)

### Step 2: Update Backend Config
1. Open file: `Backend/.env`
2. Find this line:
   ```
   GITHUB_TOKEN=your_github_token_here
   ```
3. Replace with your token:
   ```
   GITHUB_TOKEN=ghp_YOUR_ACTUAL_TOKEN_HERE
   ```
4. Save the file

### Step 3: Restart Backend
The backend should auto-reload. If not, restart it:

**Windows (PowerShell):**
```powershell
cd Backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Mac/Linux:**
```bash
cd Backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Verify It Works

1. Open http://localhost:8000/health in your browser
2. You should see: `{"status":"healthy",...}`
3. Go back to http://localhost:3000
4. Try "Start Building" again

## Still Not Working?

### Check Backend is Running
```bash
curl http://localhost:8000/health
```

Should return JSON with `"status":"healthy"`

### Check Frontend Environment
File `Frontend/.env.local` should contain:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Check Browser Console
1. Open browser DevTools (F12)
2. Go to Console tab
3. Look for error messages
4. Common issues:
   - "Failed to fetch" = Backend not running or wrong URL
   - "401 Unauthorized" = Token issue (shouldn't happen in dev mode)
   - "CORS error" = Backend CORS misconfigured

### Run Setup Verification
```bash
python test_setup.py
```

This will check all your configuration.

## Why This Happens

The backend uses GitHub's AI API (GPT-4) to generate code. It needs a GitHub token to authenticate with the API. Without a valid token, the API calls fail, causing the "Failed to fetch" error.

## Need More Help?

See `SETUP_GUIDE.md` for complete setup instructions.
