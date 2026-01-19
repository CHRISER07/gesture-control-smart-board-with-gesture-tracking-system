# GitHub Push Commands

# 1. Check current status
git status

# 2. Add all files
git add .

# 3. Commit with descriptive message
git commit -m "feat: Unified desktop app with PPT control, smartboard, and hand tracking

- Integrated all features into single Tkinter application
- PPT Controller: Hand gesture-based presentation control
- Smartboard: Drawing with AI-powered math solver
- Hand Tracking: Real-time servo control with Arduino support
- Clean project structure with comprehensive documentation
- 25-30 FPS performance with MediaPipe hand detection"

# 4. Create GitHub repository (if not exists)
# Go to https://github.com/new and create a new repository with:
# Repository name: gesture-control-smart-board-system
# Description: Unified desktop app for touchless gesture control - PPT, drawing, and hand tracking with AI
# Public/Private: Your choice
# DO NOT initialize with README (we already have one)

# 5. Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/gesture-control-smart-board-system.git

# 6. Push to GitHub
git branch -M main
git push -u origin main

# Alternative: If you want to use SSH
# git remote add origin git@github.com:YOUR_USERNAME/gesture-control-smart-board-system.git
# git push -u origin main
