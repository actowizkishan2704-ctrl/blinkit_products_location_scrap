import requests
from curl_cffi import requests
import json
import jmespath
from rich import print



cookies = {
    'gr_1_deviceId': '9c30e2a9-f754-413d-8d02-a0e583496df9',
    'gr_1_lat': '30.7499495',
    'gr_1_lon': '76.7372594',
    'gr_1_locality': 'Chandigarh',
    'gr_1_landmark': 'undefined',
    'city': 'Chennai',
    '__cf_bm': 'QFD1.OW0X2xDJLynr4_P.R_fndEKQN7GfoRipT57THs-1781238734.6312883-1.0.1.1-xRxN_AdPrym8361ATGKoQFow0QUEzmcy3cwzkJW.1YO_HyhRzeUQOjpQquOpP4lzmNb3wFaHEp00BrKb1E9IojQxoMxUPre_O3lpn_yRbX35Sa5.skC6Swswlqn4Ehoi',
    '_cfuvid': 'bBTvItmdkkkcDnjYDxggZpZYIgF3Q7qkNrzGlHH0XvQ-1781238743.1506546-1.0.1.1-YaXe8OiOmXSBJxv2i396r3hZlmgzVEHHdvYqR6eIZz0',
}

item={
    "shampo":"shampoo",
    "conditioner":"conditioner",
    "Moisturize":"moisturize",
    "Hair Oil":"Hair Oil"
}


headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'access_token': 'null',
    'app_client': 'consumer_web',
    'app_version': '1010101010',
    'auth_key': 'c761ec3633c22afad934fb17a66385c1c06c5472b4898b866b7306186d0bb477',
    'cache-control': 'no-cache',
    # 'content-length': '0',
    'content-type': 'application/json',
    'device_id': 'ef777fb8c4ea6373',
    'lat': '22.996342',
    'lon': '72.5043085',
    'origin': 'https://blinkit.com',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://blinkit.com/s/?q=shapmoo',
    'rn_bundle_version': '1009003012',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'session_uuid': '1df5d577-cd99-4e67-a417-c95a35fdc2e7',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'web_app_version': '1008010016',
    # 'cookie': 'gr_1_deviceId=9c30e2a9-f754-413d-8d02-a0e583496df9; gr_1_lat=30.7499495; gr_1_lon=76.7372594; gr_1_locality=Chandigarh; gr_1_landmark=undefined; city=Chennai; __cf_bm=QFD1.OW0X2xDJLynr4_P.R_fndEKQN7GfoRipT57THs-1781238734.6312883-1.0.1.1-xRxN_AdPrym8361ATGKoQFow0QUEzmcy3cwzkJW.1YO_HyhRzeUQOjpQquOpP4lzmNb3wFaHEp00BrKb1E9IojQxoMxUPre_O3lpn_yRbX35Sa5.skC6Swswlqn4Ehoi; _cfuvid=bBTvItmdkkkcDnjYDxggZpZYIgF3Q7qkNrzGlHH0XvQ-1781238743.1506546-1.0.1.1-YaXe8OiOmXSBJxv2i396r3hZlmgzVEHHdvYqR6eIZz0',
}
all_product_data=[]
for key, value in item.items():
    headers['referer']=f"https://blinkit.com/s/?q={value}"
    

    params = {
        'offset': '25',
        'limit': '25',
        'actual_query': value,
        'last_snippet_type': 'product_card_snippet_type_2',
        'last_widget_type': 'listing_container',
        'page_index': '1',
        'q': value,
        'search_count': '391',
        'search_method': 'basic',
        'search_type': 'type_to_search',
        'tab_position': '0',
        'total_entities_processed': '1',
        'total_pagination_items': '391',
    }



    response = requests.post('https://blinkit.com/v1/layout/search', params=params, cookies=cookies, headers=headers,impersonate="chrome")
    data=response.json()
    

    with open("blinkit.json",'w',encoding='utf-8')as f:
        json.dump(data,f,indent=4)
    
    products=jmespath.search("response.snippets[*]",data)

    count=0
    for product in products:
        if product.get("widget_type")=="product_card_snippet_type_2":
            all_product_data.append({
                "search_category":key,
                "product_name":jmespath.search("data.name.text",product)
                })
            count+=1
        
print(all_product_data)

with open("blinkit_op.json",'w',encoding='utf-8') as f:
    json.dump(all_product_data,f,indent=4)


