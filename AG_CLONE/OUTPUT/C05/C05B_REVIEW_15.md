# C05B ki andhi doosri jaanch — 15 file (23 Dec 2026)

- **Chunav:** batch 041–094 ke `task.json` ki 648 file, sorted list, `random.seed(2312)`, `random.sample(list, 15)`.
- **Jaanch:** har sawaal `input.jsonl` se python (sympy/math) me dobara hal, chaaron option, aur file me likhi har value, angle, ✗ case aur 🎯 value.
- **✅** = jawab aur likhi baatein sahi. **❌** = koi likhi baat python se galat nikli. **⚠** = chhoti dheel, galti me nahi gini.
- Roman script, analogy nahi, `Jawab:` = key, aakhri line `KHATAM`: saari jaanchi hui file me theek. Koi explanation file nahi badli.

| # | file | batch, key | faisla |
|---|---|---|---|
| 1 | SSC_CHSL_2023_45_08_8cf1c5.md | 086, A | ❌ **Jawab (A) sahi, par line 27–29 ka daava galat:** "galat jodi… aage kuch nahi kat-ta". Python: sin A(sin A + cos A)/cos A + cos A(sin A + cos A)/sin A = (sin A + cos A)(sin²A + cos²A)/(sin A cos A) = sec A + cosec A. Yaani har bracket ko apne andar jodne wala raasta bhi chalta hai, bas (sin A + cos A) common lena hai; `input.jsonl` ka apna tareeka yahi hai. Yahi daava namune (TEACHER/SSC_CHSL_2023_21_25_109a70.md) me bhi hai. |
| 2 | CDS_2019_CDS_I_051_bfb7d7.md | 053, B | ✅ sahi: 0°–90° me tan x = 1 sirf x = 45° pe, value 1; 225°, √3/2 (30°, 60° pe) aur ✗ case (x = 60° → √3/2) bhi sahi. |
| 3 | SSC_CPO_2017_09_11_aa88b8.md | 056, D | ✅ sahi: x = 15°, y = 10° → tan 60° = √3. ⚠ Sawaal hi adhoora hai: x = 15°, y = 30° se tan 0° = 0, yaani option (A) bhi likhi shart poori karta hai; file line 32 me ye khud saaf likha hai. |
| 4 | NTPC_61d83cf49e533e92f1e543a1_2336e6.md | 056, A | ✅ sahi: 1° se 89° ke saare (x ≥ y) jode daale, sirf (60°, 30°) bacha; antar 30°, 50°, 70°, 10° aur ✗ case (75°, 15°) sahi. |
| 5 | CGL_2017_T1_2017_08_22_S1_14_3f5a0e.md | 049, C | ✅ sahi: P = 60°, cot 60° = 1/√3 = tan 30°; cot 30° = √3 kisi option me nahi, ✗ case sahi. |
| 6 | NTPC_68e149c8ae67f4682966f904_0da01a.md | 083, B | ✅ sahi: 17°, 31°, 52°, 71°, 133°, 200° pe value 1; 3-4-5 wali 🎯 aur ✗ case (30° pe 1/3) sahi. ⚠ Line 34 "koi bhi doosra angle le" me 90° chhoot gaya, wahan tan A, sec A bante hi nahi. |
| 7 | SSC_CHSL_2021_09_08_523302.md | 075, D | ✅ sahi: 2 tan 55° + cot 55° = (2 + Y²)/Y; Y = 1 pe option 2, 1, 1, 3; galat raasta aur ✗ case dono (2Y² + 1)/Y sahi. |
| 8 | CGL_2018_T1_2019_06_13_S3_13_72c57a.md | 060, D | ✅ sahi: options me sirf 15° chalta hai; 45°, 22.5°, 20° ke kaat aur ✗ case sahi. ⚠ Line 41 "koi doosra shak nahi bachta" thoda zyada hai: x = 75° bhi hal hai (tan 75° = cot 195° = 3.732), bas option me nahi. |
| 9 | SSC_CHSL_2025_43_14_5fa3b0.md | 052, A | ✅ sahi: √2; 225° pe −√2 option me nahi; 🎯 (1°–89° pe jod hamesha 1 se bada) sahi. ⚠ Line 29 "bina square ke jod 1 nahi hota" adhoora hai: 0° aur 90° pe jod 1 hi hai, jo file line 49 me khud likhti hai. |
| 10 | SSC_CHSL_2018_49_24_e36f75.md | 049, D | ✅ sahi: 1/2 + 1/3 = 5/6; A, B, C = 1.87, 2.28, 2.73 teeno 1.33 se bade; galat raasta aur ✗ case (3√3 + 2)/6 ≈ 1.20 sahi. |
