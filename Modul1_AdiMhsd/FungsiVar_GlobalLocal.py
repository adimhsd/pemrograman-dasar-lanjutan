# membuat variabel global 
nama = "Adi Muhamad" 
umur = 35 

def tampil(): 
    # ini variabel lokal 
    nama = "Muhamad Debian" 
    umur = 13 

    # mengakses variabel lokal 
    print('\ncetak variabel lokal') 
    print("Nama: %s" % nama) 
    print("Umur: %s" % umur) 

# mengakses variabel global 
print('cetak variabel global') 
print("Nama: %s" % nama) 
print("Umur: %s" % umur) 

# memanggil fungsi tampil() 
tampil()
