# # Mahsulotlar ro'yxati va miqdori
# mahsulotlar = {}

# def mahsulot_qoshish(nomi, miqdori):
#     if nomi in mahsulotlar:
#         mahsulotlar[nomi] += miqdori
#     else:
#         mahsulotlar[nomi] = miqdori

# def mahsulot_sotish(nomi, miqdori):
#     if nomi in mahsulotlar and mahsulotlar[nomi] >= miqdori:
#         mahsulotlar[nomi] -= miqdori
#         print(f"{miqdori} kg {nomi} sotildi.")
#     else:
#         print(f"{nomi} yetarli emas yoki mavjud emas.")

# def malumot():
#     print("Qolgan mahsulotlar:")
#     for nomi, miqdori in mahsulotlar.items():
#         print(f"{nomi}: {miqdori} kg")

# # Misol uchun:
# mahsulot_qoshish("baliq", 10)
# mahsulot_sotish("baliq", 2)
# malumot()

 
























# import random

# # Maxsus kod
# ADMIN_CODE = "olloyor"

# # Mahsulotlar ro'yxati
# products = {}
# taomlar = [
#     "osh", "somsa", "shashlik", "lavash", "choy", "qahva", "kabob", "lag'mon", "norin", "manti",
#     "qozon kabob", "sho'rva", "mastava", "palov", "achchiq sho'rva", "suyuq sho'rva", "jiz biz", "qiyma somsa",
#     "ayron", "salat", "vinegret", "shuba", "snek", "pitsa", "burger", "hot-dog", "fri kartoshka",
#     "tovuq qovurmasi", "qiyma lag'mon", "sous", "non", "shirinlik", "medovik", "tort", "pahlava",
#     "qaymoq", "muzqaymoq", "pepsi", "cola", "fanta", "sprite", "tarxun", "kompot", "suv", "qizil choy",
#     "yashil choy", "qora choy", "qatiq", "sutli choy", "espresso", "americano", "kapuchino", "latte",
#     "apelsin sharbati", "olma sharbati", "gilos sharbati", "red bull", "monster", "lipton ice tea", "mohito",
#     "oq non", "qora non", "kulcha", "baget", "pizza asos", "qatlama", "mol go'shti", "qo'y go'shti",
#     "tovuq go'shti", "kolbasa", "sosiska", "baliq", "losos", "seld", "kartoshka", "piyoz", "sabzi",
#     "pomidor", "bodring", "olma", "nok", "banan", "apelsin", "anor", "uzum", "gilos", "shaftoli",
#     "limon", "qulupnay", "kivi", "mandarin", "alpen gold", "kitkat", "snickers", "twix",
#     "marmelad", "pechenye", "chips", "popkorn", "barni", "mentos"
# ]

# # Tasodifiy narx va miqdor berish
# for taom in taomlar:
#     products[taom] = {
#         "miqdor": random.randint(10, 50),
#         "narx": random.randint(3000, 30000),
#         "sotilgan": 0
#     }

# def sotish_jarayoni():
#     while True:
#         msg = input("Mahsulot nomi yoki 'ortga' deb yozing: ").strip().lower()
#         if msg == "ortga":
#             break
#         elif msg in products:
#             try:
#                 soni = int(input(f"Nechta {msg} olasiz? "))
#                 if soni <= 0:
#                     print("⚠ Iltimos, 0 dan katta son kiriting.")
#                     continue
#                 if soni > products[msg]['miqdor']:
#                     print(f"⚠ Omborda faqat {products[msg]['miqdor']} dona bor.")
#                     continue
#                 products[msg]['miqdor'] -= soni
#                 products[msg]['sotilgan'] += soni
#                 umumiy_narx = soni * products[msg]['narx']
#                 print(f"✅ {soni} dona {msg.title()} tayyor! Narxi: {umumiy_narx} so'm.")
#             except ValueError:
#                 print("⚠ Iltimos, son kiriting.")
#         else:
#             print("❌ Bunday mahsulot yo‘q.")
            
# def hisobchi():
#     kod = input("🔑 Kodni kiriting: ").strip().lower()
#     if kod != ADMIN_CODE:
#         print("🚫 Uzr, bu bo‘lim faqat boshliq uchun!\n")
#         return
#     while True:
#         print("\n📊 Qaysi malumotni ko‘rmoqchisiz?")
#         print("1. Umumiy foyda")
#         print("2. Nima qancha sotildi")
#         print("3. Qancha mahsulot qoldi")
#         print("4. Eng ko‘p sotilgan mahsulot")
#         print("5. Eng kam sotilgan mahsulot")
#         print("6. O‘rtacha narxdagi mahsulotlar")
#         print("7. Sotuvlar umumiy statistikasi")
#         print("0. Ortga qaytish")
        
