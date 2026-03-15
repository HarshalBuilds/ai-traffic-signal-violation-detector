# GitHub Upload Guide

## Suggested Repository Names

Based on the project, here are some good repository name suggestions:

### Option 1: Descriptive
```
ai-traffic-signal-violation-detector
```

### Option 2: Short & Catchy
```
traffic-violation-detector
```

### Option 3: Academic Style
```
ai-traffic-signal-detector
```

### Option 4: With Version
```
traffic-rule-detector-yolo
```

**Recommended:** `ai-traffic-signal-violation-detector`

---

## Step-by-Step Guide to Upload to GitHub

### Prerequisites
- A GitHub account (create one at https://github.com)
- Git installed on your computer

---

## Method 1: Using GitHub CLI (Recommended)

### Step 1: Install GitHub CLI

**Windows:**
```bash
# Using winget
winget install GitHub.cli

# Or using chocolatey
choco install gh
```

**Mac:**
```bash
# Using Homebrew
brew install gh
```

**Linux:**
```bash
# For Debian/Ubuntu
sudo apt install gh
```

### Step 2: Authenticate with GitHub

```bash
gh auth login
```

Follow the prompts:
1. Select "GitHub.com"
2. Select "HTTPS"
3. Select "Login with a web browser"
4. Copy the one-time code shown in terminal
5. Paste the code in the browser
6. Authorize GitHub CLI

### Step 3: Prepare Your Project

Before uploading, you may want to clean up the project:

1. **Remove unnecessary files** (optional):
   ```bash
   # Delete violation images (they are just test data)
   del /s ai-detection\static\violations\*.jpg
   rmdir /s ai-detection\static\violations
   rmdir /s static\violations

   # Delete the zip file
   del "AI-Based Traffic Signal Rule Detector System.zip"

   # Delete any cache files
   del /s /q __pycache__
   rmdir /s /q __pycache__
   ```

2. **Update .gitignore** (create if not exists):
   ```
   # Python
   __pycache__/
   *.py[cod]
   *$py.class
   *.so
   .Python
   venv/
   env/
   .venv/

   # IDE
   .vscode/
   .idea/
   *.swp
   *.swo

   # OS
   .DS_Store
   Thumbs.db

   # Project specific
   violations.json
   *.jpg
   ```

### Step 4: Initialize Git Repository

```bash
# Navigate to project folder
cd path/to/sarthakpproject

# Initialize Git
git init
```

### Step 5: Create the Repository on GitHub

```bash
# Create new repository (replace with your chosen name)
gh repo create ai-traffic-signal-violation-detector --public --source=. --description "AI-Based Traffic Signal Rule Detector using YOLOv8 for detecting zebra crossing violations"
```

### Step 6: Commit and Push

```bash
# Add all files
git add .

# Create initial commit
git commit -m "Initial commit - AI Traffic Signal Violation Detector"

# Push to GitHub
git push -u origin main
```

---

## Method 2: Using Git Bash

### Step 1: Install Git

Download from: https://git-scm.com/download/win

### Step 2: Configure Git

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 3: Initialize Repository

```bash
cd path/to/sarthakpproject
git init
```

### Step 4: Create .gitignore File

Create a file named `.gitignore` in the project root:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Project specific
violations.json
*.jpg
```

### Step 5: Add Files to Staging

```bash
git add .
```

### Step 6: Create Commit

```bash
git commit -m "Initial commit - AI Traffic Signal Violation Detector"
```

### Step 7: Create Repository on GitHub Website

1. Go to https://github.com/new
2. Enter repository name: `ai-traffic-signal-violation-detector`
3. Add description: "AI-Based Traffic Signal Rule Detector using YOLOv8 for detecting zebra crossing violations"
4. Select "Public"
5. Click "Create repository"

### Step 8: Connect Local Repo to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-traffic-signal-violation-detector.git
```

### Step 9: Push to GitHub

```bash
git branch -M main
git push -u origin main
```

---

## Method 3: Using GitHub Desktop

### Step 1: Download GitHub Desktop

Download from: https://desktop.github.com

### Step 2: Sign In

Open GitHub Desktop and sign in with your GitHub account.

### Step 3: Add Repository

1. Click "Add an Existing Repository" or "File" → "Add Local Repository"
2. Browse to your project folder
3. Click "Add Repository"

### Step 4: Publish to GitHub

1. Click "Publish repository"
2. Enter repository name: `ai-traffic-signal-violation-detector`
3. Add description
4. Select "Public"
5. Click "Publish Repository"

---

## After Uploading

### Add README.md to Repository

Your repository should include these files:
- `README.md` - Already created
- `INSTALLATION_COMMANDS.md` - Already created
- `.gitignore` - Create this file
- `requirements.txt` - Already exists
- `ai-detection/` folder
- Other project files

---

## Recommended Repository Settings

After uploading, consider:

1. **Add Topics/Tags:**
   - artificial-intelligence
   - computer-vision
   - yolo
   - traffic-safety
   - object-detection
   - python
   - flask
   - opencv

2. **Add License:**
   - MIT License is recommended for open source projects

3. **Enable GitHub Pages** (optional):
   - Not needed for this Flask app

---

## Updating Your Repository

To make changes after initial upload:

```bash
# Make changes to files

# Add changes
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## Troubleshooting

### Error: "remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/ai-traffic-signal-violation-detector.git
```

### Error: "push rejected"

```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

### Files too large

The YOLO model file (yolov8n.pt) is ~6MB. GitHub has a 100MB limit, but it's better to use Git LFS:

```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "*.pt"

# Then add and commit
git add .
git commit -m "Add project with YOLO model"
```

---

## Quick Command Summary

```bash
# Full commands in order (Method 2):

cd path/to/sarthakpproject
git init
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
# Create .gitignore file
git add .
git commit -m "Initial commit - AI Traffic Signal Violation Detector"
git remote add origin https://github.com/YOUR_USERNAME/ai-traffic-signal-violation-detector.git
git branch -M main
git push -u origin main
```

---

*Replace YOUR_USERNAME with your actual GitHub username*
