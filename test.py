import requests
from curl_cffi import requests

cookies = {
    'locus': '%7B%22addressId%22%3A0%2C%22lat%22%3A21.17%2C%22lng%22%3A72.83%2C%22cityId%22%3A38%2C%22ltv%22%3A38%2C%22lty%22%3A%22city%22%2C%22fetchFromGoogle%22%3Afalse%2C%22dszId%22%3A12193%2C%22fen%22%3A%22Surat%22%7D',
    'PHPSESSID': 'aded87ee9cc44343fad2158e56f08c88',
    'csrf': '198985aec0ef795741b746608bc3ec93',
    'fbcity': '38',
    'fre': '0',
    'rd': '1380000',
    'zl': 'en',
    'fbtrack': '6c2467fbd7cb76d94804b0be1e1563bf',
    'ltv': '38',
    'lty': '38',
    'ak_bmsc': 'F6B6D6F7917E600840C5F308D0B92DF5~000000000000000000000000000000~YAAQtvQ3Fypj7DCeAQAAQGXDYx/ZX19+oBVmLisx4n1Q4zH4FpvcHZiq9tQ5B3aTWGNJLcTuZYUxpNcZI8fuc1Hfcr9vfZmGlra9PcpscGsXcJ54FpGzqbvdTfLu9jl6mB9Y0MpswNC2i+pth2tOv5Bi8hvUImW25kkgP6ziyovS6GB2ug+myoKkPCWWWYwrUX+ErW4pdoRkZ2pxvEcYxpVE5L3HCQERTDfrepjBDXKquMtCeDxx6wwc/K/viTLGGC3G4WvOJtWkGHOcxuGDJmgZ0gTqu8lz169hbPR/Q2dhSlyIEl2ENESVy6Mdd50XwU32Ji5eGXVwN3QzihRDTQmXFS6/pM9vacdx2jO5Lph+GRHFT9rjQuu2cT+GJc0XnhyNJ5NhzdVL62s=',
    '_gid': 'GA1.2.947792885.1779790211',
    '_abck': 'ACD4C9D554EA2B53C84E8C54BBC53DA2~-1~YAAQtvQ3FxJm7DCeAQAA5XPDYw+TM/L04vkmhwO5L/C9AE9VLohMAP2sO1U4oW3yiVIiWMSfbZXDnbv0hd9uDyElHoDHFPZtMyl3Msm722Fr7pRzPSExLUz3wLJvsqnHW6QK+P9ISdKTSSoJLw3FrmK4a1j9eHoVZEK5P0ykaNSEr0YDPt34WraIsg+UJ+Pxw/pcsYxmja9J6118VF0yEGspM17R1f2Cs2ub7d3mLvaDI9Suvq3BMS8XjoXUfofr5FxDKWwstity+JLM02CFQG2Yu5V/H401bVd2DSTJ3pd4INvM1Bd2ScMbt1x1ktGWvGFv1nnV0LwF7+54EmkTW52ocQCeceRKjnZYRPbBeekefyAe9QgHJ2rhXGGjb8ZICNsaUjM96U4kwiYVBlxsxVHpPcLFTNX0Se8E20jYDT8i0kvCBYv+VEUa6S4=~-1~-1~-1~-1~-1',
    '_gat_global': '1',
    '_gat_country': '1',
    '_gcl_au': '1.1.154268081.1779790215',
    'g_state': '{"i_l":0,"i_ll":1779790215215,"i_b":"MfmbjMKfImhvBjJ55OX7I3/m79yvIM20v0DMPNg1sq4","i_e":{"enable_itp_optimization":0},"i_et":1779780713011}',
    '_ga_2XVFHLPTVP': 'GS2.1.s1779790189$o5$g1$t1779790216$j33$l0$h0',
    '_ga': 'GA1.1.1366497445.1779790211',
    '_ga_X6B66E85ZJ': 'GS2.2.s1779790190$o4$g1$t1779790216$j34$l0$h0',
    '_fbp': 'fb.1.1779790216566.889363000141909374',
    'AWSALBTG': 'GAsLoJVkvYUEEeN6MdVqoqZD+hHQucSvKhxgp63i7YRUADoL6ms5wwrA2aLwVsLJ59IcR9LDH3kpQI2eb+LgtjzAhW0QXbIhu0PFp+8CvRqgReZzGs9mBr3MHEUUuoNMb/oLGXaKcG2F4r+KFsRFDG7dpEEMjyECKOpnd+FkJqp1',
    'AWSALBTGCORS': 'GAsLoJVkvYUEEeN6MdVqoqZD+hHQucSvKhxgp63i7YRUADoL6ms5wwrA2aLwVsLJ59IcR9LDH3kpQI2eb+LgtjzAhW0QXbIhu0PFp+8CvRqgReZzGs9mBr3MHEUUuoNMb/oLGXaKcG2F4r+KFsRFDG7dpEEMjyECKOpnd+FkJqp1',
    '_dd_s': 'rum=2&id=5ce66e8b-f5f8-44ed-aba3-410708f92eac&created=1779790177611&expire=1779791133521',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.zomato.com/surat/restaurants',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    'x-zomato-csrft': '198985aec0ef795741b746608bc3ec93',
    # 'cookie': 'locus=%7B%22addressId%22%3A0%2C%22lat%22%3A21.17%2C%22lng%22%3A72.83%2C%22cityId%22%3A38%2C%22ltv%22%3A38%2C%22lty%22%3A%22city%22%2C%22fetchFromGoogle%22%3Afalse%2C%22dszId%22%3A12193%2C%22fen%22%3A%22Surat%22%7D; PHPSESSID=aded87ee9cc44343fad2158e56f08c88; csrf=198985aec0ef795741b746608bc3ec93; fbcity=38; fre=0; rd=1380000; zl=en; fbtrack=6c2467fbd7cb76d94804b0be1e1563bf; ltv=38; lty=38; ak_bmsc=F6B6D6F7917E600840C5F308D0B92DF5~000000000000000000000000000000~YAAQtvQ3Fypj7DCeAQAAQGXDYx/ZX19+oBVmLisx4n1Q4zH4FpvcHZiq9tQ5B3aTWGNJLcTuZYUxpNcZI8fuc1Hfcr9vfZmGlra9PcpscGsXcJ54FpGzqbvdTfLu9jl6mB9Y0MpswNC2i+pth2tOv5Bi8hvUImW25kkgP6ziyovS6GB2ug+myoKkPCWWWYwrUX+ErW4pdoRkZ2pxvEcYxpVE5L3HCQERTDfrepjBDXKquMtCeDxx6wwc/K/viTLGGC3G4WvOJtWkGHOcxuGDJmgZ0gTqu8lz169hbPR/Q2dhSlyIEl2ENESVy6Mdd50XwU32Ji5eGXVwN3QzihRDTQmXFS6/pM9vacdx2jO5Lph+GRHFT9rjQuu2cT+GJc0XnhyNJ5NhzdVL62s=; _gid=GA1.2.947792885.1779790211; _abck=ACD4C9D554EA2B53C84E8C54BBC53DA2~-1~YAAQtvQ3FxJm7DCeAQAA5XPDYw+TM/L04vkmhwO5L/C9AE9VLohMAP2sO1U4oW3yiVIiWMSfbZXDnbv0hd9uDyElHoDHFPZtMyl3Msm722Fr7pRzPSExLUz3wLJvsqnHW6QK+P9ISdKTSSoJLw3FrmK4a1j9eHoVZEK5P0ykaNSEr0YDPt34WraIsg+UJ+Pxw/pcsYxmja9J6118VF0yEGspM17R1f2Cs2ub7d3mLvaDI9Suvq3BMS8XjoXUfofr5FxDKWwstity+JLM02CFQG2Yu5V/H401bVd2DSTJ3pd4INvM1Bd2ScMbt1x1ktGWvGFv1nnV0LwF7+54EmkTW52ocQCeceRKjnZYRPbBeekefyAe9QgHJ2rhXGGjb8ZICNsaUjM96U4kwiYVBlxsxVHpPcLFTNX0Se8E20jYDT8i0kvCBYv+VEUa6S4=~-1~-1~-1~-1~-1; _gat_global=1; _gat_country=1; _gcl_au=1.1.154268081.1779790215; g_state={"i_l":0,"i_ll":1779790215215,"i_b":"MfmbjMKfImhvBjJ55OX7I3/m79yvIM20v0DMPNg1sq4","i_e":{"enable_itp_optimization":0},"i_et":1779780713011}; _ga_2XVFHLPTVP=GS2.1.s1779790189$o5$g1$t1779790216$j33$l0$h0; _ga=GA1.1.1366497445.1779790211; _ga_X6B66E85ZJ=GS2.2.s1779790190$o4$g1$t1779790216$j34$l0$h0; _fbp=fb.1.1779790216566.889363000141909374; AWSALBTG=GAsLoJVkvYUEEeN6MdVqoqZD+hHQucSvKhxgp63i7YRUADoL6ms5wwrA2aLwVsLJ59IcR9LDH3kpQI2eb+LgtjzAhW0QXbIhu0PFp+8CvRqgReZzGs9mBr3MHEUUuoNMb/oLGXaKcG2F4r+KFsRFDG7dpEEMjyECKOpnd+FkJqp1; AWSALBTGCORS=GAsLoJVkvYUEEeN6MdVqoqZD+hHQucSvKhxgp63i7YRUADoL6ms5wwrA2aLwVsLJ59IcR9LDH3kpQI2eb+LgtjzAhW0QXbIhu0PFp+8CvRqgReZzGs9mBr3MHEUUuoNMb/oLGXaKcG2F4r+KFsRFDG7dpEEMjyECKOpnd+FkJqp1; _dd_s=rum=2&id=5ce66e8b-f5f8-44ed-aba3-410708f92eac&created=1779790177611&expire=1779791133521',
}

params = {
    'q': '380006',
    'lat': '21.1700000000000000',
    'lon': '72.8300000000000000',
}

response = requests.get('https://www.zomato.com/webroutes/location/search', params=params, cookies=cookies, headers=headers, impersonate="chrome124")

print(response.text)
print(response.status_code)