import pickle
import os

file_path = "RidgeModel(2).pkl"

if os.path.exists(file_path):
    try:
        with open(file_path, "rb") as file:
            pipe = pickle.load(file)
    except Exception as e:
        print(f"Error loading the file: {e}")
else:
    print(f"File not found: {file_path}")
