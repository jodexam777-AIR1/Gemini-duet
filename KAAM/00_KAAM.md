# TEST KAAM — 4 mushkil clone sawaal ki chhoti teacher explanation (2 Trigonometry + 2 3D Mensuration)

Ye Nitesh (SSC CGL 2028) ke maths PYQ job ka asli kaam hai, test ke liye alag nikala gaya. Sawaal jaan-boojh ke mushkil chune gaye hain (CDS, CGL Tier 2, NTPC).

## 1. Pehle padho (poora, dhyan se)
- `KAAM/_BRIEF/00_SABKE_NIYAM.md`
- `KAAM/_BRIEF/CLONE.md`  ← asli brief (format, niyam)
- `KAAM/_REF/TEACHER_STYLE.md`  ← awaaz/style
- Har sawaal ke `namuna_teacher` wali file `KAAM/NAMUNA/` me hai (namune ki poori explanation).

## 2. Kaam
4 clone sawaal: namune se kya alag + apne numbers se poore kadam (chhoti teacher explanation).
Input: `KAAM/input.jsonl` (4 line). Har line me sawaal, options, sahi jawab (`final`), tareeka, kamzori, aur namuna.

## 3. Output (har sawaal ki ALAG file)
- `CDS:2017_CDS_II:049` → `OUT_<TUMHARA_NAAM>/CDS_2017_CDS_II_049_6dcadc.md`
- `NTPC:68dfb03a6ee7e5466517d015` → `OUT_<TUMHARA_NAAM>/NTPC_68dfb03a6ee7e5466517d015_38528b.md`
- `CGL:2017_T2_2018-02-19_shift_unspecified#42` → `OUT_<TUMHARA_NAAM>/CGL_2017_T2_2018_02_19_shift_unspecified_42_b8faa2.md`
- `CDS:2021_CDS_I:033` → `OUT_<TUMHARA_NAAM>/CDS_2021_CDS_I_033_c66326.md`

(`<TUMHARA_NAAM>` = ANTIGRAVITY / GEMINI / DUET — jo tum ho.)

## 4. Khatam karne se pehle (agar tum code chala sakte ho)
`python KAAM/jaanch_test.py OUT_<TUMHARA_NAAM>` chalao. FAIL aaye to galti theek karo, phir dobara. PASS aane tak.
Koi aur file mat badlo. `CLAUDE_ASLI` folder mat kholo (wo test ka answer-key hai).

KHATAM | 00_KAAM
