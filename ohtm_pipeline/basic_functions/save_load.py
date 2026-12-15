import json
import os
from ohtm_pipeline.basic_functions.convert_ohtm_file import convert_ohtm_file


def save_json_function(ohtm_file, working_folder: str = "", save_name: str = ""):
    folder_path = os.path.join(working_folder)
    ohtm_file = convert_ohtm_file(ohtm_file)
    with open(os.path.join(folder_path, save_name + ".ohtm"), "w", encoding="utf-8") as f:
        json.dump(ohtm_file, f)
        print(f"The ohtm_file was saved in the Folder '{save_name}.ohtm'")


def load_json_function(load_file_name: str = "", working_folder: str = ""):
    with open(os.path.join(working_folder, load_file_name + ".ohtm"), encoding="utf-8") as f:
        ohtm_file = json.load(f)
        ohtm_file = convert_ohtm_file(ohtm_file)
        print(f"The ohtm_file '{load_file_name}.ohtm' was loaded")
        return ohtm_file
