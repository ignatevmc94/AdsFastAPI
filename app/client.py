import requests


# создали объект 1

# response = requests.post('http://localhost:8000/ads',json={
#             "title": "Продам Гараж",
#             "description": "большой, вместительный, сухой",
#             "price": "500",
#             "owner": "Дед Максим",
# })
# print(response.status_code)
# print(response.json())





# Создали объект 2

# response = requests.post('http://localhost:8000/ads',json={
#             "title": "Продам дом",
#             "description": "50 этажей, бизнес-центр с погребом, обои советские",
#             "price": "999999999999",
#             "owner": "Крутая шишка",
# })
# print(response.status_code)
# print(response.json())




#вернули объект 1

# response = requests.get('http://localhost:8000/ads/1')
# print(response.status_code)
# print(response.json())



#вернули объект 2

# response = requests.get('http://localhost:8000/ads/2')
# print(response.status_code)
# print(response.json())


# изменили название объявления 2

response = requests.patch('http://localhost:8000/ads/2',
                          json={
                                "title": "Продам дворец",
                          })
print(response.status_code)


# удалили объект 1
#
# response = requests.delete('http://localhost:8000/ads/1')
# print(response.status_code)


