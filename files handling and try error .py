# file_read_write_with_error_handling.py
# ---------------------------------------
# This program asks the user for a file, reads it,
# handles errors if the file can't be opened,
# modifies the content (makes it uppercase),
# and writes the result to a new file.

def process_file():
    # Ask the user for a filename
    filename = input("Enter the filename to open: ")

    try:
        # Try opening the file for reading
        with open(filename, "r") as f:
            content = f.read()
            print("✅ File read successfully!")

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new filename for the modified file
        output_file = "modified_" + filename

        # Write modified content to the new file
        with open(output_file, "w") as f_out:
            f_out.write(modified_content)
            print(f"✅ Modified content written to '{output_file}'")

    # Handle cases where the file doesn't exist
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' does not exist.")

    # Handle permission issues
    except PermissionError:
        print(f"⚠️ Error: You don’t have permission to read '{filename}'.")

    # Handle any other unexpected errors
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the function
if __name__ == "__main__":
    process_file()
