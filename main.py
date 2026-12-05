"""Entry program: place the finished news collage in the output folder.

The repository holds entry.png, a 1024x1024 JPEG collage summing up the
world news of Saturday 5 December 2026 in four panels: a grenade attack
wounding three Lebanese soldiers amid Hezbollah protests in Beirut; former
Trump national security adviser John Bolton sentenced to six months in
prison; Bitcoin falling below $50,000 for the first time since August 2024;
and the US Supreme Court clearing the way for the Fort Hood firing-squad
execution. This program does no drawing and no fetching: it copies that
image, byte for byte, to $MAKEFUN_OUTPUT_DIR/entry.png (default /output),
so both runs of the entry produce identical bytes.
"""

import hashlib
import os
import shutil
import sys


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    if os.path.abspath(target) == os.path.abspath(source):
        os.chmod(target, 0o644)
        print(
            "Wrote {} ({} bytes, sha256 {})".format(
                target, os.path.getsize(target), sha256_of(target)
            )
        )
        return 0
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    if os.path.getsize(target) != os.path.getsize(source):
        print(
            "Error: {} is {} bytes but {} is {} bytes".format(
                target,
                os.path.getsize(target),
                source,
                os.path.getsize(source),
            ),
            file=sys.stderr,
        )
        return 1
    if sha256_of(target) != sha256_of(source):
        print(
            "Error: {} does not match {} after copying".format(target, source),
            file=sys.stderr,
        )
        return 1
    print(
        "Wrote {} ({} bytes, sha256 {})".format(
            target, os.path.getsize(target), sha256_of(target)
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
