# Copilot provided that code

import subprocess

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr)
        exit(result.returncode)
    return result.stdout

def main():
    commit_msg = input("Enter commit message: ")
    run_cmd("git add .")
    run_cmd(f'git commit -m "{commit_msg}"')
    run_cmd("git push")
    print("Pushed to GitHub successfully.")

if __name__ == "__main__":
    main()