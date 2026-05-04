import random

def oyun():
    print("--- Sayı Tahmin Oyununa Hoş Geldin! ---")
    hedef_sayi = random.randint(1, 100)
    deneme_hakki = 0
    
    print("1 ile 100 arasında bir sayı tuttum. Bakalım bilecek misin?")

    while True:
        tahmin = int(input("Tahminin nedir?: "))
        deneme_hakki += 1

        if tahmin < hedef_sayi:
            print("Daha yüksek bir sayı söyle!")
        elif tahmin > hedef_sayi:
            print("Daha düşük bir sayı söyle!")
        else:
            print(f"Tebrikler! {deneme_hakki} denemede bildin.")
            break

if __name__ == "__main__":
    oyun()