#         tanlov = input("Tanlang: ").strip()
        
#         if tanlov == "1":
#             jami_daromad = sum(info['sotilgan'] * info['narx'] for info in products.values())
#             print(f"💰 Umumiy daromad: {jami_daromad} so'm")
#         elif tanlov == "2":
#             print("📦 Sotilgan mahsulotlar:")
#             for nom, info in products.items():
#                 if info['sotilgan'] > 0:
#                     print(f"  {nom.title()} - {info['sotilgan']} dona")
#         elif tanlov == "3":
#             print("📋 Omborda qolgan mahsulotlar:")
#             for nom, info in products.items():
#                 print(f"  {nom.title()} - {info['miqdor']} dona")
#         elif tanlov == "4":
#             top_product = max(products.items(), key=lambda x: x[1]['sotilgan'])
#             print(f"🏆 Eng ko‘p sotilgan: {top_product[0].title()} ({top_product[1]['sotilgan']} dona)")
#         elif tanlov == "5":
#             low_product = min(products.items(), key=lambda x: x[1]['sotilgan'])
#             print(f"📉 Eng kam sotilgan: {low_product[0].title()} ({low_product[1]['sotilgan']} dona)")
#         elif tanlov == "6":
#             narxlar = [info['narx'] for info in products.values()]
#             ortacha = sum(narxlar) / len(narxlar)
#             print(f"📊 O‘rtacha narx: {int(ortacha)} so‘m")
#             print("📝 O‘rtacha narx atrofidagi mahsulotlar:")
#             for nom, info in products.items():
#                 if ortacha * 0.9 <= info['narx'] <= ortacha * 1.1:
#                     print(f"  {nom.title()} - {info['narx']} so‘m")
#         elif tanlov == "7":
#             jami_sotuv = sum(info['sotilgan'] for info in products.values())
#             jami_daromad = sum(info['sotilgan'] * info['narx'] for info in products.values())
#             print(f"📊 Umumiy sotuv: {jami_sotuv} dona")
#             print(f"💰 Umumiy daromad: {jami_daromad} so‘m")
#             print(f"📦 Qolgan mahsulotlar soni: {sum(info['miqdor'] for info in products.values())} dona")
#         elif tanlov == "0":
#             break
#         else:
#             print("⚠ Noto‘g‘ri tanlov.")

# print("🍵 Assalomu alaykum! Xizmat turini tanlang:")
# print("1. Ofitsiant")
# print("2. Sotuvchi")
# print("3. Hisobchi")

# while True:
#     xizmat = input("Tanlov: ").strip()
#     if xizmat == "1" or xizmat == "2":
#         sotish_jarayoni()
#     elif xizmat == "3":
#         hisobchi()
#     else:
#         print("⚠ Iltimos, 1, 2 yoki 3 ni tanlang.")

























import random

# Maxsus kod
ADMIN_CODE = "olloyor"

# Mahsulotlar ro'yxati
products = {}
taomlar = [
    "osh", "somsa", "shashlik", "lavash", "choy", "qahva", "kabob", "lag'mon", "norin", "manti",
    "qozon kabob", "sho'rva", "mastava", "palov", "achchiq sho'rva", "suyuq sho'rva", "jiz biz", "qiyma somsa",
    "ayron", "salat", "vinegret", "shuba", "snek", "pitsa", "burger", "hot-dog", "fri kartoshka",
    "tovuq qovurmasi", "qiyma lag'mon", "sous", "non", "shirinlik", "medovik", "tort", "pahlava",
    "qaymoq", "muzqaymoq", "pepsi", "cola", "fanta", "sprite", "tarxun", "kompot", "suv", "qizil choy",
    "yashil choy", "qora choy", "qatiq", "sutli choy", "espresso", "americano", "kapuchino", "latte",
    "apelsin sharbati", "olma sharbati", "gilos sharbati", "red bull", "monster", "lipton ice tea", "mohito",
    "oq non", "qora non", "kulcha", "baget", "pizza asos", "qatlama", "mol go'shti", "qo'y go'shti",
    "tovuq go'shti", "kolbasa", "sosiska", "baliq", "losos", "seld", "kartoshka", "piyoz", "sabzi",
    "pomidor", "bodring", "olma", "nok", "banan", "apelsin", "anor", "uzum", "gilos", "shaftoli",
    "limon", "qulupnay", "kivi", "mandarin", "alpen gold", "kitkat", "snickers", "twix",
    "marmelad", "pechenye", "chips", "popkorn", "barni", "mentos"
]

# Tasodifiy narx va miqdor berish
for taom in taomlar:
    products[taom] = {
        "miqdor": random.randint(10, 50),
        "narx": random.randint(3000, 30000),
        "sotilgan": 0
    }

