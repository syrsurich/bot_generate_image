import requests
from config import API_KEY
from urllib.parse import quote

def generate_image(prompt):
    headers = {
      "Authorization": "Bearer sk_QWtvTth2AW18AasPetyQumaja0KIXhgI"
   }
    params = {
    "model": "flux",      
    "width": 1024,        
    "height": 1024,       
    "nologo": "true",     
}
   
   # /image/{prompt}
   #cat in space
    base_url = "https://gen.pollinations.ai/"
    url = f"https://gen.pollinations.ai/image/{prompt}"

    response = requests.get(url, params=params, headers=headers)
    if response.status_code == 200:
      filename = 'cat.jpg'
      with open(filename, "wb") as photo:
         photo.write(response.content)
      #уникальное название
      return "успешно сохранена",filename
    else:
      return f"произошла ошибка{response.text}",filename

if __name__ == "__main__":
    text = generate_image("cat in space")
    print (text)
   