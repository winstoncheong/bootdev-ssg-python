import os
import shutil


def copy_contents(source: str, destination: str) -> None:
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.mkdir(destination)

    for item in os.listdir(source):
        source_path = os.path.join(source, item)
        destination_path = os.path.join(destination, item)
        if os.path.isdir(source_path):
            copy_contents(source_path, destination_path)
        else:
            print(f"copying {source_path} to {destination_path}")
            shutil.copy(source_path, destination_path)
