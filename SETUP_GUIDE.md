# Setup Guide - CodePilot AI

## Quick Fix for "Failed to fetch" Error

The "Failed to fetch" error occurs because the backend needs a GitHub token to access the AI API. Follow these steps:

### 1. Get a GitHub Token

1. Go to https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name like "CodePilot AI"
4. You don't need to select any scopes
5. Click "Generate token"
6. Copy the token (starts with `ghp_`)

### 2. Update Backend Configuration

1. Open `Backend/.env`
2. Replace `your_github_token_here` with your actual token:
   ```
   GITHUB_TOKEN=ghp_your_actual_token_here
   ```
3. Save the file

### 3. Restart the Backend

The backend should automatically reload. If not:

```bash
cd Backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Test the Application

1. Open http://localhost:3000 in your browser
2. Login or register (Firebase auth is bypassed in development mode)
3. Go to Dashboard
4. Try the "Start Building" feature

## Full Setup Instructions

### Prerequisites

- Node.js 22+ and npm
- Python 3.11+
- Git

### Backend Setup

1. Navigate to Backend directory:
   ```bash
   cd Backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create `.env` file (already created):
   ```bash
   cp .env.example .env
   ```

4. Update `.env` with your credentials:
   - `GITHUB_TOKEN`: Your GitHub personal access token
   - `FIREBASE_PROJECT_ID`: Your Firebase project ID (optional for dev)
   - `FIREBASE_CREDENTIALS_PATH`: Path to Firebase credentials (optional for dev)

5. Start the backend:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

6. Backend will be available at: http://localhost:8000
   - API docs: http://localhost:8000/docs
   - Health check: http://localhost:8000/health

### Frontend Setup

1. Navigate to Frontend directory:
   ```bash
   cd Frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create `.env.local` file (already created):
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. Start the frontend:
   ```bash
   npm run dev
   ```

5. Frontend will be available at: http://localhost:3000

## Development Mode Features

### Firebase Authentication Bypass

In development mode (when Firebase credentials are not configured), the backend automatically bypasses authentication and uses a mock user:

- UID: `dev-user`
- Email: `dev@example.com`
- Name: `Development User`

This allows you to test all features without setting up Firebase.

### API Testing

You can test the API directly using the Swagger UI at http://localhost:8000/docs

Example endpoints:
- `GET /health` - Health check
- `POST /ai/build-project` - Build a project with AI
- `POST /hackathon/create-session` - Create hackathon session

## Troubleshooting

### "Failed to fetch" Error

**Cause**: Missing or invalid GitHub token

**Solution**:
1. Verify your GitHub token is correct in `Backend/.env`
2. Make sure the backend is running (check http://localhost:8000/health)
3. Check backend logs for errors
4. Restart the backend after updating the token

### Backend Not Starting

**Cause**: Missing dependencies or port already in use

**Solution**:
1. Install dependencies: `pip install -r requirements.txt`
2. Check if port 8000 is available: `netstat -ano | findstr :8000`
3. Kill the process using port 8000 or use a different port

### Frontend Not Connecting to Backend

**Cause**: Incorrect API URL or CORS issues

**Solution**:
1. Verify `Frontend/.env.local` has: `NEXT_PUBLIC_API_URL=http://localhost:8000`
2. Restart the frontend: `npm run dev`
3. Check browser console for CORS errors
4. Verify backend CORS settings in `Backend/app/main.py`

### Firebase Errors

**Cause**: Missing Firebase credentials

**Solution**:
- For development: Ignore these warnings, authentication is bypassed
- For production: Download Firebase service account key and save as `firebase-credentials.json`

## Production Deployment

### Backend (Railway)

1. Push code to GitHub
2. Connect Railway to your repository
3. Set environment variables in Railway dashboard
4. Deploy

### Frontend (Vercel)

1. Push code to GitHub
2. Import project in Vercel
3. Set environment variables:
   - `NEXT_PUBLIC_API_URL`: Your Railway backend URL
4. Deploy

## Security Notes

- Never commit `.env` files to Git
- Use environment variables for all secrets
- In production, always use proper Firebase authentication
- Rotate API keys regularly
- Use HTTPS in production

## Support

For issues or questions:
1. Check the logs (backend terminal and browser console)
2. Review this guide
3. Check the API documentation at http://localhost:8000/docs
4. Review the README.md files in Backend and Frontend directories
