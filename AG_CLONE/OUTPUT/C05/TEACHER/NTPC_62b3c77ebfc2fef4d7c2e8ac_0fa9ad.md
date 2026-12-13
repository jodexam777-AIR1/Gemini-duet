**RRB NTPC CBT 2 (12 June 2022) — upar θ baitha hai, par options me θ kahin nahi. Yahi pehla ishara hai.**

Dekh, sawaal "Evaluate" bol raha hai, yaani ek pakki sankhya chahiye. Par upar cos²(45° + θ) aur cos²(45° − θ) me θ hai, aur θ ki value kahin di hi nahi.

**Sabse zaroori baat: θ diya nahi, options me bhi θ nahi. Matlab upar wala hissa θ chahe jo ho, ek hi number banna chahiye.**

Sawaal ke do hisse hain: upar (numerator) aur neeche (denominator). Dono alag nikaalenge, phir bhaag.

---

**Upar: dono angle jod ke dekh.**

(45° + θ) + (45° − θ) = 90°

θ kat gaya, jod 90° bacha. Jin do angle ka jod 90° ho, unme ek ka cos = doosre ka sin. Ye wahi purana niyam hai:

> cos(90° − x) = sin x

Yahan 45° − θ = 90° − (45° + θ). To:

cos(45° − θ) = sin(45° + θ)

Ab upar ban gaya:

cos²(45° + θ) + sin²(45° + θ) = 1

**Kyun ye jodi dekhi?** θ ki value nahi di, to table se cos(45° + θ) nikaal hi nahi sakta. cos(A + B) wale formula se kholta to (cos 45° cos θ − sin 45° sin θ)² jaise do lambe square kholne padte, phir beech ke tukde katne ka intezaar. Jod 90° dekhte hi ek cos, sin ban gaya, aur sin² + cos² = 1 ne θ ko poora gayab kar diya. Isi liye options me θ nahi hai.

---

**Neeche: table ki value daal, par kram se.**

Pehle teen value (cosec = 1/sin, sec = 1/cos):

sin 30° = 1/2 → cosec 30° = 2 → cosec²30° = 4
sin 45° = 1/√2 → sin²45° = 1/2
cos 60° = 1/2 → sec 60° = 2 → sec²60° = 4

Neeche = 4 × 1/2 − 4

Pehle guna: 4 × 1/2 = 2
Phir ghatao: 2 − 4 = −2

**Kyun pehle guna?** cosec²30° aur sin²45° ke beech koi chinh nahi likha, matlab wo guna hai — aur guna minus se pehle hota hai. Ulta karta (pehle 1/2 − 4) to 4 × (−7/2) = −14 aata, jo kisi option se nahi milta.

---

**Ab bhaag:**

Value = 1 ÷ (−2) = −1/2

🛑 Ruk. Tick mat kar abhi — pehle chinh dekh.

Options me 1/2 bhi hai (D) aur −1/2 bhi (A). Examiner ne dono jaan-boojh ke rakhe hain. Neeche 2 − 4 me chhote se bada ghata, isliye minus aaya — aur ye minus jawab tak saath chalta hai.

Yahan sabse common galti: 2 − 4 ko aadat se "4 − 2 = 2" likh dena. Galat kyun: sawaal me cosec²30° sin²45° pehle likha hai aur sec²60° baad me; kram ulta kiya to chinh ulta. Isi se D (1/2) aata hai.

Doosri galti: beech ka minus plus padh liya → 2 + 4 = 6 → 1/6. Yahi C ka jaal hai.

---

🤔 Ab tu poochega: "Upar har baar 1 hi aata hai kya, chahe angle kuch bhi ho?"

Sahi pakda. Nahi. Ye poora khel jod 90° pe tika hai. Ek knob badal ke dekh:

cos²(45° + θ) + cos²(45° − θ) → jod 90° → 1
cos²(30° + θ) + cos²(60° − θ) → jod phir 90° → phir bhi 1
cos²(30° + θ) + cos²(30° − θ) → jod 60° → θ = 0° pe 1.5, θ = 30° pe 1.25 — ek number nahi

To pehle jod dekh, phir hi "= 1" likh.

---

🎯 Kamzori: options me θ nahi → θ = 0° daal de: upar = cos²45° + cos²45° = 1/2 + 1/2 = 1, neeche −2 → −1/2, sirf A bacha (~20 sec). Kab fail ✗: jab options me hi θ ho — tab ek value daal ke pakka nahi hota.

**Jawab: (A) −1/2** ✅

✗ Agar upar ke angle (45° + θ) aur (30° − θ) hote → jod 75°, 90° nahi → cos ko sin nahi bana sakte, "= 1" wala raasta fail; tab θ ki value di honi chahiye thi.

**Bas itna:** do angle ka jod 90° dikhe to ek cos ko sin bana do → sin² + cos² = 1; neeche table value daalo, pehle guna phir minus, aur chinh ke saath bhaag.
KHATAM | NTPC:62b3c77ebfc2fef4d7c2e8ac
