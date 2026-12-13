**CGL 2018 Tier 2 — neeche teen term hain, unhe todne ka ek hi pakka raasta: conjugate se guna.**

---

**Sawaal ki sabse zaroori baat: neeche (1 + sin A + cos A) hai, aur options me 1 ± sin A ± cos A jaise roop hain.**

Matlab jawab me neeche wala fraction gaayab hona chahiye. Teen term wala neeche seedha kisi cheez se nahi kat-ta. To use do term jaisa dekhna padega.

---

**Neeche ko do tukdon me dekh.**

> 1 + sin A + cos A = (1 + sin A) + cos A

Ab ye (x + y) roop hai: x = 1 + sin A, y = cos A.

Kyun aise? (x + y) ko (x − y) se guna karo to x² − y² banta hai — square aaya to sin² + cos² = 1 lag sakta hai. Bina square ke trigonometry ki koi identity hi nahi lagti.

To upar-neeche dono ko (1 + sin A − cos A) se guna kar.

---

**Neeche ka hisaab:**

> (1 + sin A)² − cos²A
> = 1 + 2 sin A + sin²A − cos²A

Ab 1 − cos²A = sin²A. Kyun yahi jodi chuni? Neeche se cos² ko hatana hai, kyunki upar sirf sin A hai — cos bacha rehta to upar se kabhi nahi kat-ta.

> = sin²A + 2 sin A + sin²A
> = 2 sin A + 2 sin²A
> = 2 sin A(1 + sin A)

🛑 Ruk. Ab upar dekh.
Upar pehle se 2 sin A(1 + sin A) tha. Neeche bhi bilkul wahi aa gaya! Isi liye ye guna kiya tha — examiner ne upar wala tukda jaan-boojh ke yahi rakha hai.

**Upar ka hisaab:**

> 2 sin A(1 + sin A) × (1 + sin A − cos A)

---

**Kaat do:**

> [2 sin A(1 + sin A)(1 + sin A − cos A)] / [2 sin A(1 + sin A)] = 1 + sin A − cos A

🤔 Ab tu poochega: "(1 + cos A) + sin A tod ke (1 + cos A − sin A) se guna karta to?"
Sahi pakda — wo bhi conjugate hai, par tab neeche (1 + cos A)² − sin²A = 2 cos A(1 + cos A) aata. Upar 2 sin A(1 + sin A) hai — ye kat-ta nahi. Isliye **jo tukda upar hai, wahi (1 + sin A) x banao**. Upar dekh ke grouping chuno.

Check (A = 90°): sawaal = 2 × 1 × 2 ÷ (1 + 1 + 0) = 2; option B = 1 + 1 − 0 = 2 ✓
Python se bhi (A = 37°, 30°) sawaal aur option B barabar ✓

---

**🎯 Kamzori:** A = 90° daal → value 2. Options: A = 1 + 1·0 = 1, B = 2, C = 1, D = 1 + 0 − 1 = 0 → A, C, D kate (~10 sec).

**Jawab: (B) 1 + sin A − cos A** ✅

✗ Agar kamzori me A = 45° daalta → sin A = cos A, to B aur D dono 1 aate (tie), aur ek option nahi chunta. 45° yahan mat lo.

**Bas itna:** neeche ko (1 + sin A) + cos A dekho, (1 + sin A − cos A) se guna karo → neeche 2 sin A(1 + sin A) banta hai jo upar se kat-ta hai → 1 + sin A − cos A.
KHATAM | CGL:2018_T2_2019-09-11_shift_unspecified#98
