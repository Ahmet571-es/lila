# Harf bölümleri: MEB (Maarif Modeli) sırası. Her satır: yeni harfler | okunacak kelimeler (resimli olanlar emoji ile) 
HARF=['ane','til','oku','rım','üsö','ydz','çbg','cşp','hvğ','fj']
# kelime emoji ; '-' : resimsiz (yalnız ses/hece/cümle oyunlarında)
R={
1:"""anne 👩‍👧|nane 🌿|nene 👵|ana -|an -|en -|ne -""",
2:"""at 🐎|et 🥩|lale 🌷|el ✋|anten 📡|elli 5️⃣0️⃣|alet 🛠️|tel -|nal -|Lila @lila|Ela @ela|Nil @nil|ata -|ten -|tane -|inat -|ile -|al -|atla -""",
3:"""ok 🏹|okul 🏫|kutu 📦|kek 🧁|kale 🏰|inek 🐄|tilki 🦊|koltuk 🛋️|kilit 🔒|nota 🎵|kanat 🪽|iki 2️⃣|kule 🗼|kol 💪|kulak 👂|toka @toka|etek -|on 🔟|oku -|kat -|not -|nokta -|ekin 🌾|kukla -""",
4:"""arı 🐝|elma 🍎|limon 🍋|kar ❄️|tren 🚂|kalem ✏️|roket 🚀|mantar 🍄|armut 🍐|marul 🥬|mum 🕯️|tırtıl 🐛|kartal 🦅|kurt 🐺|orman 🌲|mor 🟣|tarak @tarak|krem 🧴|kulaklık 🎧|kare 🟥|nar -|rakun 🦝|irmik -|ırmak -|altı 6️⃣|karınca 🐜~""",
5:"""süt 🥛|su 💧|saat ⏰|aslan 🦁|masa @masa|resim 🖼️|makas ✂️|sarımsak 🧄|salata 🥗|maske 🎭|kestane 🌰|sinek 🪰|mısır 🌽|ananas 🍍|sekiz 8️⃣~|soru ❓|ütü -|süs -|örtü @ortu|sarı 🟡|tost -|kasa -|türkü -|söküm -|salatalık 🥒|motosiklet 🏍️|asker 💂|kasım -""",
6:"""ay 🌙|ayı 🐻|ayna 🪞|yıldız ⭐|dondurma 🍦|ördek 🦆|yumurta 🥚|zil 🔔|kaz 🪿|kiraz 🍒|üzüm 🍇|muz 🍌|domates 🍅|kedi 🐱|kuzu @kuzu|ada 🏝️|deniz 🌊|maymun 🐒|radyo 📻|yüzük 💍|kolye 📿|tuz 🧂|yedi 7️⃣|dört 4️⃣|kırmızı 🔴|dil 👅|düdük 📯~|kızak 🛷|yunus 🐬|sincap 🐿️~|düzen -|adres -|oda -|yol -|yaz -|kayak 🎿|yaka -|yaya 🚶‍♀️""",
7:"""çanta @canta|çilek 🍓|çiçek 🌸|balon 🎈|bebek 👶|balık 🐟|bulut ☁️|gözlük 👓|gül 🌹|gemi 🚢|araba 🚗|biber 🌶️|bal 🍯|balina 🐋|kelebek 🦋|robot 🤖|çorba 🍲|göz 👁️|bot 👢|uçak ✈️|uçurtma @ucurtma|gitar 🎸|kanguru 🦘|geyik 🦌|bisiklet 🚲|otobüs 🚌|tabak 🍽️|saç @sac|taç 👑|çekiç 🔨|bilezik -|buz 🧊|bina 🏢|boya 🎨|dede @dede|çiftlik ~|boynuz -|bardak -|elbise 👗|ağız ~""",
8:"""şapka 👒|şemsiye ☂️|güneş ☀️|pasta 🎂|kapı 🚪|kitap 📖|top ⚽|çorap 🧦|kuş 🐦|peynir 🧀|şeker 🍬|patates 🥔|patlıcan 🍆|papatya 🌼|ceket 🧥|cüzdan 👛|örümcek 🕷️|ateş 🔥|karpuz 🍉|yaprak 🍁|köpek 🐶|köprü 🌉|kaplan 🐯|penguen 🐧|piyano 🎹|paten ⛸️|kaşık 🥄|sincap 🐿️|karınca 🐜|kitaplık -|pembe -|böcek 🐞|turuncu 🟠|cami 🕌|paspas -|sepet 🧺|taş 🪨|diş 🦷|baş -|beş 5️⃣""",
9:"""hediye 🎁|havuç 🥕|ev 🏠|kahve ☕|ağaç 🌳|yağmur 🌧️|dağ ⛰️|kurbağa 🐸|kaplumbağa 🐢|tavşan 🐰|tavuk 🐔|horoz 🐓|helikopter 🚁|harita 🗺️|mavi 🔵|vapur ⛴️|voleybol 🏐|eldiven 🧤|ahtapot 🐙|hamburger 🍔|anahtar 🔑|deve 🐪|ağız 👄|vazo 🏺|havlu -|yağ -|hurma -|hilal ☪️~|ceviz 🌰~|kahverengi 🟤|vişne 🍒~|cetvel 📏|salyangoz 🐌|yuva 🪺|boğa 🐂|doğum -|buğday 🌾~""",
10:"""fil 🐘|zürafa 🦒|fare 🐭|fener 🏮|telefon 📱|fırça 🖌️|jimnastik 🤸‍♀️|futbol ⚽~|kafes -|flamingo 🦩|zarf ✉️|fıstık 🥜|pijama -|jöle 🍮|plaj 🏖️|fotoğraf 📸|fındık -|defter 📓|ejderha 🐉|cüce -|sınıf -|kürek -|tarif -|çiftçi 👨‍🌾|iftar -|pilav -|sahur -""",
}
