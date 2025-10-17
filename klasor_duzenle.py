import os
def klasor_duzenle():
    ana_klasor=input("Düzenlemek istediğiniz klasörü giriniz: ").strip()
    if not os.path.isdir(ana_klasor):
        print("Geçersiz klasör yolu")
        return

    dosyalar=[]
    uzantilar=[]

    for dosya in os.listdir(ana_klasor):
        if os.path.isfile(os.path.join(ana_klasor,dosya)):
            dosyalar.append(dosya)

    for dosya in dosyalar:
        uzanti= dosya.split(".")[-1]
        if uzanti in uzantilar:
            continue
        else:
            uzantilar.append(uzanti)

    for uzanti in uzantilar:
        if os.path.isdir(os.path.join(ana_klasor,uzanti)):
            continue
        else:
            os.mkdir(os.path.join(ana_klasor,uzanti))

    for dosya in dosyalar:
        uzanti=dosya.split(".")[-1]
        os.rename(os.path.join(ana_klasor,dosya),os.path.join(ana_klasor,uzanti,dosya))

if __name__ == "__main__":
    klasor_duzenle()


