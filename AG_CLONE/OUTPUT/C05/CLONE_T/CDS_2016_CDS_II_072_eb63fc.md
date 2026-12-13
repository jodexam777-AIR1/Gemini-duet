**Namuna (CHSL 2023) hubahu yahi sawaal hai — same shart, same expression. Bas options ka kram badla: yahan 0, 1, 2, 4 hain aur 1 ab (B) pe hai.**

---

**Sawaal todo: shart sirf sin me, poocha sirf cos me.**

Shart: sin x + sin²x = 1
Poocha: cos⁸x + 2cos⁶x + cos⁴x

Pehle ek pul chahiye jo sin ko cos se jode.

---

**Pul: sin²x ko us taraf bhej.**

> sin x = 1 − sin²x = cos²x
>
> **sin x = cos²x**

Kyun ye? Poochi cheez me cos ki saari ghaat even hain (4, 6, 8) — sab cos²x se banti hain. Ab har cos²x ki jagah sin x rakh sakte hain, aur shart sin me hi hai. Ye na karte to x nikaalna padta: sin x ≈ 0.618 (x ≈ 38.17°) — table ka angle nahi, wahan se cos⁸x nikaalna saza.

---

**Har cos ghaat ko sin me badal.**

> cos⁴x = (cos²x)² = sin²x
> cos⁶x = (cos²x)³ = sin³x
> cos⁸x = (cos²x)⁴ = sin⁴x

Expression ban gaya:

> sin⁴x + 2sin³x + sin²x

---

**1, 2, 1 pehchaan — ye poora square hai.**

> a² + 2ab + b² = (a + b)²

a = sin²x, b = sin x lo:
a² = sin⁴x ✓ · 2ab = 2sin³x ✓ · b² = sin²x ✓

> sin⁴x + 2sin³x + sin²x = (sin²x + sin x)²

Kyun square banaya? Bracket me **sin²x + sin x** aa baitha — yahi to shart hai = 1. Teen alag pad latke rehte to unki value kisi ko pata nahi; square banate hi shart seedha lag gayi.

> = 1² = **1**

Python jaanch: sin x ≈ 0.618 pe poora expression = 1 ✓.

---

🛑 Ruk. Tick mat kar — option D (4) pe haath ja raha ho to dekh.

Coefficient 1 + 2 + 1 = 4 dekh ke koi har cos wala pad 1 maan leta hai, yaani cos x = 1. Maan ke dekh: cos x = 1 → sin x = 0 → shart 0 + 0 = 0, jabki shart 1 maangti hai. Wo x yahan hai hi nahi → D gaya.

---

🤔 Ab tu poochega: "Agar pehle cos me hi square banaun to?"

Sahi pakda, wo bhi chalta: cos⁸x + 2cos⁶x + cos⁴x = (cos⁴x + cos²x)². Phir pul: cos⁴x = sin²x, cos²x = sin x → (sin²x + sin x)² = 1. Raasta alag dikhta hai, chaabi wahi — sin x = cos²x.

---

**🎯 Kamzori:** cos x = 0 ho to sin x = ±1 → shart 2 ya 0; cos x = ±1 ho to sin x = 0 → shart 0. Yaani 0 < cos²x < 1 → value 0 se badi aur 1 + 2 + 1 = 4 se chhoti → A (0), D (4) kate (~10 sec). Kab fail ✗: B (1) aur C (2) dono is had ke andar — hal karna hi padega.

---

**Jawab: (B) 1** ✅

✗ Agar beech ka 2 ki jagah 3 hota (cos⁸x + 3cos⁶x + cos⁴x) → 1-3-1 poora square nahi; value = 1 + cos⁶x = 1 + sin³x ≈ 1.236 aati, 1 nahi.

**Bas itna:** sin x = cos²x; har cos ghaat ko sin me badlo, 1-2-1 = (sin²x + sin x)² = 1² = 1.

KHATAM | CDS:2016_CDS_II:072
