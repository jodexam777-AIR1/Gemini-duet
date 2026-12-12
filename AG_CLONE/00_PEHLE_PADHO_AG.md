# ASLI KAAM — Geo CLONE explanation (Antigravity, 12 Dec 2026, Claude ne banaya)

Ye Nitesh (SSC CGL 2028) ke maths PYQ job ka ASLI kaam hai (test nahi). Tumhare likhe files Claude jaanch ke GitHub pe daalega, aur wahi Nitesh ki booklet me jaayenge.

## 1. Ek baar padho (poora)
- `_BRIEF/00_SABKE_NIYAM.md`
- `_BRIEF/CLONE.md`  ← format, niyam
- `_REF/TEACHER_STYLE.md`  ← awaaz/style

## 2. Tumhari katar
`KATAR_<TUMHARA_NAAM>.txt` me batch ek ke neeche ek likhe hain (jaise `CLONE_C06_021`). Upar se shuru karo, ek-ek karke.

Har batch ke liye:
1. `WORK/<batch>/input.jsonl` padho (har line = ek sawaal: q, options, sahi jawab `final`, tareeka, kamzori, namuna).
2. Har sawaal ke `namuna_teacher` wali file (repo jaisa path, jaise `OUTPUT/C06/TEACHER/....md`) kholo — namune ki poori explanation. Agar `photo` diya ho to wo image file bhi dekho.
3. Har sawaal ki ALAG file likho — path `WORK/<batch>/task.json` ke `outs` me hai (jaise `OUTPUT/C06/CLONE_T/<naam>.md`). Ek file likh ke turant save, phir agla sawaal.
4. `python jaanch_ag.py <batch>` chalao. FAIL ho to theek karo, PASS aane tak.
5. PASS ke baad agla batch. Beech me ruko mat, poori katar chalao.

Haal dekhna ho: `python jaanch_ag.py <TUMHARA_NAAM>`.

## 3. Zaroori (pichhle test se seekh)
- **Backtick (code-font) ek bhi mat lagana.** Bilkul namuna file jaisa saaf plain text. Bold, `---` divider, quote box (`>`) theek hai.
- `🤔 Ab tu poochega:` sirf jahan asli shak ho. Zabardasti mat bharo.
- `🎯 Kamzori` me trick likho to uski shart check karke likho (kab chalegi, kab fail ✗). Sach me na ho to mat likho.
- Hisaab har line khud jaancho. `final` wala option hi sahi jawab hai — usi tak pahuncho.
- Roman script, analogy nahi, "Kadam 1" heading nahi. Aakhri line `KHATAM | <id>`.
- Sirf apne batch ki files likho. Doosri katar ki files, `_BRIEF`, `_REF`, `WORK`, `OUTPUT/*/TEACHER` mat badlo.

KHATAM | 00_PEHLE_PADHO_AG
