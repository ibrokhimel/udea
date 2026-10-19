@echo off
cd /d "%~dp0"
claude --append-system-prompt-file "tools\assistant_prompt.md" --allowedTools "Read,Grep,Glob,Bash(python tools/search.py:*)"
