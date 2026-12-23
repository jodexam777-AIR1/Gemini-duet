# C05B doubts — batch 094 se 032 (22-23 Dec 2026)

Har file ka jawab batch ki key se hi diya hai. Neeche input ki gadbad ki poori list hai, batch ke number ke saath.

## Sabse zaroori (Nitesh ke dekhne layak)

- **Key X (2 sawaal):** 083 CGL26:28_Oct_S3_Q5256 aur 084 CGL26:28_Oct_S3_Q5257. Jaisa chhapa hai, koi option nahi milta; lagta hai √ chhoot gaya (pakka nahi). File me "Jawab: (X)" likha hai.
- **Chhapa sawaal key se nahi milta, √ ya square chhoota maan ke key tak pahuncha (pakka nahi):** 083 CGL26:08_Oct_S1_Q1464, 084 CGL26:13_Oct_S1_Q2663, 087 CGL26:22_Oct_S3_Q4054 aur CGL26:05_Oct_S2_Q653, 079 CGL26:24_Oct_S1_Q4468, 056 CGL26:24_Oct_S1_Q4470, 053 CGL26:01_Oct_S1_Q269, 045 CGL26:10_Oct_S1_Q2063, 034 CGL26:14_Oct_S2_Q3062, CGL26:08_Oct_S1_Q1465, CGL26:07_Oct_S2_Q1262.
- **Shart adhoori, doosra option bhi hisaab se sahi ban jaata hai (key wala acute / x > y maan ke diya):** 063 SSC:SELECTION_2023_06#16 (C bhi), 059 CGL:2018_T1_2019-06-12_S3#16 (C bhi), 056 SSC:CPO_2017_09#11 (A bhi), 055 SSC:CPO_2024_06#30 (D bhi) aur SSC:CHSL_2023_24#19 (C bhi), 054 CGL:2023_T1_2023-07-14_S1#09 (C bhi), 066 SSC:CHSL_2023_60#12 (θ = 150° pe D).
- **Di hui value galat:** 076 NTPC:61e028392ac0de46773f32a7 — cot 35° = 2 − √3 likha hai, asal me ye cot 75° hai. Di hui value se key A milti hai.
- **Options me number ki jagah sirf akshar (sawaal ke text wali list se milaya):** 087 NTPC:6009570ec143c9bdb88e8c1c, 080 NTPC:5ec4ce2ef60d5d7bd0c07955, 073 NTPC:5ea92414f60d5d08024179ec aur NTPC:600a80514f0b7fa644ab60c4, 054 NTPC:600aa190fc62e8ca71f9ce71, 044 NTPC:5fd468aa6f2ba6393d2b52c0, 042 NTPC:5ec2b3bff60d5d641ec62007, 032 NTPC:5fd4e1da9ab5ec5114dacfcf.

## Poori list (batch | sawaal | kya gadbad, kaise sambhala)

- 094 | SSC:SELECTION_2019_03#12: input kamzori ki had adhoori thi ("45° tak minus ho hi nahi sakta") — asli shart sin²x > 2 cos²x yaani tan²x > 2, x ≈ 54.7° se upar (python se jaancha); file me "lagbhag 55°" likha. Key (B) hisaab se milti hai.

- 093 | NTPC:6272ab5c10e396140a0e8f06: shart "0° ≤ A ≤ 90°" me 0° aur 90° bhi shaamil hain, jabki 0° pe cot A aur 90° pe tan A bante hi nahi (chhoti asambhav shart). File me ek line se saaf kiya ki hisaab 0° aur 90° ke beech chalta hai; key (A) pe koi asar nahi.

- 093 | CGL:2019_T2_2020-11-18_shift_unspecified#72: input kamzori ke "Kab fail ✗" me ek jaal (9 pe 2 ghatana bhoolna → D) mila hua tha, jo method ka fail nahi hai. Wo jaal 🛑 me daala; "Kab fail ✗" me sirf 0°/90° pe cosec/sec undefined rakha.

- 093 | SSC:SELECTION_2026_03#14: input kamzori ka "Kab fail ✗" (A wali expression options) is sawaal pe laagu nahi tha (options sirf number). Uski jagah jaancha hua fail likha: 0°/90° pe cosec, cot ya sec, tan undefined.

- 091 | SSC:CHSL_2025_46#07: option A me typo "coscec^{2}x" (asal me cosec²x) — jawab pe asar nahi; file me ek line likhi ki wo cosec²x hi hai. Key (B) hisaab se mili.

- 091 | SSC:CPO_2023_01#39: input kamzori ki "Kab fail" line adhoori/kalpanik thi ("jab do option 45° pe ek hi value dein") — asli fail case θ = 0° (sawaal 0, B aur C dono 0) python se jaancha aur wahi likha.

- 091 | SSC:CHSL_2025_46#07: input kamzori ka fail case bhi kalpanik tha (option me 1 ya cos²x hota) — asli fail x = 90° (neeche 0, expression bana hi nahi) likha.

- 089 | CGL:2018_T1_2019-06-06_S1#09: sawaal me θ ki range (0° < θ < 90°) di hi nahi; √ ka asli jawab |sin θ|/cos²θ hai — acute maan ke key B (sin θ sec²θ) mili, file ke ek 🤔 me samjhaya (θ = 300° pe value +2√3, B = −2√3).

- 089 | CGL:2020_T1_2021-08-17_S1#03: typo — √ ka bracket galat jagah band hua hai (√(sec²θ + cosec²θ) ke baad ")" khul ke band); matlab saaf hai, hisaab key C se mila, file me alag se nahi likha.

- 089 | NTPC:68e540b5bacdad761d6bb9af: garbled option — B, D me β ki jagah "ẞ" chhapa hai; β maan ke likha (tan β, sec β), file me 1 line note; key C mili.

- 089 | NTPC:687f856e39c971e66ebbe49b: typo — neeche ka shuru wala "(" chhoota hai; (1 + cot²A) × sec A maana (bina bracket wale padhne se value key se nahi milti), file me 1 line note; key C mili.

