import weirdfs

#Create a list of names for bruteforcing the directories/files
with open("weird-dir-name-list.txt", "r") as list_of_items:
    list_of_names = [line.strip() for line in list_of_items]

#Open the bin file to read it
with open("fscontents.bin", "rb") as f:
  fs_content = f.read()
fs = weirdfs.ReadOnlyWeirdFileSystem(fs_content)


def find_flag(fs, current_path, names_dictionary):
    for name in names_dictionary:
         path_to_check = f"{current_path}/{name}" #Check the path combinations - start with just empty current_path

         if fs.is_file(path_to_check):
            print(f"[+] I found file: {path_to_check}") #If we found a file - print its name
            try: #open the file and look for 'hexa' - our mark for flag
                with fs.open_file(path_to_check,"r") as f:
                    content = f.read().strip()
                    if content and "hexa" in content.lower():
                        print("Flag found")
                        return content
            except Exception as e:
                print("Error in opening file")

         elif fs.is_dir(path_to_check): #If this is not a file, check if this is dir - it works in recursive
            print(f"[*] I found catalog: {path_to_check}")
            found_flag = find_flag(fs, path_to_check, names_dictionary)
            if found_flag:
                return found_flag

    return None

final_flag = find_flag(fs,"",list_of_names)

if final_flag:
    print(final_flag)