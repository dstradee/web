import requests
bot_token = '9025832498:AAEtk9h59Xw1Dj_2NAa1GenGA59ODBcl0rA'
chat_id = 6519651464
text = 'Prueba real completada, Pablo. Ya puedes escribirme /estado.'
url = f'https://api.telegram.org/bot{bot_token}/sendMessage'
payload = {'chat_id': chat_id, 'text': text}
response = requests.post(url, json=payload)
print(response.json())