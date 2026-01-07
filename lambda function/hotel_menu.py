menu = {
    "dosa":15,
    "tea":12,
    "biriyani":150,
    "friedrice":120,
    "coffee":20,
    "boost":25
}

srt_menu = sorted(menu,key=lambda m:menu.get(m),reverse=True)
print(srt_menu)