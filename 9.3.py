file_path="output.txt"
with open(file_path,"a")as file:
    file.write("\nThis is an additional line.")
    print("Content appended to",file_path)
