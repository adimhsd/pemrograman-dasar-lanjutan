import requests

# Mengirim request GET ke Google
response = requests.get('https://sahamindonesia.id/')

# Memeriksa status code
if response.status_code == 200:
    print('Request berhasil!')
    print(response.text)
else:
    print('Terjadi kesalahan:', response.status_code)
