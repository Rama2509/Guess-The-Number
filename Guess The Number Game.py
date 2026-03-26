# Game Tebak Angka

import random as rd
print(" SELAMAT DATANG DI GAME TEBAK ANGKA😎 ".center(100,"="))

total_ronde = 3
ronde = 1
skor = 0
while ronde <= total_ronde:
    nyawa = 3
    angka_acak = rd.randint(1,3)
    print(f"Ronde ke-{ronde} \nAnda memiliki {" ❤️ "*nyawa}. \nGunakanlah untuk menjawab dengan tepat!")
    while nyawa > 0:
        jawaban = int(input("Silakan Masukkan Jawaban Anda \t: "))
        if jawaban == angka_acak:
            skor += nyawa*10
            print(f"SELAMAT, TEBAKAN ANDA TEPAT👌")
            break
        else:
            nyawa -= 1
            print(f"TEBAKAN ANDA SALAH🤭 \n")
            if nyawa == 0:
                print(f"JAWABANNYA ADALAH \t: {angka_acak}")
                break
            print(f"Sisa nyawa Anda {" ❤️ "*nyawa}")
            if jawaban > angka_acak:
                print(f"Angka yang Anda masukkan terlalu besar!\n")
            else:
                print(f"Angka yang Anda masukkan terlalu kecil!\n")
    print(f"Perolehan skor Anda pada ronde ke-{ronde} adalah {skor}")
    print("="*100,"\n")
    ronde += 1
print(f"GAME TELAH BERAKHIR \nTotal Tebakan Benar \t: {skor}")
        