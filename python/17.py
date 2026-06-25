from re import error


def  image_info(image_dict):
    if 'image_id' not in image_dict:
       raise TypeError("ошибка : в словаре нет ключа 'image_id'")
    if 'image_title' not in image_dict:
        raise TypeError("ошибка : в словаре нет ключа 'image_title'")
    return f"image '{image_dict['image_title']}' has id {image_dict['image_id']}"


data = {
    'image_id': 5136,    
    'image_title': 'mycat',
    'format': 'png',
}

print("test 1: correct info ---")
try:
    result = image_info(data)
    print(result)
except TypeError as e:
    print(e)


false_data = {
    'image_id': 9999,
    'author': 'Farkhad'
}

print("\n--- test 2: key_error : no key for 'image_title'")
try:
    result = image_info(false_data)
    print(result)
except TypeError as e:
    print(e)