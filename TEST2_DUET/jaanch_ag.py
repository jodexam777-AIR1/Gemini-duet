# jaanch_test.py — engine ke _SCRIPTS/jaanch.py ka CLONE wala hissa (expln_errs, short=True), test ke liye alag.
# Chalao: python KAAM/jaanch_test.py OUT_ANTIGRAVITY   (folder jisme 4 .md files hain)
import os, re, sys, json

DEV = re.compile(r'[ऀ-ॿ]')
ANALOGY = re.compile(r'\b(cricket|pizza|samosa|valentine|varmala|keyboard|real[- ]life|asli zindagi|jaise ki ghar)\b', re.I)
KADAM_HEAD = re.compile(r'^\s*(#+\s*|\*\*\s*)?(kadam|step)\s*[0-9]+', re.I | re.M)

def khatam_txt(t): return t.rstrip().split('\n')[-1].strip().startswith('KHATAM')

def expln_errs(t, final, short=True):
    e = []
    if DEV.search(t): e.append('Devanagari mila — sirf Roman')
    if '✗' not in t: e.append('aakhir me ✗ wala fail case nahi')
    if not re.search(r'Jawab:\s*\(?\s*%s\s*\)' % re.escape(final or '?'), t): e.append('"Jawab: (%s)" line nahi (ya galat option)' % final)
    if len(re.findall(r'kyun', t, re.I)) < (1 if short else 2): e.append('"kyun" bahut kam — har kadam ka tagda kyun chahiye')
    if KADAM_HEAD.search(t): e.append('"Kadam 1 / Step 1" jaisi heading mana hai')
    if ANALOGY.search(t): e.append('real-life analogy jaisa shabd mila (%s) — maths me analogy nahi' % ANALOGY.search(t).group(0))
    if not short and not re.search(r'bas itna', t, re.I): e.append('ant me "Bas itna: ___" saar nahi')
    lo, hi = (500, 6000) if short else (1100, 11000)
    if not (lo <= len(t) <= hi): e.append('lambai %d (chahiye %d–%d akshar)' % (len(t), lo, hi))
    if not khatam_txt(t): e.append('aakhri line "KHATAM" nahi')
    return e

# Chalao: python jaanch_ag.py CLONE_C06_021      (ek batch)
#         python jaanch_ag.py NEON               (poori katar ka haal)
def check(root, tid):
    t = json.load(open(os.path.join(root, 'WORK', tid, 'task.json'), encoding='utf-8'))
    ok, errs = 0, []
    for i, o in zip(t['ids'], t['outs']):
        p = os.path.join(root, o)
        if not os.path.exists(p): errs.append('%s: file nahi bani (%s)' % (i, o)); continue
        e = expln_errs(open(p, encoding='utf-8').read(), t['final'][i])
        if e: errs.append('%s: %s' % (i, '; '.join(e)))
        else: ok += 1
    return ok, len(t['ids']), errs

if __name__ == '__main__':
    root = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1]
    if a.startswith('CLONE_'):
        ok, n, errs = check(root, a)
        for e in errs: print('FAIL', e)
        print('%s: %d/%d %s' % (a, ok, n, 'PASS' if ok == n else 'FAIL')); sys.exit(0 if ok == n else 1)
    for tid in open(os.path.join(root, 'KATAR_%s.txt' % a), encoding='utf-8').read().split():
        ok, n, _ = check(root, tid); print('%s %d/%d %s' % (tid, ok, n, 'PASS' if ok == n else ''))
