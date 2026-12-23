CGL 2016 Tier 2 — "relation between x and y" wala sawaal. Matlab θ ko gayab karna hai.

---

**Sawaal ki sabse zaroori line: "relation between x and y".**

Matlab: aisi equation chahiye jisme sirf x aur y hon, θ bilkul nahi. To humara poora kaam ek hi hai — **θ ko kaise maarein.**

---

**Pehle x aur y ko ek-ek term me la.**

x = cosec θ − sin θ = 1/sin θ − sin θ = (1 − sin²θ)/sin θ

x = cos²θ/sin θ

y = sec θ − cos θ = 1/cos θ − cos θ = (1 − cos²θ)/cos θ

y = sin²θ/cos θ

Kyun ye pehle kiya? Abhi x ek **ghatav** hai (cosec − sin). Ghatav ko square karo to beech me −2 cosec θ sin θ jaisa term aata hai, aur cheezein phailti jaati hain. Ek term (cos²θ/sin θ) bana diya to ab sirf **guna-bhaag** hai — aur guna-bhaag me sin, cos aapas me kat sakte hain.

---

**Ab x²y² dekh — yahin pehla katna hota hai:**

x²y² = (cos⁴θ/sin²θ) × (sin⁴θ/cos²θ)

x²y² = sin²θ cos²θ

Isko chhota naam de de: **k = sin²θ cos²θ**. To x²y² = k.

---

**Ab x² + y²:**

x² + y² = cos⁴θ/sin²θ + sin⁴θ/cos²θ

Neeche sin²θ cos²θ = k le ke:

x² + y² = (cos⁶θ + sin⁶θ)/k

Aur sin⁶θ + cos⁶θ = 1 − 3 sin²θ cos²θ = 1 − 3k.

Kyun 1 − 3k? (sin²θ + cos²θ)³ = 1 ko kholo: sin⁶ + cos⁶ + 3 sin²cos²(sin² + cos²) = 1 → sin⁶ + cos⁶ = 1 − 3k.

To:

x² + y² = (1 − 3k)/k

---

**Ab θ maarna hai — matlab k ko gayab karna hai.**

Upar k neeche baitha hai. Use hatane ka ek hi raasta: k se guna. Aur k = x²y² hai, to **x²y² se guna**:

x²y² (x² + y²) = 1 − 3k

Abhi bhi −3k bacha hai. Use kaatne ke liye +3k jodna hoga, aur 3k = 3x²y²:

x²y² (x² + y²) + 3x²y² = 1

x²y² (x² + y² + 3) = 1

Ye option B hai ✅

---

🛑 Ruk. Option A pe nazar mat atka.

x² + y² + 3 = 1 — ye ho hi nahi sakta. x² aur y² dono square hain, kabhi negative nahi. To x² + y² + 3 kam se kam 3 hai, 1 kaise banega? Bina hisaab ke kata.

---

🤔 Ab tu poochega: "Option B tak pahunchna to tab aasaan tha jab option saamne the. Bina option ke ye x²y² ka guna kaise sochta?"

Sahi pakda. Dhyan de — x² + y² ke neeche **wahi k** aaya jo x²y² hai. Ye sanyog nahi: x aur y ke neeche sin θ aur cos θ the, to x² + y² ke common neeche me sin²θ cos²θ aana hi tha. Jab bhi neeche wali cheez khud kisi doosre combo (yahan x²y²) ke barabar nikle, wahi combo guna karke θ mar jaata hai.

---

**🎯 Kamzori:** θ = 45° daal: x = √2 − 1/√2 = 1/√2, y bhi 1/√2 → x² = y² = 1/2. A: 1/2 + 1/2 + 3 = 4 ✗. B: (1/4)(1 + 3) = 1 ✓. C aur D: (1/2)(1 − 5) = −2 ✗. Teen kate (~25 sec). Fail kab: θ = 0° ya 90° mat lena — wahan cosec θ ya sec θ ki value hi nahi.

---

**Jawab: (B) x²y²(x² + y² + 3) = 1** ✅

✗ Agar x = cosec θ − sin θ ko seedha square karke chalte (x² = cosec²θ − 2 + sin²θ) → teen term, y² me bhi teen, aur θ kahin nahi katta — ulajh ke reh jaate.

**Bas itna:** x = cos²θ/sin θ, y = sin²θ/cos θ → x²y² = sin²θcos²θ = k, x² + y² = (1 − 3k)/k → k se guna, 3k jodo → x²y²(x² + y² + 3) = 1.
KHATAM | CGL:2016_T2_2017-01-12_shift_unspecified#92