- 089 | SSC:CPO_2017_06#27: typo — shuru ka "[" band nahi hua; hisaab pe asar nahi, file me 1 line note; key A mili.

- 088 | SSC:CPO_2017_14#25: typo — sawaal me "Coses²A" chhapa hai, use cosec²A maana (file me 1 line likha); hisaab key C se milta hai.

- 088 | SSC:CPO_2017_02#36: garbled option — A, D me "cos2 θ", "sec2 θ" (ghaat ka nishaan gayab), cos²θ / sec²θ maana; cos 2θ / sec 2θ padhne par bhi jawab C hi, file me 1 line likha; key C se milta hai.

- 088 | NTPC:68e0b05e360c924734698873: typo — option C me "cosecc", use cosec maana (file me 1 line likha); key C se milta hai.

- 087 | NTPC:6009570ec143c9bdb88e8c1c: garbled option — o field me sirf akshar (A, C, B, D) chhape hain; sawaal ke text wali list (A = −cos θ, B = 1, C = −sec θ, D = cosec θ) asli maani, hisaab key (A) se milta hai; file me 1 line "Input ki gadbad" likhi.

- 087 | CGL26:22_Oct_S3_Q4054: typo — square ke nishaan khiske ("(1 + tan θ) ×^2 cos θ^2"); (1 + tan²θ) × cos²θ padha → 1 = key (A); seedha (1 + tan θ)² cos²θ padhne pe 1 + 2 sin θ cos θ aata, kisi option me nahi; file me "Input ki gadbad (pakka nahi)" likha.

- 087 | CGL26:05_Oct_S2_Q653: typo — square ke nishaan khiske ("(1 −cos θ)(1 +^2 tan θ)^2", option C "sin θ ⋅^2 sec^2 θ"); (1 − cos²θ)(1 + tan²θ) = sin²θ · sec²θ padha → key (C); file me "Input ki gadbad (pakka nahi)" likha.

- 086 | NTPC:68de61efab4ceb9a243a5481: options B, C ka degree nishaan toota format me tha (tan 23 ke saath LaTeX ka circ) — tan 23°, sin 23° padha; input me kamzori khaali thi, khud ki (23° ko θ maan ke 30° daalo, 45° pe A-B tie) python se jaanch ke likhi; key A hisaab se mila.

- 085 | SSC:CHSL_2023_02#14: kamzori-1 me "acute angle" maana gaya jabki sawaal me koi range nahi (non-acute, jaise A = 120° pe value 3 > 1) — file me shart saaf likhi: identity har A pe sach hai, isliye kisi acute A pe jaanchna kaafi; key C hi.

- 084 | CGL26:28_Oct_S3_Q5257: key X; chhapa roop (1 − cos θ)/(1 + cos θ) + cot θ θ = 60° pe ≈ 0.911, chaaron option (1.155, 0.5, 2, 1.732) se nahi milta (python se jaancha) → "Jawab: (X)" likha; sambhavit asli roop √((1 − cos θ)/(1 + cos θ)) + cot θ = cosec θ (A) "pakka nahi" ke saath diya.

- 084 | CGL26:13_Oct_S1_Q2663: chhape text me √ gira hua (bina √ value 2/(1 − cos θ), 60° pe 4, koi option nahi); key A ke liye 1 + √((tan θ + sin θ)/(tan θ − sin θ)) maana, file me "Input ki gadbad … (pakka nahi)" likha.

- 084 | SSC:CHSL_2019_22#18: sawaal me pehle "a" likha, phir "α" poocha (typo) — dono ek hi maan ke hal kiya, file me 1 line likhi.

- 083 | NTPC:68e149c8ae67f4682966f904: tareeka galat-sa ("1 likhte to atak jaate") — 1 likh ke namune wala raasta (upar ka 1 todna) bhi chalta hai; file me sahi roop likha: 1 likhne pe seedha kuch nahi kat-ta, kisi ek 1 ko todna padta hai, aur sawaal ne neeche wala tod ke diya hai.

- 083 | CGL:2022_T1_2022-12-05_S4#06: option A me typo "coescA" (cosec A) — hal pe asar nahi, file me cosec A − cot A maana.

- 083 | NTPC:68f0a0e9f771a7c44a0d5402: garbled option B "cos A + cot" (cot ke aage A chhoota) — cos A + cot A maan ke bhi galat (60° pe ≈ 1.08), jawab D pe asar nahi; file me "Input ki gadbad (pakka nahi)" line.

- 083 | CGL:2023_T1_2023-07-25_S3#03: garbled option B "cosec θ cot θ" (beech ka chinh chhoota) — jaisa chhapa (guna) 60° pe 2/3, + wala roop C me alag hai, jawab C pe asar nahi; file me "pakka nahi" ke saath likha.

- 083 | CGL26:08_Oct_S1_Q1464: key vs hisaab — chhapa roop (bina √) θ = 30° pe 3 − 1/√3 ≈ 2.42, kisi option se nahi milta; √ chhoota maan ke (pakka nahi) hal → sec θ = key C; file me "Input ki gadbad" line.

- 083 | CGL26:28_Oct_S3_Q5256: key X — chhapa (1 + sin A)/(1 − sin A) (bina √) = (sec A + tan A)², A = 30° pe 3, options 1.37 / 2.23 / 1.44 / 1.73, koi nahi; "Jawab: (X)" rakha, sambhavit asli roop √ wala → D (pakka nahi) likha.

- 082 | SSC:CHSL_2021_05#09: sawaal ki shart me typo "{o^o} < θ" (0° ki jagah chhota o) — matlab 0° < θ < 90° hi hai, hal aur jawab A pe asar nahi; file me nahi chheda.

- 081 | CGL:2017_T1_2017-08-16_S1#20: options me superscript chhoota hai ("2 sin2 θ", "2(1 + tan2 θ)", "sin2 θ") — inhe sin²θ, tan²θ maan ke chala; key (C) 2 cosec²θ hisaab se milti hai.

