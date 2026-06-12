import requests
from rich import print
from curl_cffi import requests
import json
import jmespath
from lxml import html 
import os


urls=[
    "https://blinkit.com/prn/minimalist-3.5-anti-dandruff-shampoo/prid/613108",
    "https://blinkit.com/prn/loreal-paris-hyaluron-pure-72h-purifying-shampoo/prid/610026",
    "https://blinkit.com/prn/clinic-plus-strong-long-shampoo-with-milk-proteins/prid/632512",
    "https://blinkit.com/prn/tresemme-hydra-matrix-shampoo/prid/724615",
    "https://blinkit.com/prn/loreal-paris-glycolic-gloss-shampoo/prid/693443",
    "https://blinkit.com/prn/head-shoulders-anti-dandruff-anti-hairfall-shampoo/prid/91026",
    "https://blinkit.com/prn/moxie-beauty-gentle-cleansing-shampoo/prid/559155",
    "https://blinkit.com/prn/tresemme-hair-fall-defense-shampoo/prid/345992",
    "https://blinkit.com/prn/bare-anatomy-anti-hairfall-shampoo/prid/500377",
    "https://blinkit.com/prn/tresemme-hairfall-defense-shampoo/prid/632519",
    "https://blinkit.com/prn/pantene-hair-science-silky-smooth-shampoo-with-vitamin-e/prid/403233",
    "https://blinkit.com/prn/pantene-hair-science-hairfall-control-shampoo-with-vitamin-b/prid/403229",
    "https://blinkit.com/prn/dove-hair-fall-rescue-shampoo-for-weak-hair/prid/23842",
    "https://blinkit.com/prn/pantene-silky-smooth-care-2-in-1-shampoo-conditioner/prid/429697",
    "https://blinkit.com/prn/pantene-miracle-rescue-biotin-strength-conditioner/prid/609751",
    "https://blinkit.com/prn/loreal-paris-total-repair-5-conditioner/prid/125152",
    "https://blinkit.com/prn/loreal-paris-glycolic-gloss-shine-sealing-conditioner/prid/691347",
    "https://blinkit.com/prn/moxie-beauty-ultra-hydrating-conditioner/prid/559154",
    "https://blinkit.com/prn/dove-hair-fall-rescue-conditioner/prid/906",
    "https://blinkit.com/prn/sunsilk-lusciously-thick-long-nourishing-conditioner-180-ml/prid/109243",
    "https://blinkit.com/prn/re-equil-oil-free-moisturizing-cream/prid/573309",
    "https://blinkit.com/prn/dot-key-ceramides-barrier-repair-moisturizer/prid/499585",
    "https://blinkit.com/prn/nivea-soft-daily-uv-light-moisturizing-cream/prid/659340",
    "https://blinkit.com/prn/minimalist-vitamin-b5-10-gel-moisturizer/prid/500361",
    "https://blinkit.com/prn/nivea-natural-glow-cell-repair-body-lotion/prid/315305",
    "https://blinkit.com/prn/hyphen-2-cica-exosomes-hydra-balance-face-moisturizer/prid/745761",
    "https://blinkit.com/prn/cerave-moisturizing-cream-with-ceramides/prid/679648",
    "https://blinkit.com/prn/minimalist-b12-repair-complex-5.5-face-moisturizer/prid/686982",
    "https://blinkit.com/prn/nivea-aloe-hydration-normal-skin-body-lotion-600-ml/prid/431745",
    "https://blinkit.com/prn/flicka-silk-touch-3-in-1-milk-moisturizing-cream-primer/prid/604685"
    ]


cookies = {
    'gr_1_deviceId': '9c30e2a9-f754-413d-8d02-a0e583496df9',
    'gr_1_lat': '30.7499495',
    'gr_1_lon': '76.7372594',
    'gr_1_locality': 'Chandigarh',
    'gr_1_landmark': 'undefined',
    'city': 'Chennai',
    '__cf_bm': 'n9PUHZNNgPDdvf12C9oBc8Tb22YKBICiTSmhoPIE_WI-1781241743.2816887-1.0.1.1-sv1Lr6Nl_Zi952M9CloOK4698AJSRUI9n1ltSHgnu9vYNjwRTdDiBX9XU8lUAu5YNZJ9C8lXAv5v9m6QSNDK6rHr2t.I_N.sBLzZ6BHCDu0_tCZc080Q85yNeMPlGKnT',
    '_cfuvid': 'cmoS4HoIGcqARCrq5Nv2W5tiksRB9GwFtDhuLE8BFJ8-1781241743.2816887-1.0.1.1-znvqn3ClgX2lO3AlnO_ldO9pGX68zEhhQLs1rMX8UW4',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'access_token': 'null',
    'app_client': 'consumer_web',
    'app_version': '1010101011',
    'auth_key': 'c761ec3633c22afad934fb17a66385c1c06c5472b4898b866b7306186d0bb477',
    'cache-control': 'no-cache',
    # 'content-length': '0',
    'content-type': 'application/json',
    'device_id': 'ef777fb8c4ea6373',
    'is-response-compression-enabled': 'false',
    'lat': '22.996342',
    'lon': '72.5043085',
    'origin': 'https://blinkit.com',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': urls,
    'rn_bundle_version': '1009003012',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'session_uuid': 'c9e7d659-3e79-43d2-9cb6-452adfa89209',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'web_app_version': '1008010016',
    'x-age-consent-granted': 'false',
    # 'cookie': 'gr_1_deviceId=9c30e2a9-f754-413d-8d02-a0e583496df9; gr_1_lat=30.7499495; gr_1_lon=76.7372594; gr_1_locality=Chandigarh; gr_1_landmark=undefined; city=Chennai; __cf_bm=n9PUHZNNgPDdvf12C9oBc8Tb22YKBICiTSmhoPIE_WI-1781241743.2816887-1.0.1.1-sv1Lr6Nl_Zi952M9CloOK4698AJSRUI9n1ltSHgnu9vYNjwRTdDiBX9XU8lUAu5YNZJ9C8lXAv5v9m6QSNDK6rHr2t.I_N.sBLzZ6BHCDu0_tCZc080Q85yNeMPlGKnT; _cfuvid=cmoS4HoIGcqARCrq5Nv2W5tiksRB9GwFtDhuLE8BFJ8-1781241743.2816887-1.0.1.1-znvqn3ClgX2lO3AlnO_ldO9pGX68zEhhQLs1rMX8UW4',
}


all_products=[]
for item in urls:
    headers['referer']=item
    product_id = item.split('/')[-1]
    response = requests.post(f"https://blinkit.com/v1/layout/product/{product_id}", cookies=cookies, headers=headers,impersonate='chrome')
    data=response.json()
    with open("main.json",'w',encoding='utf-8') as f:
        json.dump(data,f,indent=4)
        
    products=jmespath.search("response.snippets[2]",data) 
    product_url=item   
    product_name=jmespath.search("data.title.text",products)
    category=jmespath.search("tracking.common_attributes.ptype",products)
    
    all_products.append({
        "product_url":product_url,
        "product_name":product_name,
        "category":category
    })
    
# with open("main_op.json",'w',encoding='utf-8') as f:
#     json.dump(all_products,f,indent=4)
    os.makedirs("page_save", exist_ok=True)

    with open(
        f"page_save/{product_id}.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(data, f, indent=4, ensure_ascii=False)   
        









