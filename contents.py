import os

def print_folder_structure_with_contents(directory, file_path):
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
            print(f"{rel_root}/")  # Print to console

            # Write files and their content
            for file in files:
                file_full_path = os.path.join(root, file)
                f.write(f"{rel_root}/{file}\n")
                print(f"{rel_root}/{file}")
                try:
                    with open(file_full_path, 'r', encoding='utf-8') as file_content:
                        content = file_content.read()
                        f.write("---- File Content Start ----\n")
                        f.write(content + "\n")
                        f.write("---- File Content End ----\n\n")
                        print("  [Contents included]")
                except Exception as e:
                    f.write(f"---- Could not read file: {e} ----\n\n")
                    print(f"  [Could not read file: {e}]")

# Example usage
directory = "source"
output_file = "contents.txt"

print_folder_structure_with_contents(directory, output_file)
print("\nFolder structure with contents saved to", output_file)
