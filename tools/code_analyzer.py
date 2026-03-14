def read_code_file(file_path: str):

    with open(file_path, "r") as f:
        code = f.read()

    return code