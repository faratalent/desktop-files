

def route_info(data):
    if 'distance' in data and isinstance(data['distance'], int):
        return f"distance {data['distance']}"
    
    if 'speed' in data and 'time' in data:
        speed = data['speed']
        time = data['time']
        if isinstance(speed, int) and isinstance(time, int):
            return f"distance to your destination is {speed * time}"
        
    return "No distance information"
    

info1 = route_info({'distance': 50})
info2 = route_info({'speed': 60, 'time': 2})
info3 = route_info({})


print(info1)
print(info2)
print(info3)
