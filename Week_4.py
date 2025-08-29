def modify_file_content(content):
    """
    Modify the file content.
    For this example, we'll convert allvtext to uppercase.
    """
    return content.upper()

#Ask the user for input file name and output file name
input_filename = input("Enter the name of the file to read: ")
output_file =input("Enter the name of the file to write modified content: ")

try:
    # Open the input file and read its content
    with open(input_filename, 'r') as infile:
        content = infile.read()

        # Modify_content =
        modify_file_content(content)

        # Write modified content to the new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

            print(f"File has been successfully modified and saved as '{output_filename}'. ")
        except FileNotFoundError:
print(f"Error: The file '{input_filename}' does not exist")
except permissionError:
print(f"Error: Permission denied for reading or writing the file.")
except Exception as e:
print(f"An unexpected error occured: {e}")