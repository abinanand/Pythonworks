file_path = "Python practices\\instagram_analytics\\Instagram_Analytics.csv"
fr = open(file_path,"r",encoding="utf-8")
import csv
reader=csv.DictReader(fr)
data = [dic for dic in reader]
#"category wise likes"
category_like={}
for dic in data:
    if dic.get("content_category") in category_like:
        category_like[dic.get("content_category")]+=int(dic.get("likes"))
    else:
        category_like[dic.get("content_category")]=int(dic.get("likes"))
print(category_like)
#"highest and lowest likes" 
maxlike = max(category_like.values())
minlike = min(category_like.values())
for k,v in category_like.items():
    if v==maxlike:
        print(f"max like cateogry is {k} with {v} like")
    elif v==minlike:
        print(f"min like cateogry is {k} with {v} like")
#"len of the given data"
print(f"total number of data is ={len(data)}")
print(data[0]) 
#"print media types,traffic_source,content_category,"
media_types= {dic.get("media_type") for dic in data}
traffic_source= {dic.get("traffic_source") for dic in data}
contet_category= {dic.get("content_category") for dic in data}
print(f"media types are {media_types}")
print(f"traffic_sourses are {traffic_source}")
print(f"content category are  {contet_category}")
#highest likes, thier details
max_like = [int(dic.get("likes")) for dic in data ]
#print(max_like)
maximum_like=max(max_like)
print(maximum_like)
max_details = [dic for dic in data if int(dic.get("likes"))==maximum_like]
print(max_details)
#"category wise shares"
category_share={}
for dic in data:
    if dic.get("content_category") in category_share:
        category_share[dic.get("content_category")]+=int(dic.get("shares"))
    else:
        category_share[dic.get("content_category")]=int(dic.get("shares"))
print(category_share)
#"highest and lowest shares" 
maxshare = max(category_share.values())
minshare = min(category_share.values())
for k,v in category_share.items():
    if v==maxshare:
        print(f"max shared cateogry is {k} with {v} shares")
    elif v==minshare:
        print(f"min shared cateogry is {k} with {v} shares")
#saves likes ratio
for dic in data:
    dic["saves_like_ratio"]=int(dic.get("saves"))/int(dic.get("likes"))
ratio = [float(dic.get("saves_like_ratio")) for dic in data]
max_ratio_details = [dic for dic in data if float(dic.get("saves_like_ratio"))== max(ratio)]
print(max_ratio_details)
#top 10 post high engagement rate
engagement_rates =[float(dic.get("engagement_rate")) for dic in data]
top10eng=[]
c=0 
for i in (sorted(engagement_rates,reverse=True)):
    c+=1
    top10eng.append(str(i))
    if c==10:
        break
print(top10eng)