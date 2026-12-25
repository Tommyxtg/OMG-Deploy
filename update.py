from logger import LOGGER
from dotenv import load_dotenv
from subprocess import run as srun
from os import path as opath, getenv

load_dotenv("config.env", override=True)

UPSTREAM_REPO = getenv("UPSTREAM_REPO", "https://github.com/Tommyxtg/FileStoreBot-V1")
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "master")

if UPSTREAM_REPO is not None:
    if opath.exists(".git"):
        srun(["rm", "-rf", ".git"])
    update = srun(
        [
            f"git init -q \
                     && git config --global user.email drxxstrange@gmail.com \
                     && git config --global user.name SilentDemonSD \
                     && git add . \
                     && git commit -sm update -q \
                     && git remote add origin {UPSTREAM_REPO} \
                     && git fetch origin -q \
                     && git reset --hard origin/{UPSTREAM_BRANCH} -q"
        ],
        shell=True,
    )
    if update.returncode == 0:
        LOGGER.info("Successfully updated with latest commit from UPSTREAM_REPO")
    else:
        LOGGER.error("Something went wrong while updating, check UPSTREAM_REPO if valid or not!")
