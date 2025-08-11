# This script sets up a virtual environment in the current directory if it doesn't exist, and prints activation instructions for Windows.
# Copilot provided that code

import os
import sys
import subprocess

venv_dir = "venv"

if not os.path.isdir(venv_dir):
    subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
    print(f"Virtual environment created at {venv_dir}\n")
else:
    print(f"Virtual environment already exists at {venv_dir}\n")

activate_script = os.path.join(venv_dir, "Scripts", "Activate.ps1")
print(f"To activate the virtual environment, run:\n{activate_script}")

# After activation, you can install packages using the following command:
#
# pip install -r requirements.txt