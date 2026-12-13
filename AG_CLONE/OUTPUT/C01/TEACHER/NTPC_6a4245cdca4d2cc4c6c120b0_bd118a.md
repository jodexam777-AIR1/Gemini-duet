**NTPC 2026 — ratio + perimeter + Heron. Charon option √ wale hain, to farak sirf aage ke number aur andar ke root me hai.**

---

**Sawaal ki sabse zaroori line: "sides are in the ratio 5 : 6 : 7".**

Matlab: side asal me 5 hisse, 6 hisse, 7 hisse hain. Ek hisse ki value perimeter 90 se niklegi.

Pehle check kar ki ye right triangle to nahi:
5² + 6² = 25 + 36 = 61
7² = 49
Barabar nahi → right angle nahi.

Kyun check kiya? Right triangle hota to seedha 1/2 × base × height lag jaata. Yahan nahi hai, aur height bhi nahi di. Teen side pata hain, bas. Teen side se area ka raasta ek hi hai: Heron.

> Area = √( s × (s − a) × (s − b) × (s − c) ), jahan s = aadha perimeter

---

**Heron pehle chhote triangle (5, 6, 7) pe laga, asli pe nahi.**

s = (5 + 6 + 7) ÷ 2 = 9
s − a = 4, s − b = 3, s − c = 2

Area = √(9 × 4 × 3 × 2) = √216
216 = 36 × 6 → area = 6√6

Kyun chhote pe? Asli side pe lagata to s = 45 aur √(45 × 20 × 15 × 10) = √135000 nikaalna padta. Itna bada root exam me galti ka ghar hai. Chhote number pe √216 turant 6√6.

---

**Ab bada kar.**

Perimeter me 5 + 6 + 7 = 18 hisse hain.
18 hisse = 90 → 1 hissa = 5

Asli side = 25, 30, 35 (har side 5 guna)

🛑 Ruk. Mujhe pata hai haath 6√6 × 5 = 30√6 karne ja raha hai.
Side 5 guna hui, area 5 guna nahi hota. Area me do lambai ka guna hota hai (base × height). Dono lambai 5 guna → area 5 × 5 = 25 guna.

Saboot chhote triangle se: 3-4-5 ka area = 1/2 × 3 × 4 = 6. Side doguni kar: 6-8-10 ka area = 1/2 × 6 × 8 = 24. Side 2 guna, area 4 guna (2²), 2 guna nahi.

Asli area = 6√6 × 25 = 150√6 cm²

---

🤔 Ab tu poochega: "Seedha 25, 30, 35 pe Heron lagata to bhi yahi aata?"

Sahi pakda, aata. Bas bhaari hai:
45 × 20 × 15 × 10 = 135000 = 22500 × 6
√22500 = 150 → 150√6 ✓

Dono raaste same jagah pahunche. Chhote pe karna sirf hisaab halka karta hai.

---

**🎯 Kamzori:** 5 : 6 : 7 pe Heron se 6√6 aaya, asli area = 6√6 × k². k² (yahan 25) root ke bahar guna hota hai, root ke andar kuch nahi badalta, to jawab me root sirf √6 hi ho sakta hai. C (√3) aur D (√7) kat gaye, ~15 sec. Par A aur B dono √6 wale hain, wahan k² = 25 se guna karke hi 150√6 milega.

---

**Jawab: (A) 150√6 cm²** ✅

✗ Agar 90 perimeter ki jagah semi-perimeter (s) hota → 9 hisse = 90, k = 10, area = 6√6 × 100 = 600√6; tab 150√6 galat, kyunki hissa perimeter (18) se nahi, s (9) se banta.

**Bas itna:** ratio wale chhote triangle pe Heron, phir side k guna → area k² guna.
KHATAM | NTPC:6a4245cdca4d2cc4c6c120b0
