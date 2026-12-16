import hashlib, json, pathlib, sys, zipfile
base=pathlib.Path('Probeg.apk').read_bytes()
assert len(base)==36879421
assert hashlib.sha256(base).hexdigest()=='2a96146b57404f72771da801068e7f8b1ca51d867ce9235a20f98ff428c762a7'
copies=[[0,14368,0],[99838,149231,106227],[151756,489242,158144],[1357425,36865333,1358913]]
literals=[[14368,99838],[149231,151756],[489242,1357425],[36865333,36879421]]
counts=[2,1,12,1]
parts=pathlib.Path(__file__).parent
out=bytearray()
for i,(a,z,s) in enumerate(copies):
    assert len(out)==a
    out.extend(base[s:s+z-a])
    x,y=literals[i]
    assert len(out)==x
    raw=b''.join((parts/f'part-{i}-{j}.bin').read_bytes() for j in range(counts[i]))
    offset=x%3
    assert len(raw)>=offset+y-x
    out.extend(raw[offset:offset+y-x])
assert len(out)==36879421
sha=hashlib.sha256(out).hexdigest()
assert sha=='50d87d2f70f8dc7b4e8689ccb8212aab84f1183b9b8f1afbf851a686214e7b7b'
p=pathlib.Path(sys.argv[1])
p.write_bytes(out)
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    assert any(n.startswith('lib/armeabi-v7a/') for n in z.namelist())
    assert any(n.startswith('lib/arm64-v8a/') for n in z.namelist())
print('Exact signed APK reconstructed:',len(out),sha)
