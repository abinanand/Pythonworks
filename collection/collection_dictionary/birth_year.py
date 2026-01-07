years = [2004,2001,2003,2003,2004,2005,2003,2001,1997,1998,1995]
yc ={}

for y in years:
    if y in yc:
        yc[y]+=1

    else:
        yc[y]=1
print(yc)

