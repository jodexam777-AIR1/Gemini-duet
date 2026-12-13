CGL 2017 Tier 2 — dikhne me seedha, par options dekh ke dar lagta hai. Dar mat, ek equation ka khel hai.

---

**Sawaal ki sabse zaroori line: "largest square which can be drawn inside it".**

Matlab: triangle ke andar jitna bada square ghus sake, utna bada. "Inside" = square ka koi hissa triangle ke bahar nahi.

Sabse bada kab hoga? Upar figure dekh. Square PQRS ki neeche wali side PQ triangle ke base BC par baithi hai, aur upar ke dono kone S aur R, triangle ki tedhi sides AB aur AC ko chhu rahe hain.

Kyun yahi sabse bada? Agar S ya R side ko na chhuen, to dono taraf thodi jagah bachi — square ko thoda aur bada kar sakte the. Jab dono kone side se chipak gaye, tab aur badhne ki jagah nahi. Yahi "largest" hai.

---

**Square ki side ka seedha formula nahi hai — to lambai kahan se pakdein?**

Square ki side s maan. Ab A se seedha neeche base tak lamb (height) dekh. Ye height do tukdon me bant gayi:

- neeche ka tukda = square ki oonchai = s
- upar ka tukda = A se SR tak = chhote triangle ASR ki height

Ab ye chhota triangle ASR kaisa hai? SR base BC ke parallel hai (square ki upar wali side). Parallel line kaatne se A ke paas ke angle wahi 60° rehte hain. To ASR bhi equilateral hai, aur uski side = SR = s.

Kyun ye pakadna zaroori: ye na pakadte to upar wale tukde ki lambai nahi milti, aur s ki equation banti hi nahi.

Equilateral triangle ki height:

> height = (√3/2) × side

Bada triangle: height = (√3/2) × 12 = 6√3

Chhota triangle ASR: height = (√3/2) × s

---

**Ab dono tukde jod — poori height ke barabar.**

> s + (√3/2)s = 6√3

2 se guna kar (fraction hatane ke liye):

2s + √3 s = 12√3

s(2 + √3) = 12√3

s = 12√3 / (2 + √3)

Neeche (2 + √3) hai — iska square karna ganda hoga. Isliye neeche ka √ hata: upar-neeche (2 − √3) se guna.

Kyun (2 − √3)? Kyunki (2 + √3)(2 − √3) = 4 − 3 = 1. Neeche seedha 1 ban jaata hai.

s = 12√3 × (2 − √3) = 24√3 − 36

---

**Area = s²**

s² = (24√3 − 36)²

= (24√3)² + 36² − 2 × 24√3 × 36

(24√3)² = 576 × 3 = 1728

36² = 1296

2 × 24 × 36 = 1728 → beech wala term = 1728√3

s² = 1728 + 1296 − 1728√3 = 3024 − 1728√3

🛑 Ruk. Tick mat kar abhi — option C bhi 3024 aur 1728√3 se hi bana hai, bas beech me "+" hai.

Yahan sabse common galti: rationalise karte waqt neeche (2 − √3) likh dena, to s = 24√3 + 36 aa jaata hai, aur square karke 3024 + 1728√3 — yahi option C hai. Galat kyun: hamari equation me neeche (2 + √3) tha, uska jodidar (2 − √3) hai, isliye s me minus aata hai.

🤔 Ab tu poochega: "Sir, minus aaya to jawab negative to nahi?"

Sahi pakda. Jaanch le: 24√3 ≈ 41.57, to s ≈ 41.57 − 36 = 5.57 — positive ✓. Aur s² ≈ 31.

Ek aur jaanch: poore triangle ka area = (√3/4) × 144 = 36√3 ≈ 62. Square uske andar hai, to area 62 se kam hona hi chahiye. 31 < 62 ✓. Option C ≈ 6017 — triangle se sau guna bada, andar ghus hi nahi sakta.

---

**Option A kyun nahi?** A = 1512 − 864√3, yaani B ka theek aadha (≈ 15.5). Hamare hisaab me s² seedha 3024 − 1728√3 aaya, kahin bhi 2 se extra bhaag nahi hua — isliye aadha wala option jaal hai, jawab nahi.

---

🎯 Kamzori: square triangle ke andar hai, to area 62 se kam. C (≈ 6017) aur D (≈ 3008) dono hazaaron me — ~5 sec me kate. A (≈ 15.5) aur B (≈ 31) dono 62 se chhote hain, unme se chunne ke liye s nikalna hi padega.

**Jawab: (B) 3024 − 1728√3** ✅

✗ Agar square ki jagah "sabse bada circle" poocha hota → wahan s + (√3/2)s wali equation nahi chalti, circle teeno side ko chhuta hai (incircle, r = height ÷ 3); ye height-todne wala tareeka square ke liye hi hai.

**Bas itna:** height = square ki side + upar ke chhote equilateral ki height → s + (√3/2)s = (√3/2)a → s = a√3/(2 + √3), phir square.
KHATAM | CGL:2017_T2_2018-03-09_shift_unspecified_PYST_10#34
