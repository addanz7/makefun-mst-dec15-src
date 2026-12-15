import os


def main():
    n = os.listdir('/input')[0]
    a = list(map(int, open('/input/' + n, 'rb').read().split()))
    v = a[0]
    edges = sorted(zip(a[4::3], a[2::3], a[3::3]))
    del a
    p = list(range(v))
    sz = [1] * v

    tot = 0
    need = v - 1
    done = 0
    for w, ru, rx in (edges if need else ()):
        while p[ru] != ru:
            p[ru] = p[p[ru]]
            ru = p[ru]
        while p[rx] != rx:
            p[rx] = p[p[rx]]
            rx = p[rx]
        if ru != rx:
            if sz[ru] < sz[rx]:
                ru, rx = rx, ru
            p[rx] = ru
            sz[ru] += sz[rx]
            tot += w
            done += 1
            if done == need:
                break
    ans = tot if done == need else -1
    open('/output/' + n[:-2] + 'out', 'w').write(str(ans) + '\n')


if __name__ == '__main__':
    main()
