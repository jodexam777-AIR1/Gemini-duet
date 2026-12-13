**CGL 2018 Tier 2 — teen alag tukde, har tukda apna chhota khel. Jaal beech ke ek akele term me hai.**

---

**Sawaal ko teen hisson me tod.**

1. (tan 29° cot 61° − cosec²61°)
2. cot²54° − sec²36°
3. sin²1° + sin²3° + sin²5° + … + sin²89°

Kyun alag? Teeno ke angle alag hain aur teeno alag niyam se khulenge. Ek saath dekhega to ulajh jaayega.

Ek baat sab pe lagti hai: 29°, 61°, 54°, 36° — inme se kisi ki value table me nahi hai. To value daal ke kuch nahi hoga. Ek hi raasta hai: **jodi ka jod 90° dekh**, aur ek ratio ko doosre angle me badal.

---

**Pehla tukda: 29° + 61° = 90°.**

> cot 61° = tan 29°
> cosec 61° = sec 29°

Kyun badla? Identity sec²θ − tan²θ = 1 tabhi lagti hai jab tan aur sec ka angle ek ho. 29 aur 61 alag rahenge to kuch nahi kat-ta.

> tan 29° · tan 29° − sec²29° = tan²29° − sec²29° = −1

(sec² − tan² = 1 hai, to tan² − sec² = −1. Ulta hai, isliye minus.)

---

**Doosra tukda: 54° + 36° = 90°.**

> cot 54° = tan 36°
> cot²54° − sec²36° = tan²36° − sec²36° = −1

Bilkul pehle jaisa. Do tukde, dono −1.

---

**Teesra tukda: series. Pehle gin ki kitne term hain.**

Angle 1, 3, 5, …, 89 — har baar 2 badh raha hai.

> Term = (89 − 1)/2 + 1 = 45

Kyun gina? 45 odd hai. Jodi banaoge to ek term akela bachega. Bina gine ye pata hi nahi chalta, aur log us akele term ko galat gin dete hain.

**Ab jodi bana — aage wala aur peeche wala.**

> sin²1° + sin²89° = sin²1° + cos²1° = 1
> sin²3° + sin²87° = 1
> …
> sin²43° + sin²47° = 1

Kyun aage-peeche ki jodi? 1 + 89 = 90, 3 + 87 = 90 … har jodi complementary hai, to sin²89° = cos²1°, aur sin² + cos² = 1 lag jaata hai.

45 me se 44 term jodi me gaye → 22 jodi → 22.

Beech me bacha **45°** — iski jodi wo khud hai (45 + 45 = 90).

> sin²45° = (1/√2)² = ½

> Series = 22 + ½ = 22½

---

🛑 Ruk. Ab tera haath C (22½) pe jaa raha hai. Tick mat kar.
Ye 22½ sirf teesra tukda hai. Pehle do tukde ke −1, −1 abhi jode hi nahi. Option C examiner ne isi adhoore hal ke liye rakha hai.

**Teeno jod:**

> −1 + (−1) + 22½ = 20½

🤔 Ab tu poochega: "Option A (21) kahan se aaya?"
Sahi pakda — wo us bachche ka jawab hai jisne beech ke sin²45° ko bhi baaki jodiyon ki tarah 1 gin liya: series 23 → 23 − 2 = 21. Isliye akele term ko alag nikaalna zaroori tha.

Python se bhi jaancha: series = 22.5, kul = 20.5 ✓

---

**🎯 Kamzori:** series me 45° aata hai aur wo akela ½ deta hai; baaki jodi aur dono bracket poore number dete hain → jawab me ½ zaroor hoga → A (21), B (22) kate (~10 sec). C aur D dono me ½ hai, unke beech chunne ke liye jodi ginni hi padegi.

**Jawab: (D) 20½** ✅

✗ Agar series 1°, 2°, 3°, …, 89° hoti (har angle) → 89 term, 44 jodi + sin²45° = 44½, phir kul 42½ — 20½ galat. Term ginti badli to jawab badla.

**Bas itna:** har jodi ka jod 90° dekh ke ek angle me laao (dono bracket −1), series ke term gino, jodi = 1, beech ka sin²45° = ½ — phir teeno jodo: 20½.
KHATAM | CGL:2018_T2_2019-09-12_shift_unspecified#42