- 080 | NTPC:5ec4ce2ef60d5d7bd0c07955: garbled options — o me sirf akshar hain (A→"A" tan θ, B→"D" 2/cos θ, C→"B" cot θ, D→"C" 2/sin θ), asli roop sawaal ke andar; hisaab 2/sin θ = option (D) = key D, milaan file me saaf likha, koi gadbad nahi bachi.

- 080 | NTPC:69d4d66014d0b403c6d3be22 aur SSC:CHSL_2023_55#07: namuna LCM se hai, input tareeka "pehli bhinn palto" se; maine tareeka wala raasta liya aur ek line me likha ki LCM bhi wahi jawab deta hai (key se mila, gadbad nahi — sirf tareeka ka farak).

- 079 | CGL:2017_T1_2017-08-16_S3#20: typo — sawaal me ° chhapa nahi (cos 39, sin 51); degree maan ke hal kiya (key A = 1/2 isi se milti hai), file me 1 line likhi.

- 079 | CGL26:24_Oct_S1_Q4468: garbled sawaal — ² galat jagah chhapa ("25 tan θ +^2 16 cosec θ −^2 16 cot θ^2"); 25 sec²θ − 25 tan²θ + 16 cosec²θ − 16 cot²θ padha (tareeka jaisa), hisaab 41 = key A; file me "Input ki gadbad ... (pakka nahi)" line.

- 078 | CGL:2019_T1_2020-03-09_S2#04: sawaal me degree ka nishaan "^0" (sin 22^0) jaisa chhapa hai — degree maan ke hal kiya, hisaab key (B) 0 se milta hai; asli gadbad nahi.

- 077 | NTPC:6280ef4b26ef246f3b8b1919: option A ka text toota LaTeX me chhapa hai ("\(\)- \( \frac{1}{2}\)") — use −1/2 padha; hisaab (1/2 − 1 = −1/2) key A se milta hai, file me ek line likhi ki option A ka text toota hai par wo −1/2 hai.

- 077 | SSC:CPO_2019_01#30: sawaal namune (CGL:2018_T1_2019-06-13_S3#14) se hubahu same hai, sirf options ka kram alag — file me yahi saaf likha, jawab key A (2) se milta hai.

- 076 | CGL:2024_T2_2025-01-20_shift_unspecified#06: typo — sawaal me bada P (cos 27° = P/q), options me chhota p; dono ek hi maan ke hal kiya, key B milti hai, file me 1 line likha.

- 076 | SSC:CPO_2017_13#35: option D me bracket chhoota (a^2/b√(b^2 − a^2)); matlab a²/(b√(b² − a²)) liya, key D milti hai, file me 1 line likha.

- 076 | NTPC:61e028392ac0de46773f32a7: asambhav shart — cot 35° = 2 − √3 asal me galat (asli ≈ 1.428; 2 − √3 = cot 75°); di hui value se hi key A (14) milti hai, asli value se ≈ 2.53 (koi option nahi); file me 🤔 me samjhaya.

- 075 | SSC:CPO_2020_05#44: sawaal me ° nishaan chhoota (57, 33, 90, 66, 24) — degree maan ke hal kiya, file me 1 line likhi; key D (−8) hisaab se milta hai.

- 075 | NTPC:616e5fb4842db5177c038d25: bracket "6(sec²59° − cot²31°]" ( se khula ] se band — chhapai ki chook, ek hi bracket maana (file me 1 line); key A (2) milta hai.

