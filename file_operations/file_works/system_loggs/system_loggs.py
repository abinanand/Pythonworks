loggs_path = "file_operations\\file_works\\system_loggs\\loggs.txt"
info_path = "file_operations\\file_works\\system_loggs\\info.txt"
error_path = "file_operations\\file_works\\system_loggs\\error.txt"
Warning_path = "file_operations\\file_works\\system_loggs\\warning.txt"

fr_logg = open(loggs_path,"r")
fw_info = open(info_path,"w")
fw_error = open(error_path,"w")
fw_warning = open(Warning_path,"w")

for line in fr_logg:

    loggs = line.rstrip("\n")

    if "INFO" in loggs:
        fw_info.write(loggs+"\n")
    elif "ERROR" in loggs:
        fw_error.write(loggs+"\n")
    elif "WARNING" in loggs:
        fw_warning.write(loggs+"\n")

print("program end")