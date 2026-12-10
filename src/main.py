import os
import shutil


def set_up_directory(path: str) -> None:
    if os.path.exists(path):
        shutil.rmtree(path)
    os.mkdir(path)


def recursive_copy(source: str, destination: str) -> None:
    for name in os.listdir(source):
        full_source_path = os.path.join(source, name)
        full_destination_path = os.path.join(destination, name)
        if os.path.isfile(full_source_path):
            print(f"Copying {name} to {full_destination_path}.")
            shutil.copy(full_source_path, full_destination_path)
        else:
            print(f"Copying directory {name} to {full_destination_path}.")
            os.mkdir(full_destination_path)
            recursive_copy(full_source_path, full_destination_path)


def main():
    set_up_directory("public")
    recursive_copy("static", "public")


if __name__ == "__main__":
    main()