- 075 | NTPC:628525f1da0c773d5c59644c: option A ka LaTeX garbled (bracket galat jagah: (p)/({√{1 − {p²)}}) — matlab p/√(1 − p²) maana; key A isi se milta hai.

- 074 | SSC:CHSL_2019_04#14: clone ke saare number namune (CGL:2018_T2_2019-09-11#27) se hubahu same hain, sirf options alag (2 ab A me; 1/2 ki jagah 1 aur 12) — pehli line me "number wahi, sirf options badle" likha, key A = 2 hisaab se mila.

- 074 | SSC:CHSL_2023_76#03: sawaal me ° nahi likha (namune jaisa) — 50, 40 ko degree maana, file me 1 line likhi; key C = 0 mila.

- 074 | CGL:2019_T1_2020-03-04_S3#04: sawaal ke LaTeX me "27^0" hai (degree ki jagah 0) — 27° maana; key B = 4/3 mila.

- 073 | SSC:CHSL_2023_45#12: option A "1235" ajeeb chhapa lagta hai (shayad garbled option); jawab (D) 0 pe koi asar nahi, file me nahi chheda.

- 073 | NTPC:5ea92414f60d5d08024179ec: garbled option — option-list me sirf letter (A→C, B→D, C→A, D→B); sawaal ke text me "A. 0", aur list me (C) ke aage A → key (C) = 0 maana; file me "Input ki gadbad ... (pakka nahi)" line likhi.

- 073 | NTPC:600a80514f0b7fa644ab60c4: garbled option — option-list me sirf letter (A→B, B→D, C→C, D→A); sawaal ke text me "A. 0", aur list me (D) ke aage A → key (D) = 0 maana; file me "Input ki gadbad ... (pakka nahi)" line likhi.

- 072 | SSC:CHSL_2019_22#12: garbled option — A "13" aur B "3 - 1" me √ chhoota lagta hai (shayad √3 aur √3 − 1; D "3" bhi shayad √3), pakka nahi; key C (1) hisaab se milti hai, file me 1 line "Input ki gadbad" likh ke chhoda, hal pe farak nahi.

- 071 | SSC:CHSL_2022_07#13: garbled option — A me "0°" likha hai (guna ek saaf number hai, degree nahi lagti); jawab pe asar nahi, file me 1 line me bataya ki ye 0 maan ke bhi bahar hai (har tan positive).

- 071 | NTPC:6014072411aa39e36b6bc313: typo — angle ke saath ° ka nishan nahi (tan24.tan48…); degree maana, kyunki radian me guna ≈ −0.156 aata hai jo kisi option me nahi; file me 🤔 se samjhaya.

- 071 | CGL:2020_T1_2021-08-20_S1#10: kamzori galat likhi — "D (−1) kata, 1 kata" garbled hai; asal me sirf 1 option (D) katta hai, theek karke likha.

- 071 | CGL:2022_T1_2022-12-02_S3#05: tareeka adhoora — "15°, 75° ki value table me nahi" likha, par cot 15° = 2 + √3, cot 75° = 2 − √3 jaani-maani hain; file me isse saboot banaya ((2 + √3)(2 − √3) = 1), asli atkaav 25°–65° bataya.

- 070 | CGL26:14_Oct_S2_Q3068: typo — sawaal ke text me "cos 10^2^∘" (² aur ° khiske hue); cos²10° … cos²80° padha, file me 1 line me bataya; hisaab key (B) 4 se milta hai.

- 070 | SSC:CHSL_2023_51#25: typo — angle ke saath ° chhapa nahi; degree maana (radian me jod ≈ 4.32, kisi option me nahi), file me 1 line me bataya; key (B) 4 se milta hai.

- 070 | SSC:SELECTION_2022_21#10: garbled LaTeX — "cose{c^2}", "co{t^2}", "se{c^2}", "si{n^2}" ko cosec², cot², sec², sin² padha; file me cosec² wala 1 line me bataya; key (D) −4/41 se milta hai.

- 069 | CGL26:10_Oct_S1_Q2071: sawaal ka text garbled ("sin 25^2^∘ + sin 65^2^∘") — sin²25° + sin²65° padha (seedha padhne pe sin 625° + sin 4225° ≈ −1.99, koi option nahi); key D se mila, file me 1 line me bataya.

- 069 | SSC:CHSL_2023_03#14, NTPC:61df1cca2a7c0180401dff71: sawaal me degree ka nishaan nahi chhapa — degree maan ke hal kiya (21 + 69 = 90, 31 + 59 = 90), key se mila, file me 1 line likhi.

- 067 | CGL26:22_Oct_S1_Q3870: kamzori ka "Kab fail" misaal (40°, 50°) galat tha — cosec 41° − sec 49° pe bhi approximation (45° le ke) 0 hi deta hai; uski jagah apna jaancha hua misaal likha (cosec 31° − sec 61°: approx 0, asli ≈ −0.12).

- 067 | NTPC:66323dac2347bd81f0535f03: gadbad nahi — sawaal namune (CGL 2023 Q17) se hubahu same hai, sirf options ka kram alag (2 yahan C pe); file me yahi likha.

- 066 | SSC:CPO_2017_08#25: garbled option — C "1√2" chhapa hai (shayad 1/√2); key B pe asar nahi, file me "Input ki gadbad ... (pakka nahi)" likha. Saath me: θ = 45° bhi shart poori karta (tan 45° × tan 225° = 1, sin 2θ = 1, option me nahi) — "θ aur 5θ dono acute (SSC standard)" maan ke 15° liya, 🛑 me samjhaya.

- 066 | CDS:2023_CDS_II:027: kamzori ka "Kab fail" galat tha (do option 90°/270°/450° wale hon to option-daalo fail nahi hota, dono sahi hote) — badal ke "jab option se table ke angle na banein (B ke 24°, 48°)" likha.

- 066 | SSC:CHSL_2023_60#12: range nahi di; key C sirf "θ acute" maan ke (θ = 150° bhi tan × tan = 1 deta, tab cot 750° = √3 = option D) — file me "θ acute maano (SSC standard)" likha, θ = 150° wala case file me nahi daala.

- 066 | CGL:2016_T2_2016-11-30_shift_unspecified#87: x + y < 90° shart akele doosra hal nahi kaatti (x = 70°, y = 5° → sin 120° = cos 30°, x + y = 75°) — key C "2x − 20°, 2y + 20° acute (SSC standard)" maan ke; file me yahi maanyata likhi.

- 066 | NTPC:61fd74f1e216c6dacda30ab8: range nahi di; θ = 50° bhi shart poori karta (tan 750° = +1/√3, option me nahi) — "3θ, 6θ acute" maan ke 10°.

- 065 | SSC:SELECTION_2024_11#23: asambhav/adhoori shart — sawaal me "acute" likha hi nahi (namune me tha); acute ke bina x + y pakka nahi (x = 34°, y = 0° bhi chalta: sin 130° = cos 40°, python se jaancha). SSC chalan se acute maan ke key (A) 18° tak pahunche, file ke 🤔 me saaf likha.

- 065 | SSC:CHSL_2025_36#02: tareeka ka check galat — x = 20°, y = 25° se angle 90° aur 0° bante (acute nahi); file me x = 10, y = 35 (70° aur 20°) liya.

- 065 | SSC:CPO_2017_01#06, SSC:CPO_2017_05#17, SSC:CHSL_2023_62#11: "acute" shart likhi nahi; SSC chalan se acute maana, key se hi jawab mila (file me alag se nahi chheda).

- 065 | NTPC:6a423d229202ccab3af2fdab: acute shart nahi, par har hal me tan 9A = 1 → jawab 2 hi (python se −720° se 720° tak jaancha); file ke 🤔 me likha. Gadbad nahi.

- 064 | SSC:CHSL_2025_43#21: sawaal ke text me LaTeX ke toote tukde (tan, cot ke beech faltu nishaan) — shart seedhi tan A = cot B maani, key A se milti hai; file me 1 line likhi ki text me faltu nishaan hain.

- 064 | CGL:2020_T1_2021-08-20_S2#20: "Sec 5θ/2" do tarah padha ja sakta hai — sec(5θ/2) = sec 30° padhne pe hi key C (√3/3) milti hai; (sec 5θ)/2 padhne pe (3 − √3)/2 aata jo kisi option me nahi (python se jaancha) — file me saaf likha.

- 064 | CGL:2020_T1_2021-08-20_S2#20: input kamzori me "θ < 18° → 5θ < 90° → cot 5θ positive" me θ > 0 wala kadam chhoota tha (shart sirf −27° < θ < 18° deti hai) — file me joda: sin θ = cos(acute) positive → θ > 0.

- 063 | SSC:SELECTION_2023_06#16: key vs hisaab (do jawab) — had 0° < θ < 10° me θ = 9° bhi sach hai (15θ = 135°, tan 135° = cot 135° = −1), yaani option C bhi ganit se chalta; key A (3°) acute wale niyam se likha, file me 🤔 + "Sawaal ki gadbad ... (pakka nahi)" saaf likha.

- 063 | CGL26:12_Oct_S1_Q2370: garbled text — sawaal me "24: ^∘" aur options me "^∘" (degree ka toota nishaan); matlab saaf (θ + 24°), file me 1 line me bataya, hisaab par asar nahi.

- 063 | SSC:CHSL_2019_07#21: kamzori thodi dheeli — "90° se bada hua to cot negative" sirf 90°–180° tak sach; options ke liye sahi (105°, 120°, 132°), file me "90° aur 180° ke beech" likh ke theek kiya.

- 062 | CGL:2025_T1_2025-10-14_S1#24: sawaal ke text me LaTeX bacha hai (\( \sin(2x + 15^\circ) ... \)) — sirf likhawat ki gadbad, hisaab key (D) 26.67° se milta hai; explanation me Unicode me likha.

- 062 | CGL26:07_Oct_S2_Q1271: sawaal me degree ka nishaan garbled ("15: ^∘"), options me "90^∘" jaisa likha — matlab sin(θ + 15°) = cos(θ − 15°) maana, hisaab key (D) 45° se milta hai.

- 062 | CGL26:28_Oct_S3_Q5267: wahi garbled degree ("30: ^∘", options "^∘") — matlab sin(θ + 30°) = cos(θ − 18°) maana, hisaab key (C) 39° se milta hai.

- 061 | SSC:CPO_2019_12#17: asambhav/adhoori shart — 0 ≤ θ ≤ 90° se akela hal nahi banta, θ = 64° bhi equation satisfy karta hai (jod 450°); options me sirf 4° hai, isliye key (D) se mila; file me ye baat saaf likhi.

- 061 | NTPC:6874b82607073c8c4a5e0776: adhoori shart — "A acute" se ek hi hal nahi: A = 12° (farak 90° wala raasta) aur A = 82° (jod 450°) bhi chalte; options me sirf 22° hai, key (C) se mila; file me 12° wali baat likhi, 82° chhoda.

- 061 | SSC:CHSL_2025_46#14: tareeka-kamzori dheemi — input ki table-value kamzori (~15 sec) seedhe hal se dheemi thi; uski jagah option daal ke sirf jod-90 jaanch (~8 sec) likhi, Kab fail ✗ ke saath.

- 061 | SSC:CHSL_2025_50#19: typo — sawaal me "tan{x + 10°)" bracket galat chhapa hai; matlab tan(x + 10°) saaf hai, file me 1 line me bataya, hisaab par koi asar nahi.

- 060 | SSC:SELECTION_2019_11#17: tareeka me "(dono acute)" aur kamzori-1 me "4x acute hona chahiye" likha hai, par sawaal me acute nahi likha; kamzori ko sign ke aadhar pe likha (x = 29°, 23° pe sec minus, cosec plus), kamzori-2 (option daal ke jod 90°) chhodi.

- 060 | CGL:2018_T1_2019-06-13_S2#01: tareeka me "(dono acute)" likha hai, sawaal me nahi; yahan dono angle (42°, 48°) waise bhi acute aate hain, jawab A pe asar nahi.

- 060 | SSC:CHSL_2025_24#19: q text me LaTeX "\(\theta\)" baitha hai (formatting gadbad); explanation me Unicode θ likha, jawab A pe asar nahi.

- 060 | CGL:2018_T1_2019-06-13_S1#19: sawaal me acute shart nahi, isliye θ = 27.5° bhi equation ka hal hai (sin 82.5° = cos 7.5°), par wo option me nahi; file me ise nahi chheda, jawab C pe asar nahi.

- 059 | CGL26:01_Oct_S2_Q372: garbled degree ("30: ^∘", options "30^∘") — 30° padha; hisaab key A (30°) se mila, file me alag se nahi likha.

- 059 | CGL26:05_Oct_S1_Q556: options me "^∘" format — 70°, 7°, 130°, 30° padha; key D (30°) mili.

- 059 | SSC:SELECTION_2022_30#24: "where 3θ is an angle" — lagta hai "acute" shabd chhoot gaya (typo, pakka nahi); acute maan ke hal, file me 1 line likha; options me sirf 28° fit (26°, 27°, 29° daal ke jaanche).

- 059 | CGL:2018_T1_2019-06-12_S3#16: asambhav/adhoori shart — acute likha nahi, isliye option C (25°) bhi equation satisfy karta hai (cosec 100° = sec 10° ≈ 1.0154, python se jaancha); key D (15°) dono angle acute maan ke, file me 🤔 se samjhaya.

- 059 | SSC:CPO_2019_01#43, SSC:CPO_2019_02#31, SSC:CPO_2019_04#30, CGL:2018_T1_2019-06-12_S2#18: acute shart likhi nahi — dono angle acute maan ke hal; baaki teeno option daal ke jaanche, sirf key wala fit (koi gadbad nahi, sirf note).

- 057 | NTPC:6278fe751b6a052700f1ec8d: garbled option — A input me √(2 − 1) chhapa (= 1), shayad √2 − 1 tha; dono roop me key (B) 1/(√3 − 1) se mel nahi, file me 1 line "Input ki gadbad ... (pakka nahi)" likhi, faisla nahi badla.

- 057 | CGL26:16_Oct_S2_Q3671: garbled option — D "cot A^2" chhapa; cot²A samjha (cot(A²) bhi A pe tika, dono me galat), file me 1 line likhi; key (C) 1 se hisaab milta hai.

- 057 | SSC:CHSL_2021_15#17: typo/dhundhla — "4cos2θ" cos 2θ hai ya cos²θ; key (A) = 3 sirf cos 2θ se aata hai (cos²θ se 4 = option B), isliye cos 2θ liya aur 🛑 me dono ka farak samjhaya.

- 057 | SSC:SELECTION_2025_05#13: chhupi shart — sawaal me "A acute" likha hi nahi (tan A = −4/3 bhi ho sakta); options me sirf 4/3 hai, isliye + liya aur batch ka akela 🤔 isi pe likha.

- 056 | CGL26:24_Oct_S1_Q4470: garbled sawaal — pehle bhinn ke neeche "cos(90° −" ke baad θ aur band bracket chhoota; cos(90° − θ) padh ke key C (2) tak pahuncha, file me "Input ki gadbad ... (pakka nahi)" likha.

- 056 | SSC:CPO_2017_09#11: shart adhoori — sirf x, y acute diye, bracket nahi; doosra hal 2x + 3y = 120°, 4x − 3y = −30° (x = 15°, y = 30°) bhi chalta hai aur tan 0° = 0 (option A) deta hai; key D table wale (0°–90°) bracket angle se, file me 🤔 me saaf likha.

- 056 | SSC:CHSL_2019_22#02: α ≥ β shart nahi di; α − β = −60° se (15°, 75°) bhi banta hai par option me nahi, isliye D hi; file me 🤔 me likha.

- 056 | SSC:CPO_2019_03#39: koi range shart nahi; A + B = 120° lene pe 2A + 3B = 285° (option me nahi); table wala angle lekar key B, file me ek line me likha.

- 055 | SSC:CPO_2024_06#30: adhoori shart — sawaal me "x ≥ y" / acute nahi; x − y = −30° lene par y = 60° (option D) bhi dono shart poori karta hai. SSC ki aam maanyata (x − y = +30°, x bada) se key B (30°) tak pahunche; file ke ek 🤔 me ye saaf likha.

- 055 | SSC:CHSL_2023_24#19: adhoori shart — "x ≥ y" nahi, isliye C (x = 7.5, y = 37.5) bhi hisaab se fit (cos(−30°) = √3/2); maanyata x − y = +30° se key B. Options me degree ka nishaan nahi aur C me "X" capital — chhota typo, jawab pe asar nahi. File me 🛑 + 🤔 me samjhaya.

- 055 | NTPC:61f7a90c93dc775e2ef7bda5: shart me B positive nahi likha (A − B < 90° ke liye chahiye); chaaron option me B positive hai, file me "B positive ho (chaaron option me hai)" likh ke sambhala.

- 054 | NTPC:600aa190fc62e8ca71f9ce71: options ki list garbled hai (A→"C", B→"A", C→"D", D→"B"; sawaal ke text ki list ke akshar). Key D → text ka B → 75°, jo hisaab (45° + 30°) se milta hai; file me "Input ki gadbad … (pakka nahi)" likha, jawab "(D) 75°".

- 054 | CGL:2023_T1_2023-07-14_S1#09: chhupi shart — "a > b" sawaal me nahi likhi. cos(a − b) = 1/2 se a − b = −60° bhi chalta hai → a = 15°, b = 75° bhi dono equation nibhata hai, yaani option C (15°) bhi sahi ban sakta hai. Key A (a − b = +60° maan ke) li, aur 🤔 me saaf likha.

- 054 | CGL:2022_T2_2023-03-02_shift_unspecified#26: input kamzori ka "Kab fail" adhoora tha ("A + B = 60° se chhantna") — 45°-15° aur 50°-10° dono ka jod 60° hai, to chhantna antar (A − B = 30°) se padega; file me theek karke likha.

- 053 | CGL26:01_Oct_S1_Q269: garbled sawaal + option — text me "sec^2^2 θ" aur cosec bina square, option A toota ("3 (A) −\overline{2}"); tareeka ke hisaab se (cosec²θ + sec²θ)/(cosec²θ − sec²θ) maana → −2 = key D; jaisa chhapa (cosec θ + sec²θ)/(cosec θ − sec²θ) padhne pe ≈ −1.81 (koi option nahi); file me "Input ki gadbad ... (pakka nahi)" likha, 🎯 me A ko "toota chhapa" bataya.

- 053 | SSC:CHSL_2021_19#25: chhupi shart — acute likha nahi; 330° pe cosec θ = −2 se jawab −37/24 (koi option nahi), isliye θ = 30° maana (tareeka bhi yahi maanta hai); file ke ek 🤔 me samjhaya.

- 052 | CGL26:05_Oct_S3_Q769: garbled sawaal — "sin θ =^2" me square "=" ke baad khisak gaya; sin²θ maana (tareeka bhi yahi), file me "Input ki gadbad ... (pakka nahi)" likha; sin θ padho to bhi θ = 90° pe 1 hi, jawab B pe asar nahi.

- 052 | CGL26:27_Oct_S3_Q4970: garbled sawaal — "cosec θ^2" me power khiski; cosec²θ maana (θ ki value di hi nahi, to cosec(θ²) ka matlab nahi banta), file me "Input ki gadbad" likha; jawab 2 = key D.

- 052 | CGL26:16_Oct_S3_Q3767: garbled sawaal — "sin θ^2" me power khiski; sin²θ maana, file me "Input ki gadbad" likha; sin θ padho to bhi 0, jawab C pe asar nahi.

- 052 | SSC:CHSL_2025_41#12: option C "2/2" (= 1) shayad toota chhapa hai (pakka nahi ki asal me kya tha); file me ise 1 maan ke kaata (sin θ = 1 pe θ = 90°, jahan sec banta hi nahi); key A (√3/2) hisaab se milta hai.

- 052 | SSC:CHSL_2025_25#25: "cos2A" me space nahi — cos 2A maana (tareeka bhi yahi); cos²A padhne pe sin²A = 1/2 aata jo kisi option me nahi, file me ye saaf likha; key A milta hai.

- 052 | SSC:CHSL_2025_43#14: option B "−√5" shayad "−√2" ka toota roop ho (pakka nahi); jaisa chhapa hai wo asambhav hai (sin, cos dono ≥ −1 → jod ≥ −2 > −√5), isliye 225° wala −√2 option me nahi → θ = 45° liya; key A (√2) milta hai.

- 051 | SSC:CHSL_2018_47#24: typo — sawaal me "30^{o}" (degree ka garbled roop); 30° maana. Key (D) hisaab se milti hai.

- 051 | NTPC:627a1e3c49a4ff38d7475530: sawaal aur options me LaTeX ka bacha roop ("20\(\sqrt 3 \)"); 20√3 padha. Key (D) 40√3 hisaab se milti hai.

- 051 | CGL:2022_T1_2022-12-02_S3#06: options LaTeX roop me (\frac, \sqrt); 1, 1/√3, √3/2, 1/2 padhe. Key (D) hisaab se milti hai.

- 051 | CGL:2017_T1_2017-08-06_S1#14: input me kamzori khaali thi; range wali kamzori (2 cos F, 1 aur √3 ke beech → 3 option kate) khud python se jaanch ke jodi.

- 050 | SSC:CHSL_2018_18#24: typo — sawaal me "∠A = 45" ke saath ° chhoota hai; tribhuj me 45 radian (≈ 2578°) ho hi nahi sakta, to 45° maana aur file me 1 line me likha. Key (B) hisaab se milti hai.

- 050 | SSC:CHSL_2018_61#24: typo — sawaal me "60^{o}" (degree ka garbled roop); 60° maana. Key (B) hisaab se milti hai.

- 050 | SSC:CHSL_2018_01#24: input kamzori me "~15 sec" likha tha; teen option ka decimal hi dekhna hai, file me ~10 sec likha. Baaki kamzori sahi (python se jaancha), key (A) milti hai.

- 047 | CGL:2019_T1_2020-03-06_S2#06: garbled option — C me "√4/8" (= 1/4) chhapa hai, shayad √6/8 hai (sin 0° chhod ke baaki chaar ka guna √6/8 aata hai); key B (0) pe asar nahi; file me "Input ki gadbad ... (pakka nahi)" ek line me likha.

- 047 | CGL26:24_Oct_S3_Q4658: typo — sawaal me "tan 60^∘ ∘" (faltu ∘); hisaab pe asar nahi, file me ek line me bataya; key C (4/√3) hisaab se mila.

- 047 | CGL:2022_T1_2022-12-01_S1#06: option A aur D ek hi number hain (D rationalise karo to (3√2 + √6)/8 = A); asal PYQ ka roop, gadbad nahi — file me isi ko jaal ke roop me samjhaya; key C hisaab se mila.

- 047 | SSC:CPO_2019_02#29: input kamzori khaali tha — khud ki kamzori (upar 1, neeche √3/2 → value 1 se badi → B, D kate) python se jaanch ke likhi.

- 046 | SSC:SELECTION_2022_28#15: tareeka ka dava galat (kamzor) — "sec/cosec yaad se likhte to jawab me √3 ghus jaata"; yahan sab pad square hain to √3 aa hi nahi sakta (cosec²60° = 4/3). Ye line nahi chhapi; jaancha hua jaal (D = neeche ka kram ulta) likha.

- 046 | SSC:CHSL_2021_22#15: tareeka me "ek bhi ulti lagi to 19/17" adhoora — python se: 19/17 tabhi jab tan 60° aur cot 30° DONO palte; A (−12) = sec 60° na palatna, D (7/3) = sin 90° = 0. File me sahi raasta likha.

- 046 | CGL:2019_T1_2020-03-03_S3#15: kamzori ka "Kab fail" (jab do option bina √ ke hon) badal ke asli shart likhi — upar ek pad bina √ ka ho (tan 45° + tan 60°) to √3 nahi katta (python se jaancha).

- 045 | CGL26:10_Oct_S1_Q2063: typo / chhoota square — sawaal ke text me "4 sin 45°" pe square nahi dikhta; bina square ke value −(1 + √2)/3 ≈ −0.80 aati jo kisi option me nahi, isliye sin²45° maana (pakka nahi); key B (−2/3) hisaab se mila, aur minus wali kamzori dono soorat me B hi deti hai. File me "Input ki gadbad ... (pakka nahi)" ek line me likha. Power degree ke saath chipki hai (30^2^∘) — sirf format, asar nahi. Input kamzori khaali tha — khud ki kamzori (upar plus, neeche minus → sirf B minus) python se jaanch ke likhi.

- 045 | CGL26:06_Oct_S1_Q866: format typo — power degree ke saath chipki hai (cosec 30^2^∘, cos 45^4^∘); hisaab pe asar nahi, file me padhne ka tareeka ek line me bataya; key B (5/3) hisaab se mila.

- 044 | SSC:CHSL_2019_23#12: typo — aakhri pad "tan²30" me ° ka nishaan chhoota; 30° maana (baaki teeno pad degree me); key C (53/6) hisaab se mila, file me 1 line me bataya.

- 044 | NTPC:5fd468aa6f2ba6393d2b52c0: options me number nahi, sawaal ke andar wali list ke akshar chhape hain ((A) C, (B) A, (C) D, (D) B); hisaab 16 = list ka D = option (C), key C se mila; file me mapping box se samjhaya (gadbad nahi, asli roop).

- 044 | CGL26:28_Oct_S1_Q5066: garbled — sawaal me square ka 2 angle ke baad khisak ke chhapa (sin²30°, sin²60° maana); options garbled — B me "1 (B) 2/3", C khaali; 2/3 sirf B me, key B se mila; file me "Input ki gadbad ... (pakka nahi)" 1 line me likha.

- 044 | SSC:CHSL_2023_36#01: input me do kamzori thi; dono ko ek line me joda (root se A, C kate; "3 se bada" se D kata), python se jaancha.

- 042 | NTPC:5ec2b3bff60d5d641ec62007: garbled option — option list me value ki jagah akshar (A:"D", B:"B", C:"A", D:"C"); sawaal ke text wali list (A 1/2, B √3/2, C 3/2, D 0) se milaya: hisaab 3/2 = text ka C, jo option (D) pe baitha → key D se mila; file me "Input ki gadbad ... (pakka nahi)" line likhi.

- 042 | CGL26:10_Oct_S2_Q2162: typo — sawaal ke text me square toota chhapa ("cot 30^2^∘" jaisa); cot²30°, sin²60°, cosec²60°, tan²30° padha (angle pe square = 900° pe cot undefined), key D (10/3) isi se milti hai; file me 1 line samjhaya.

- 042 | SSC:CPO_2020_13#13: typo — sawaal me "fine" (find) aur "45^{o}"; hisaab pe koi asar nahi, key C (3) seedha mila.

- 041 | CGL:2017_T1_2017-08-21_S1#24: q me degree "45^{o}", "30^{o}" LaTeX roop me likha hai (typo/format) — matlab 45°, 30°; hisaab pe asar nahi, key (A) seedhi mili.

- 041 | CGL:2017_T1_2017-08-20_S2#14 aur CGL:2017_T1_2017-08-23_S3#08: "1/√3 Sec60°" / "1/3 Cosec 60°" do tarah padhe ja sakte hain (asambhav nahi, bas dhundhla) — gunak maan ke key (C)/(B) mili; 1/(… sec/cosec) wali padhai kisi option me nahi, ye file me jaanch ke dikhaya.

- 040 | CGL:2017_T1_2017-08-18_S2#25: sawaal me degree ka nishaan (°) chhapa nahi (typo) — 🤔 me radian maan ke jaancha (≈ −3.36, kisi option me nahi), isliye degree maana; key B se milta hai.

- 040 | CGL:2017_T1_2017-08-17_S3#06: option D "(3 + 2√2)/3√2" ka roop do tarah padha ja sakta hai — 3√2 poora neeche maan ke (value ≈ 1.374) key D se mila; file me padhne ka dhyan likha.

- 040 | CGL:2023_T1_2023-07-26_S1#17: kamzori me "1 kata" ka matlab saaf nahi tha (option "1" ya 1 option) — jaancha, sirf √2 wala D kat-ta hai; file me "sirf 1 option" likha.

- 039 | SSC:CHSL_2018_50#24: gadbad nahi, sirf padhne ka shak — "√2/3" ko √(2/3) bhi padh sakte hain (tab (√2 − 2)/√3, koi option nahi); options se (√2)/3 pakka kiya, key A se milta hai, file me 🤔 me samjhaya

- 038 | SSC:CHSL_2018_13#24: option D garbled ("(2√3 − √6)2√2", beech ka "/" chhoota lagta hai). Dono padhai (≈ 2.87 / ≈ 0.36) 1–2 ke bahar aur root wali, to key A (3/2) pe asar nahi; file me 1 line me bataya.

- 038 | SSC:CHSL_2018_23#24: sawaal me "cot60^{0}" chhapa (degree ka nishaan power 0 jaisa). cot 60° maana, key D (2/√3) se milta hai; file me isi pe 1 🤔 rakha (60⁰ = power 0 ka shak).

- 037 | NTPC:5eccb78df60d5d024b9c0df4: sawaal me "sin 60" ke saath ° nahi likha (chhota typo); options sab table ki value hain isliye degree maana, file me 1 line me likha (60 radian ka sin ≈ −0.30, koi option nahi). Key (D) se mel.

- 036 | SSC:CHSL_2025_17#02: option A "2566" garbled lagta hai (decimal chhoota, shayad 2.566); jawab (C) 1.155 pe asar nahi — file me kamzori line me "chhapai me shayad 2.566" likha, option ko bina-hisaab (jod 2 se kam) kaata.

- 034 | CGL26:14_Oct_S2_Q3062: typo — upar "13sin θ" me √ chhoota laga; hubahu lene pe 2 + 2√13 ≈ 9.21 (koi option nahi); √13 sin θ padh ke key B (4) tak pahuncha; 13 sin²θ padhne pe A (6) bhi banta hai, isliye file me "Input ki gadbad … (pakka nahi)" likha.

- 034 | CGL26:08_Oct_S1_Q1465: typo — upar "5sin θ" me √ chhoota laga; hubahu lene pe 1 + √5 ≈ 3.24 (koi option nahi); √5 sin θ padha (5 sin²θ padhne pe bhi wahi 1 aata hai) → key C (2); file me "Input ki gadbad … (pakka nahi)" likha.

- 034 | CGL26:07_Oct_S2_Q1262: garbled — neeche ki ghaat khiski ("cos A + 7 sin^3 A + 6 sin A^3"); hubahu lene pe 650/121 ≈ 5.37 (koi option nahi); namune wala cos³A + 7 sin³A + 6 sin A padh ke key B (3); file me "Input ki gadbad … (pakka nahi)" likha.

- 034 | SSC:CPO_2023_07#06: tareeka ki baat "decimal me option se milana mushkil" is sawaal pe sahi nahi — options door-door hain (≈ 14.76, 17.80, 22.87, 27.94); python se jaanch ke decimal wala 🎯 diya.

- 032 | NTPC:5fd4e1da9ab5ec5114dacfcf: garbled option — options me number ki jagah sirf akshar aaye (A, B, D, C); asli number sawaal ke text me hi hain (A. 1, B. 24/25, C. 49/25, D. 12/25). Hisaab 49/25 = list ka "C." = option (D) ka text → key D se mel; file me "Input ki gadbad" line ke saath samjhaya, Jawab "(D) C → 49/25".

KHATAM | C05B_DOUBTS
