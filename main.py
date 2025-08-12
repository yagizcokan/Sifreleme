import random

sifre_elemanlari = list("+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890")
uzunluk = int(input("Şifreniz kaç karakter uzunluğunda olsun?"))

sifre = []

for i in range(uzunluk):
    eleman = random.choice(sifre_elemanlari)
    sifre.append(eleman)

print("".join(sifre))
