import base64
import zlib
import marshal
import inspect

def sample_function(x, y):
    return f"sum_of_squares={x*x + y*y}"

# --- obfuscators / loaders ---
def zlib_b64_obf(src: str) -> str:
    return base64.b64encode(zlib.compress(src.encode())).decode()

def zlib_b64_deob(payload: str) -> str:
    return zlib.decompress(base64.b64decode(payload.encode())).decode()

def marshal_b64_obf(src: str) -> str:
    return base64.b64encode(marshal.dumps(compile(src, "<m>", "exec"))).decode()

def marshal_b64_deob(payload: str, ns=None):
    code = marshal.loads(base64.b64decode(payload.encode()))
    ns = {} if ns is None else ns
    exec(code, ns)
    return ns

if __name__ == "__main__":
    src = inspect.getsource(sample_function)

    # zlib + base64 obfuscation / deobfuscation (exec the restored source)
    p1 = zlib_b64_obf(src)
    restored1 = zlib_b64_deob(p1)
    g1 = {}
    exec(restored1, g1)
    print("zlib ->", g1['sample_function'](3, 4))

    # marshal + base64 obfuscation / deobfuscation (exec compiled code)
    p2 = marshal_b64_obf(src)
    g2 = marshal_b64_deob(p2)
    print("marshal ->", g2['sample_function'](5, 6))
