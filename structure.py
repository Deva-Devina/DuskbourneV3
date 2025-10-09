import os

def print_folder_structure(directory, file_path):
    directory = os.path.abspath(directory)  # Ensure absolute path
    base_name = os.path.basename(directory.rstrip(os.sep))

    with open(file_path, 'w', encoding='utf-8') as f:
        for root, dirs, files in os.walk(directory):
            dirs.sort()
            files.sort()
            # Compute path relative to the base directory
            rel_root = os.path.relpath(root, directory).replace("\\", "/")
            if rel_root == ".":
                rel_root = base_name

            else:
                rel_root = f"{base_name}/{rel_root}"

            # Write the folder itself
            f.write(f"{rel_root}/\n")

            # Write files
            for file in files:
                f.write(f"{rel_root}/{file}\n")

# Example usage
directory = "source"
output_file = "folder_structure.txt"

print_folder_structure(directory, output_file)
print("Folder structure saved to", output_file)
