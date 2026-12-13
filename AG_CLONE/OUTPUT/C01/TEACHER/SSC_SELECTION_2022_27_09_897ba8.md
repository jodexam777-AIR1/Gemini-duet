Selection Post 2022 — do formula ek saath (triangle ka area, circle ka area). Number bade hain, par sahi jagah todo to sab kat jaata hai.

---

**Sawaal ki sabse zaroori line: "circular field whose area is equal to six times the area of a triangular field".**

Matlab:

circle ka area = 6 × triangle ka area

Triangle ki teeno side di hain (35, 53, 66). Circle ka **radius** poocha hai. To raasta: triangle ka area → 6 guna → circle ka area → r.

🛑 Pehle ye line ulti mat padh lena. "Circle = 6 × triangle" hai, "triangle = 6 × circle" nahi. Isi ka trap-bhai sawaal neeche hai.

---

**Triangle ka area — pehle triplet jaancho.**

Kyun pehle ye? Right-angled triangle hota to area = 1/2 × do chhoti side, ek line ka kaam.

35² + 53² = 1225 + 2809 = 4034

66² = 4356

Barabar nahi → 90° nahi → seedha 1/2 × base × height nahi lagega (height pata hi nahi).

Teen side diye hon aur height na ho, to area ka raasta **Heron** hai:

Area = √[s(s − a)(s − b)(s − c)]

s = aadha perimeter.

---

**Heron lagao.**

s = (35 + 53 + 66) ÷ 2 = 154 ÷ 2 = 77

s − a = 77 − 35 = 42

s − b = 77 − 53 = 24

s − c = 77 − 66 = 11

Area = √(77 × 42 × 24 × 11)

🛑 Ruk. Ab guna mat kar.

Yahan sabse common atkan: chaaron ka guna (853776) kar ke root dhoondhna. Ye galat nahi, par atkata kyun hai: itne bade number ka root exam me haath se nikaalna mushkil hai. Jode bana ke todo to root apne aap bahar aata hai:

77 × 11 = 7 × 11 × 11 = 7 × 11²

42 × 24 = 1008 = 7 × 144 = 7 × 12²

To andar: 7 × 11² × 7 × 12² = 7² × 11² × 12²

Area = 7 × 11 × 12 = 924 m²

---

**Ab circle.**

22/7 × r² = 6 × 924

r² = 6 × 924 × 7/22

Pehle 924 ÷ 22 = 42 (π ka 22 yahin kat gaya)

r² = 6 × 42 × 7 = 42 × 42

r = 42 m

Kyun 924 ÷ 22 pehle? 6 × 924 = 5544, phir × 7, phir ÷ 22 — lamba. 22 pehle kaato to 6 × 7 = 42 saamne aa jaata hai aur r² = 42 × 42 seedha dikh jaata hai.

---

🤔 **Ab tu poochega: "42 to (A) bhi hai, aur 21 (D) bhi — dono me kaise na fisloon?"**

Sahi pakda. (D) 21 isliye rakha hai ki koi 42 nikaal ke soche "ye diameter hai" aur aadha kar de. Par humne πr² me r ki jagah value rakhi thi, to jo nikla wo **radius** hi hai. Sawaal bhi radius maang raha hai. Aadha karne ka koi kaaran nahi.

---

**⚠ Trap-bhai:** SSC:GD_2021_35#24 me line ulti hai — "triangle ka area = k × circle ka area". Tab 6 se **guna** nahi, **bhaag** hoga. Isi sawaal pe karke dekh: πr² = 924 ÷ 6 = 154 → r² = 154 × 7/22 = 49 → r = 7. Bas "kaun kiska k guna" ulta, aur jawab 42 se 7.

---

**Jawab: (A) 42** ✅

✗ Agar line ulti hoti (triangle = 6 × circle) → r = 7; 42 tab galat, kyunki 6 se guna nahi, bhaag lagta.

**Bas itna:** triplet fail → Heron (s = 77; 42, 24, 11) → jode bana ke root = 924 → 22/7 × r² = 6 × 924 → r = 42.
KHATAM | SSC:SELECTION_2022_27#09
