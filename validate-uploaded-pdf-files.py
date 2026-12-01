def validate_file(filename):
    if not filename.endswith('.pdf'):
        raise ValueError("Invalid file type. Only PDF files are allowed.")
    return "File validation successful."

try:
    result = validate_file("document.txt")
    print(result)
except ValueError as error:
    print(f"Error: {error}")