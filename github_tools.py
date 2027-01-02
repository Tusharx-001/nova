from pathlib import Path
import subprocess
import logging

logger=logging.getLogger(__name__)

repo_folder = Path(__file__).parent

git_commands = {
    "status": ["git", "status", "--short"],
    "add": ["git", "add", "."],
    "push": ["git", "push", "origin", "main"],
}


def git_run(command):
    process = subprocess.run(command, cwd=repo_folder, capture_output=True, text=True)
    if process.returncode == 0:
        logger.info(f"{command} run successfully")
        return (True, process.stdout)
    else:
        return (False, process.stderr or process.stdout)


def git_push(command):
    status = git_run(git_commands["status"])
    if status[0] is False:
        return status[1]
    if status[1] == "":
        return "no changes were made"

    print(status[1])
    print("should i commit and push?(y/n)")
    user_confirm = input().strip()
    if user_confirm.lower() not in ("y", "yes", "haan"):
        logger.warning("permission granted to push")
        return "ok sir,push nhi kiya"

    name = input("commit message: ").strip()
    if not name:
        return "message khali hai, push cancel"

    add = git_run(git_commands["add"])
    if add[0] is False:
        return add[1]

    commit = git_run(["git", "commit", "-m", name])
    if commit[0] is False:
        return commit[1]

    push = git_run(git_commands["push"])
    if push[0] is False:
        return push[1]
    logger.info("git push was successfull")

    return "push ho gaya sir"
        



if __name__=="__main__":
    command=input()
    print(git_run(command))
