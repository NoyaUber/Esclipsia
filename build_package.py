#!/usr/bin/env python3
import os, shutil, sys, pathlib, tempfile

# Define the files/directories to include in the package
include_paths = [
    'index.html',
    'manifest.json',
    'css/',
    'js/',
    'assets/',
    'data/',
]

# Find the base directory (where this script lives)
base_dir = pathlib.Path(__file__).parent.resolve()

def collect_files():
    files = []
    for p in include_paths:
        p_path = base_dir / p
        if p_path.is_dir():
            files.extend(str(p_path / f) for p_path in p_path.iterdir() if p_path.is_file())
        elif p_path.is_file():
            files.append(str(p_path))
    return files

def main():
    files = collect_files()
    if not files:
        print("No files to package!")
        sys.exit(1)

    # Create a temporary directory for the archive contents
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_dir_path = pathlib.Path(temp_dir)
        # Copy files to temp_dir
        for file_path in files:
            src = base_dir / file_path
            dest = temp_dir_path / file_path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
        # Create zip archive
        archive_name = base_dir / "esclipsia_package"
        shutil.make_archive(str(archive_name), 'zip', temp_dir_path)
        print(f"Package created: {archive_name}.zip")

if __name__ == "__main__":
    main()
