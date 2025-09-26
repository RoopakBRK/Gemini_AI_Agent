import os 

import os

def get_files_info(working_directory: str, directory="."):
    # Get absolute working directory path
    abs_working_dir = os.path.abspath(working_directory)
    abs_directory = os.path.abspath(os.path.join(working_directory, directory))
        

    # Validate that the directory is inside the working dir
    if not abs_directory.startswith(abs_working_dir):
        return f'Error: "{directory}" is not in the working dir.'

    final_response = ""
    try:
        contents = os.listdir(abs_directory)
    except FileNotFoundError:
        return f'Error: Directory "{abs_directory}" not found'
    except NotADirectoryError:
        return f'Error: "{abs_directory}" is not a valid directory'

    for content in contents:
        content_path = os.path.join(abs_directory, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path) if not is_dir else 0
        final_response += f'{content}: file_size={size} bytes, is_dir={is_dir}\n'

    return final_response
