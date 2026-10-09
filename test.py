import requests
import json

url = "https://api.gpt.ge/v1/images/generations"

payload = json.dumps({
   "model": "gpt-image-2",
   "prompt": "一幅详细的图像描绘了一个广阔的石器时代城市，城市中高耸的摩天大楼由巨石和骨头构成。这里热闹非凡，各种性别和种族的人们共同展现出原始人和原始女性的统一外貌。他们身穿商务服装，与史前背景形成鲜明对比。化石化的塔楼点缀着石质天际线，而人们则保留着原始的设计，身上披着毛皮，搭配现代的西装和领带。形成了现代生活与史前时代的美丽融合。",
   "n": 1,
   "quality": "medium",
   "size": "1024x1024"
})
headers = {
   'Authorization': 'sk-nO3ozT38SR4q8u0w17175753D20b43C5Ac00A8F57f5820Bf',
   'Content-Type': 'application/json'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)