file_path = "file_operations\\file_works\\greeting.txt"

fr = open(file_path,"r")
st=set()

for line in fr:

    st.add(line.rstrip("\n"))

print(st)
    



    