import os
import shutil

from git import Repo
from config import VALID_EXTENSIONS, IGNORE_FOLDERS
from langchain_text_splitters import RecursiveCharacterTextSplitter

GIT_URL = os.getenv("GIT_URL")
GIT_FOLDER = os.getenv("GIT_FOLDER")


def clone_git():
    if os.path.exists(GIT_FOLDER):
        shutil.rmtree(GIT_FOLDER)

    Repo.clone_from(GIT_URL, GIT_FOLDER)

    return GIT_FOLDER


def load_git_files(repo):
    code_files = []

    print(VALID_EXTENSIONS)
    print(IGNORE_FOLDERS)

    for root, dirs, files in os.walk(repo):

        dirs[:] = [d for d in dirs if d not in IGNORE_FOLDERS]

        for file in files:
            file_path = os.path.join(root, file)

            _, ext = os.path.splitext(file_path)

            if ext.lower() in VALID_EXTENSIONS:
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()

                    # code_files.append({"file_path": file_path, "content": content})
                    code_files.append({"file_path": file, "content": content})

                except Exception as ex:
                    print(f"Skipping {file_path}: {ex}")

    return code_files


def chunk_file(file_path, file_content):
    splitter = RecursiveCharacterTextSplitter(chunk_size=4000, chunk_overlap=300)

    chunks = splitter.split_text(file_content)

    return [
        {"file_path": file_path, "chunk_index": index, "content": chunk}
        for index, chunk in enumerate(chunks)
    ]
