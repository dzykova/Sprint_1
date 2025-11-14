time_items = '1h 45m,360s,25m,30m 120s,2h 60s'

time_items = time_items.replace(' ',',')
time_items_list=time_items.split(',')
time_items_list_final=[]

for item in time_items_list:
    if 'h' in item:
        item = item.replace('h','')
        item=int(int(item)*60)
        time_items_list_final.append(item)
    else:
        if 's' in item:
            item = item.replace('s','')
            item=int(int(item)/60)
            time_items_list_final.append(item)
        else: 
            if 'm' in item:
                item = item.replace('m','')
                item=int(int(item))
                time_items_list_final.append(item)
            else:
                continue

print(sum(time_items_list_final))



