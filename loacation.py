import requests
import json
from curl_cffi import requests
import jmespath
from rich import print


cookies = {
    'gr_1_deviceId': '887bfc74-925e-407e-936e-70b3aebcc000',
    'city': 'Chennai',
    'gr_1_lat': '22.9836694',
    'gr_1_lon': '72.5020143',
    'gr_1_locality': 'Ahmedabad',
    'gr_1_landmark': '382210%2C%20Sarkhej%20Gaon%20Rd%2C%20Sarkhej%2C%20Ahmedabad%2C%20Gujarat%20382210%2C%20India',
    '__cf_bm': 'U0tEOKUeTe_7vu8CuQMoT9D8SXbFV2OCVMcZaH8hKe8-1781267698.678645-1.0.1.1-oo3Mu7H0AwhRpSZDfaYQOHXdY4RMLubfUNLHJ_7QFvQx7.sZeua9_imwZw44tsTr682RFBjmOjH.9gmCeDiQqpFpffrmvg.WWUPnMulasWwLTOed.MXCrry3OwHVoctm',
    '_cfuvid': 'CJ.KrY.J64dZeDESy.rAVf0EP5y8Hz4h4nr0QZtmXug-1781267698.678645-1.0.1.1-E86HcnwMP3VEwYjD78vVjr8c8TQp91zVkE49gpFWS3o',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'access_token': 'null',
    'app_client': 'consumer_web',
    'app_version': '52434332',
    'auth_key': 'c761ec3633c22afad934fb17a66385c1c06c5472b4898b866b7306186d0bb477',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'device_id': '363ccf805a371078',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://blinkit.com/',
    'rn_bundle_version': '1009003012',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'session_uuid': '2894e018-65f4-405e-a080-19707ec5ad07',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'web_app_version': '1008010016',
    # 'cookie': 'gr_1_deviceId=887bfc74-925e-407e-936e-70b3aebcc000; city=Chennai; gr_1_lat=22.9836694; gr_1_lon=72.5020143; gr_1_locality=Ahmedabad; gr_1_landmark=382210%2C%20Sarkhej%20Gaon%20Rd%2C%20Sarkhej%2C%20Ahmedabad%2C%20Gujarat%20382210%2C%20India; __cf_bm=U0tEOKUeTe_7vu8CuQMoT9D8SXbFV2OCVMcZaH8hKe8-1781267698.678645-1.0.1.1-oo3Mu7H0AwhRpSZDfaYQOHXdY4RMLubfUNLHJ_7QFvQx7.sZeua9_imwZw44tsTr682RFBjmOjH.9gmCeDiQqpFpffrmvg.WWUPnMulasWwLTOed.MXCrry3OwHVoctm; _cfuvid=CJ.KrY.J64dZeDESy.rAVf0EP5y8Hz4h4nr0QZtmXug-1781267698.678645-1.0.1.1-E86HcnwMP3VEwYjD78vVjr8c8TQp91zVkE49gpFWS3o',
}

params = {
    'query': '3822',
    'lat': '28.413333',
    'lng': '77.072833',
    'session_token': '908176ce-e05b-4f1a-bbaf-ba40204e1b62',
}
all_place_id=[]
response = requests.get('https://blinkit.com/location/autoSuggest', params=params, cookies=cookies, headers=headers,impersonate="chrome")
data=response.json()
with open("location.json",'w',encoding='utf-8')as f:
    json.dump(data,f,indent=4)
    
place_id=jmespath.search("ui_data.suggestions[*].meta.place_id",data)
all_place_id.append(place_id)
# print(all_place_id)