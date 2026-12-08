import os
import shutil
from generate_page import generate_page, generate_pages_recursive


def copy_directory(source, destination):
    # Remove the existing destination directory.
    if os.path.exists(destination):
        shutil.rmtree(destination)

    # Create a clean destination directory.
    os.mkdir(destination)

    # Iterate through the source directory.
    for item in os.listdir(source):
        # Construct the full paths.
        source_path = os.path.join(source, item)
        destination_path = os.path.join(destination, item)

        # Check whether the current item is a file.
        if os.path.isfile(source_path):
            print(f"Copying: {source_path} -> {destination_path}")
            shutil.copy(source_path, destination_path)

        # If it is a directory, recursively copy its contents.
        else:
            copy_directory(source_path, destination_path)


def main():
    # Define the source and destination directories.
    source = "static"
    destination = "public"

    # Check that the source exists before deleting anything.
    if not os.path.isdir(source):
        raise FileNotFoundError(f"Source directory not found: {source}")

    # Copy all static content.
    print("Copying static files...")
    copy_directory(source, destination)
    print("Copy complete!")

    generate_pages_recursive(
        "content",
        "template.html",
        "public"
    )


if __name__ == "__main__":
    main()
