print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
def	chatbot():
    print("Halo! Saya Chatbot Sederhana. Ketik 'keluar' untuk mengakhiri.")
    while True:
        user_input = input("Kamu: ").lower()
        if user_input == "keluar":
            print("Chatbot:	Sampai jumpa!")
            break
        elif "nama"	in user_input:
            print("Chatbot: Nama saya adalah BotKampus.")
        elif "halo"	in user_input or "hai" in user_input:
            print("Chatbot: Hai juga! Ada yang bisa saya bantu?")
        elif "cuaca" in user_input:
            print("Chatbot: Saya tidak bisa mengecek cuaca sekarang, coba tanyakan ke Google ya :)")
        elif "lapar" in user_input:
            print("Chatbot: Apa yang ingin kamu makan?")
        elif "rekomendasi" in user_input:
            print("Chatbot: Bagaimana dengan pizza, burger, atau sushi?")
        elif "makanan" in user_input:
            print("Chatbot: Bagaimana dengan makanan ringan seperti keripik atau cokelat?")
        elif "suka" in user_input:
            print("Chatbot: Bagaimana dengan makanan gurih seperti keripik atau popcorn?")
        elif "tidak suka" in user_input:
            print("Chatbot:	Baiklah, apa yang kamu suka?")
        else:
            print("Chatbot: Maaf, saya belum mengerti maksudmu.")
chatbot()