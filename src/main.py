import os
import shutil
import sys

from generate_page import generate_pages_recursive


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

        # Copy individual files.
        if os.path.isfile(source_path):
            print(f"Copying: {source_path} -> {destination_path}")
            shutil.copy(source_path, destination_path)

        # Recursively copy directories.
        else:
            copy_directory(source_path, destination_path)


def main():
    # Default basepath for local development.
    basepath = "/"

    # Override the basepath if a CLI argument is provided.
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    # Display the selected basepath.
    print(f"Using basepath: {basepath}")

    # Define the source and destination directories.
    source = "static"
    destination = "docs"

    # Check that the source exists before deleting anything.
    if not os.path.isdir(source):
        raise FileNotFoundError(
            f"Source directory not found: {source}"
        )

    # Copy all static content.
    print("Copying static files...")
    copy_directory(source, destination)
    print("Copy complete!")

    # Generate all HTML pages using the selected basepath.
    generate_pages_recursive(
        "content",
        "template.html",
        destination,
        basepath,
    )


if __name__ == "__main__":
    main()
    