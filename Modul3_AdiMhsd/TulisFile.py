#membaca file databaru.txt dengan mode write 
data = open("C:\Python38\PythonLanjutan\Modul3_AdiMhsd\data_baru.txt", "w") 

#menulis kalimat di file databaru.txt 
data.write("Adi Muhamad adalah Dosen UNIKU \n") 
data.write("Debian adalah Mahasiswa Bisnis Digital \n") 
data.close()