# import os
# import hashlib
# import json
# import time

# GIT_DIR = ".pygit"
# OBJECTS_DIR = os.path.join(GIT_DIR, "objects")
# COMMITS_FILE = os.path.join(GIT_DIR, "commits.json")


# def init():
#     os.makedirs(OBJECTS_DIR, exist_ok=True)
#     if not os.path.exists(COMMITS_FILE):
#         with open(COMMITS_FILE, "w") as f:
#             json.dump([], f)
#     print("Initialized empty pygit repository.")


# def hash_file(path):
#     sha = hashlib.sha1()
#     with open(path, "rb") as f:
#         while True:
#             data = f.read(65536)
#             if not data:
#                 break
#             sha.update(data)
#     return sha.hexdigest()


# def add(file_path):
#     if not os.path.exists(file_path):
#         print(f"File {file_path} does not exist.")
#         return
#     file_hash = hash_file(file_path)
#     with open(file_path, "rb") as src:
#         with open(os.path.join(OBJECTS_DIR, file_hash), "wb") as dst:
#             dst.write(src.read())
#     print(f"Added {file_path} as {file_hash}")
#     return file_hash


# def commit(message, files):
#     commit_time = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
#     commit_files = {}
#     for f in files:
#         file_hash = add(f)
#         if file_hash:
#             commit_files[f] = file_hash
#     commit_obj = {
#         "timestamp": commit_time,
#         "message": message,
#         "files": commit_files
#     }
#     with open(COMMITS_FILE, "r+") as f:
#         commits = json.load(f)
#         commits.append(commit_obj)
#         f.seek(0)
#         json.dump(commits, f, indent=2)
#     print(f"Committed: {message}")


# def log():
#     if not os.path.exists(COMMITS_FILE):
#         print("No commits found.")
#         return
#     with open(COMMITS_FILE) as f:
#         commits = json.load(f)
#         for i, c in enumerate(commits):
#             print(f"Commit {i}: {c['timestamp']}\n  Message: {c['message']}\n  Files: {list(c['files'].keys())}\n")


# def main():
#     import sys
#     if len(sys.argv) < 2:
#         print("Usage: pygit.py <command> [args]")
#         return
#     cmd = sys.argv[1]
#     if cmd == "init":
#         init()
#     elif cmd == "add" and len(sys.argv) > 2:
#         add(sys.argv[2])
#     elif cmd == "commit" and len(sys.argv) > 3:
#         message = sys.argv[2]
#         files = sys.argv[3:]
#         commit(message, files)
#     elif cmd == "log":
#         log()
#     else:
#         print("Unknown command or missing arguments.")

# if __name__ == "__main__":
#     main()
