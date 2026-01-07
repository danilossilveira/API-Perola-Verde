import requests

url = 'https://hydralinks.pages.dev/sources/fitgirl.json'

response = requests.get(url)

print(response)

dados_json = response.json()
dados_jogos = {}
for item in dados_json['downloads']:
    nome_do_jogo = item['title']
    dados_jogos[nome_do_jogo] = []
    dados_jogos[nome_do_jogo].append({ 
    'uploadDate' : item['uploadDate'],
    'fileSize' : item['fileSize'],
     })  
      
    print(f'{nome_do_jogo}\n')






