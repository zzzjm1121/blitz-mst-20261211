import os
i = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
n0 = os.listdir(i)[0]
a = list(map(int, open(i + '/' + n0, 'rb').read().split()))
n, m = a[0], a[1]
e = sorted(zip(a[4::3], a[2::3], a[3::3]))
p = list(range(n))
t = 0
c = 0
for w, u, v in e:
    x = u
    while p[x] != x:
        p[x] = p[p[x]]
        x = p[x]
    y = v
    while p[y] != y:
        p[y] = p[p[y]]
        y = p[y]
    if x != y:
        p[x] = y
        t += w
        c += 1
        if c == n - 1:
            break
open(o + '/' + n0[:-2] + 'out', 'w').write(str(t if c == n - 1 else -1) + '\n')
