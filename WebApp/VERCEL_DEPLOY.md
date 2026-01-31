# TOPSIS Web App - Vercel Deployment

This Flask application is configured for Vercel deployment.

## Live Demo
After deployment, your app will be available at: `https://your-app-name.vercel.app`

## Deploy to Vercel

### Option 1: Using Vercel CLI (Recommended)

1. **Install Vercel CLI:**
```bash
npm install -g vercel
```

2. **Login to Vercel:**
```bash
vercel login
```

3. **Deploy:**
```bash
cd WebApp
vercel
```

4. **Follow prompts:**
   - Link to existing project? → No
   - Project name → `topsis-vaibhavi` (or any name)
   - Directory → `./` (current)
   - Override settings? → No

5. **Production deployment:**
```bash
vercel --prod
```

### Option 2: Using Vercel Dashboard

1. **Go to:** https://vercel.com/
2. **Sign in** with GitHub/GitLab/Bitbucket
3. **Click:** "Add New" → "Project"
4. **Import your Git repository** or **upload folder**
5. Configure:
   - Framework Preset: **Other**
   - Root Directory: **WebApp**
   - Build Command: (leave empty)
   - Output Directory: (leave empty)
6. **Click:** "Deploy"

### Option 3: Connect GitHub Repository

1. **Push to GitHub:**
```bash
cd C:\Users\ASUS\Downloads\Topsis\WebApp
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR-USERNAME/topsis-webapp.git
git push -u origin main
```

2. **Import to Vercel:**
   - Go to https://vercel.com/new
   - Import your GitHub repository
   - Select the WebApp folder as root
   - Deploy

## Important Notes

⚠️ **Email functionality** may have limitations on Vercel:
- SMTP connections might be restricted
- Consider using email APIs like SendGrid, Mailgun, or Resend
- Alternative: Save results to cloud storage and send download link

⚠️ **File uploads** are limited:
- Vercel has a 4.5MB request body limit
- For larger files, use cloud storage (S3, Cloudinary, etc.)

⚠️ **Temporary file storage:**
- Vercel serverless functions use `/tmp` directory
- Files are cleared between invocations
- Consider using Vercel Blob or external storage

## Environment Variables

If you need to set environment variables (like email credentials):

1. **In Vercel Dashboard:**
   - Go to Project Settings → Environment Variables
   - Add:
     - `EMAIL_ADDRESS` = `vaibhavijain1234@gmail.com`
     - `EMAIL_PASSWORD` = `your-app-password`

2. **Update app.py to use env vars:**
```python
import os
from_email = os.environ.get('EMAIL_ADDRESS', 'vaibhavijain1234@gmail.com')
password = os.environ.get('EMAIL_PASSWORD', 'your-password')
```

## Testing Locally

```bash
cd WebApp
python app.py
```

Open: http://localhost:5000

## Vercel Deployment URL

After deployment, you'll get a URL like:
- `https://topsis-vaibhavi.vercel.app`
- `https://your-custom-domain.com` (if configured)

## Files Required for Vercel

- ✅ `app.py` - Main Flask application
- ✅ `requirements.txt` - Python dependencies
- ✅ `vercel.json` - Vercel configuration
- ✅ `templates/` - HTML templates
- ✅ `static/` - CSS/JS files (if any)

All files are ready! Just deploy using one of the methods above.
