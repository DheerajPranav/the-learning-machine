#!/usr/bin/env bash
set -euo pipefail

if [ -d .git ]; then
  echo "A Git repository already exists here. No initialization performed."
  exit 0
fi

git init
git branch -M main
git add .
git commit -m "chore: initialize The Learning Machine"

echo
echo "Local repository initialized and committed."
echo "Add a remote only after creating the GitHub repository:"
echo "  git remote add origin git@github.com:<YOUR_USERNAME>/the-learning-machine.git"
echo "  git push -u origin main"
