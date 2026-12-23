"""Starting resources of the skirmish maps (table 1004 = player kits, see HANDOFF.md section 31).
Usage: python start_resources.py <game_dir> <amount> <out_dir>
Takes the newest pak version of every PvP map (and loose base/map/pvpcommunity maps), changes every
start amount of exactly 300 to <amount>, writes the maps to <out_dir> with their game-relative paths.
Only block 1004 is recompressed, every other byte of a map stays the same."""
import os, re, struct, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'lib'))
import pak_tool

def patch_kits(raw, old, new):
    raw = bytearray(raw); o = 0; kits = []
    while o < len(raw):
        assert raw[o:o+14] == bytes.fromhex('0a000000000000000201000100 01'.replace(' ', '')), 'unknown kit layout at %d' % o
        o += 14; n = struct.unpack_from('<I', raw, o)[0]; o += 4
        name = raw[o:o+n].decode('latin1'); o += n
        assert raw[o] == 3; cnt = raw[o+1]; o += 2; res = []
        for _ in range(cnt):
            typ, amount = struct.unpack_from('<BH', raw, o)
            if amount == old: struct.pack_into('<H', raw, o+1, new); amount = new
            res.append((typ, amount)); o += 3
        assert raw[o:o+4] == b'\1\0\0\0'; o += 4
        kits.append((name, res))
    return bytes(raw), kits

def patch_map(d, old, new):
    out = bytearray(d[:20]); o = 20; kits = None
    while o < len(d):
        h = list(struct.unpack_from('<HHHIHI', d, o)); body = d[o+16:o+16+h[3]]; o += 16 + h[3]
        if h[0] == 1004:
            raw, kits = patch_kits(zlib.decompress(body), old, new)
            body = zlib.compress(raw, 9); h[3] = len(body); assert h[5] == len(raw)
        out += struct.pack('<HHHIHI', *h) + body
    return bytes(out), kits

if __name__ == '__main__':
    game, amount, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    assert 0 < amount <= 32767
    maps = {}
    for pk in pak_tool.paks(game):               # later paks are patches and win
        f, ents = pak_tool.read_dir(pk)
        for name, s, e in ents:
            if re.search(r'\\map\\pvp\\[^\\]+\.map$', name, re.I): maps[name.lower()] = (name, f, s, e)
    data = []
    for name, f, s, e in maps.values():
        f.seek(s); data.append((name, f.read(e-s)))
    com = os.path.join(game, 'base', 'map', 'pvpcommunity')
    for n in sorted(os.listdir(com)) if os.path.isdir(com) else []:
        if n.lower().endswith('.map'): data.append(('base\\map\\pvpcommunity\\'+n, open(os.path.join(com, n), 'rb').read()))
    for name, d in data:
        new, kits = patch_map(d, 300, amount)
        if new == d or not any(a == amount for _, r in kits for _, a in r): print('unchanged', name, kits); continue
        p = os.path.join(out, *name.split('\\')); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(new); print(name, len(d), '->', len(new), kits)