# =======================
# Sotish jarayoni (Afitsiant va Sotuvchi)
# =======================
def sotish_jarayoni():
    while True:
        msg = input("\nMahsulot nomi yoki 'ortga' deb yozing: ").strip().lower()
        if msg == "ortga":
            print("🔙 Asosiy menyuga qaytdik.")
            break
        elif msg in products:
            try:
                soni = int(input(f"Nechta {msg} olasiz? "))
                if soni <= 0:
                    print("⚠ Iltimos, 0 dan katta son kiriting.")
                    continue
                if soni > products[msg]['miqdor']:
                    print(f"⚠ Omborda faqat {products[msg]['miqdor']} dona bor.")
                    continue
                products[msg]['miqdor'] -= soni
                products[msg]['sotilgan'] += soni
                umumiy_narx = soni * products[msg]['narx']
                print(f"✅ {soni} dona {msg.title()} tayyor! Narxi: {umumiy_narx} so'm.")
            except ValueError:
                print("⚠ Iltimos, son kiriting.")
        else:
            print("❌ Bunday mahsulot yo‘q.")

# =======================
# Hisobchi
# =======================
def hisobchi():
    kod = input("\n🔑 Kodni kiriting: ").strip().lower()
    if kod != ADMIN_CODE:
        print("🚫 Kod noto‘g‘ri. Hisobchi bo‘limiga kira olmaysiz.\n")
        return

    while True:
        print("\n📊 Hisobotlar:")
        print("1. Umumiy foyda")
        print("2. Nima qancha sotildi")
        print("3. Qancha mahsulot qoldi")
        print("4. Eng ko‘p sotilgan mahsulot")
        print("5. Eng kam sotilgan mahsulot")
        print("6. O‘rtacha narxdagi mahsulotlar")
        print("7. Sotuvlar umumiy statistikasi")
        print("0. Ortga qaytish")
        
        tanlov = input("Tanlang: ").strip()
        
        if tanlov == "1":
            jami_daromad = sum(info['sotilgan'] * info['narx'] for info in products.values())
            print(f"💰 Umumiy daromad: {jami_daromad} so'm")
        elif tanlov == "2":
            print("📦 Sotilgan mahsulotlar:")
            for nom, info in products.items():
                if info['sotilgan'] > 0:
                    print(f"  {nom.title()} - {info['sotilgan']} dona")
        elif tanlov == "3":
            print("🏷 Omborda qolgan mahsulotlar:")
            for nom, info in products.items():
                print(f"  {nom.title()} - {info['miqdor']} dona")
        elif tanlov == "4":
            top_product = max(products.items(), key=lambda x: x[1]['sotilgan'])
            print(f"🏆 Eng ko‘p sotilgan: {top_product[0].title()} ({top_product[1]['sotilgan']} dona)")
        elif tanlov == "5":
            low_product = min(products.items(), key=lambda x: x[1]['sotilgan'])
            print(f"📉 Eng kam sotilgan: {low_product[0].title()} ({low_product[1]['sotilgan']} dona)")
        elif tanlov == "6":
            narxlar = [info['narx'] for info in products.values()]
            ortacha = sum(narxlar) / len(narxlar)
            print(f"📊 O‘rtacha narx: {int(ortacha)} so‘m")
            print("📝 O‘rtacha narx atrofidagi mahsulotlar:")
            for nom, info in products.items():
                if ortacha * 0.9 <= info['narx'] <= ortacha * 1.1:
                    print(f"  {nom.title()} - {info['narx']} so‘m")
        elif tanlov == "7":
            jami_sotuv = sum(info['sotilgan'] for info in products.values())
            jami_daromad = sum(info['sotilgan'] * info['narx'] for info in products.values())
            print(f"📊 Umumiy sotuv: {jami_sotuv} dona")
            print(f"💰 Umumiy daromad: {jami_daromad} so'm")
            print(f"📦 Qolgan mahsulotlar soni: {sum(info['miqdor'] for info in products.values())} dona")
        elif tanlov == "0":
            print("🔙 Ortga qaytdik.")
            break
        else:
            print("⚠ Noto‘g‘ri tanlov.")

print("🍵 Assalomu alaykum! Xizmat turini tanlang:")
print("1. Ofitsiant 👨‍🍳")
print("2. Sotuvchi 🛒")
print("3. Hisobchi 📊")

while True:
    xizmat = input("Tanlov (1/2/3): ").strip()
    if xizmat == "1" or xizmat == "2":
        sotish_jarayoni()
    elif xizmat == "3":
        hisobchi()
    else:
        print("⚠ Iltimos, 1, 2 yoki 3 ni tanlang.")









