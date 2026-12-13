CGL 2017 Tier 2 — dikhne me bhaari, andar se ek hi formula. Bas nishaan (sign) ka khel hai.

---

**Pehle sawaal todo — sabse zaroori baat: yahan "90" aur "π" dono hain.**

"90" ka matlab 90° hai, aur π ka matlab 180°. Yaani sawaal me do tarah ke angle chhupe hain:
- (90° − x) wale — ye seedha sin ko cos, cos ko sin bana dete hain.
- (180° − kuch) wale — ye naam nahi badalte, sirf nishaan badal sakte hain.

Sawaal asal me poochh raha hai: ye chaar tukde saaf karke kaunsa ek chhota roop bachta hai. Options me sirf x ya y ka akela ratio hai — matlab end me sab kat ke ek hi cheez bachegi.

---

**90° wale pehle hatao.**

> sin(90° − x) = cos x
> cos(90° − x) = sin x

Kyun pehle ye? Kyunki jab tak ye (90° − x) baithe hain, tu cos x, sin x ko pehchaan hi nahi payega jo baad me formula banayenge.

---

**Ab π wale.**

> cos[π − (x − y)] = −cos(x − y)

Kyun minus? π − θ doosre quadrant me jaata hai, wahan sirf sin plus rehta hai, cos minus. Naam (cos) wahi rehta hai kyunki 180° pe naam nahi badalta — naam sirf 90° aur 270° pe badalta hai.

> sin[π − (y − x)] = sin(y − x)

Yahan sin plus hi raha (doosre quadrant me sin plus).

---

**🛑 Ruk. Yahin sabse bada jaal hai.**

Ab tere paas ek term me (x − y) hai aur doosre me (y − x). Zyada log yahan aankh band karke dono ko same maan lete hain.

Ye same nahi hain. (y − x) = −(x − y). Aur:

> sin(−θ) = −sin θ   (minus bahar aata hai)
> cos(−θ) = cos θ   (minus gayab ho jaata hai)

To:

> sin(y − x) = −sin(x − y)

🤔 Ab tu poochega: "Sir, (y − x) ko (x − y) banane ki zaroorat hi kya thi? Waise hi chhod dete."

Sahi pakda. Kyun zaroori: agla kadam ek formula hai — cos A cos B + sin A sin B = cos(A − B). Ye tabhi lagega jab dono term me **ek hi angle B** ho. Ek me (x − y), doosre me (y − x) rehne diya to formula ka dhancha hi nahi banega, aur dono ko alag-alag kholna padega — chaar-chaar term, nishaan ki galti pakki.

---

**Ab sab jodo.**

Expression = cos x × [−cos(x − y)] + sin x × [−sin(x − y)]

= −cos x cos(x − y) − sin x sin(x − y)

Minus bahar nikalo:

= −[cos x cos(x − y) + sin x sin(x − y)]

Kyun minus bahar nikala? Bracket ke andar ab ekdum cos A cos B + sin A sin B ka roop dikh raha hai — minus andar rehta to ye pehchaan chhup jaati.

---

**Bracket = cos(A − B).**

> cos A cos B + sin A sin B = cos(A − B)

Yahan A = x, B = (x − y):

cos(x − (x − y)) = cos(x − x + y) = cos y

To poora expression:

> −cos y

---

**🛑 Ek aur tick-pal:** option (C) cos x aur (A) −cos y — dono "cos" wale hain. Jaldi me tu bracket ka minus bhool gaya to sirf cos y aata — wo to option me hai hi nahi, to wahan ruk ke minus yaad kar lena. Aur A − B karte waqt B = (x − y) poora ghatao: x − (x − y) = y. Bracket bhool ke x − x − y likha to −y aayega — cos(−y) = cos y hone se jawab bach jaata, par aadat galat ban jaati.

---

**🎯 Kamzori:** x = 0°, y = 0° daal do. sin 90° × cos 180° + cos 90° × sin 180° = 1 × (−1) + 0 = −1. Options: (A) −cos 0° = −1 ✓, (B) 0, (C) 1, (D) 0 — teen kat gaye, ~10 sec. Par x = y = 90° mat lena — wahan expression 0 aata hai aur (A), (C) dono 0 dete hain, faisla nahi hota.

---

**Jawab: (A) −cos y** ✅

✗ Agar sin[π − (y − x)] ko seedha +sin(x − y) likh diya (angle palta par minus bahar nahi nikala) → bracket me cos A cos B − sin A sin B ban jaata = cos(2x − y), jawab −cos(2x − y) — koi option nahi.

**Bas itna:** 90° wale naam badlo, π wale sirf nishaan; (y − x) ko (x − y) banate waqt sin ka minus bahar laao — bracket cos(A − B) ban ke cos y deta hai, aage minus.
KHATAM | CGL:2017_T2_2018-02-20_shift_unspecified#53
