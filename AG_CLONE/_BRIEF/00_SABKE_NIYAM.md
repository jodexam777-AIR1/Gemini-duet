# 00_SABKE_NIYAM — har agent ke liye (pehle ye, phir apna brief)

**Kiske liye:** Nitesh — SSC CGL 2028, lakshya AIR 1. Maths uska sabse kamzor subject hai (10th/12th me 70/100), use sabse mazboot banana hai.
Ye job uske saare maths PYQ (CGL, CHSL, CPO, MTS, Selection, GD, NTPC, CDS, CSAT, CGL 2026) ka "one-stop" bana raha hai.

## Pakke niyam
1. **Bhasha:** Hinglish, sirf Roman script. Ek bhi Devanagari akshar nahi (code jaanchta hai, FAIL hoga).
2. **PYQ ka text kabhi mat badlo, kabhi mat likho.** Sawaal aur options code khud file me daalta hai. Tum sirf `id` se baat karo.
3. **Accuracy sabse upar:** "slow kar, par galat mat bol". Hisaab khud jaancho — jahan ho sake Python chala ke (`python3 -c "..."`). Jo pakka na ho, likho "pakka nahi" — andaza fact bana ke nahi.
4. **Maths me real-life analogy kabhi nahi** (Nitesh confuse hota hai). Sirf sawaal ki apni logic.
5. **SSC exam ke tez tareeke** — school wala lamba "x maan lo" tabhi jab wahi sabse seedha ho.
6. **Sirf apni di hui file likho.** Doosre agent ka output tab tak mat kholo jab tak tumhara brief na kahe (andha gawah niyam).
7. **Save karte chalo:** har sawaal likhte hi file me jodo. Agent beech me ruk jaye to agla wahi se chalta hai. File me pehle se jo poora hai use dobara mat likho.
8. **JSONL likhne ka tareeka:** har line Python ke `json.dumps(obj, ensure_ascii=False)` se banao aur file me append karo — haath se JSON mat likho (LaTeX ke `\`, quote, newline galat ho jaate hain).
9. **JSONL format:** ek line = ek JSON object (UTF-8, `ensure_ascii` ki zaroorat nahi). File ki **aakhri line**: `KHATAM | <kitni line>`. Markdown file ki aakhri line bhi `KHATAM | ...`.
10. **Khatam se pehle:** `python3 _SCRIPTS/jaanch.py <job> <TUMHARA_ID>` — **PASS** aane tak galti theek karo. PASS ke baad `STATUS/<TUMHARA_ID>.md` me `KHATAM <samay> | <ginti>`.
11. Photo wale sawaal (`photo` field): photo file khol ke dekho (image padhne ka tool use karo). Photo nahi dikh paayi to wo field me likho (jaise `"photo_dekhi": false`) — andaza nahi.
12. Internet ki zaroorat nahi. Sirf tab jab tumhara brief kahe.

KHATAM | 00_SABKE_NIYAM
