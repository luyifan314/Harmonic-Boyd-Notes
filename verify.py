"""Compare the finite checks with the reference logs and verify archived files."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
ROUNDS = [
    ("01-progress", "HarmonicSources.zip", ["gap_test.py", "2000"]),
    ("02-decay", "HarmonicDecaySources.zip", ["check_decay.py"]),
    ("03-scales", "HarmonicScalesSources.zip", ["check_scales.py"]),
]


def main():
    hashes = {name: digest for digest, name in
              (s.split() for s in (ROOT / "archives/SHA256SUMS").read_text().splitlines())}
    for directory, archive, command in ROUNDS:
        base = ROOT / directory
        path = ROOT / "archives" / archive
        if sha256(path.read_bytes()).hexdigest() != hashes[archive]:
            raise ValueError(f"Archive checksum mismatch: {archive}")
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if Path(name).name != name or (base / name).read_bytes() != z.read(name):
                    raise ValueError(f"Archive differs from {base / name}")
        print(f"{directory}: archive matches. Running {command[0]}", flush=True)
        result = subprocess.check_output([sys.executable, "-B", *command], cwd=base, text=True)
        if result != (base / command[0]).with_suffix(".log").read_text():
            raise ValueError(f"Reference output mismatch: {command[0]}")
    base = ROOT / "07-fixed"
    archive = "Boyd-Round7.zip"
    path = ROOT / "archives" / archive
    if sha256(path.read_bytes()).hexdigest() != hashes[archive]:
        raise ValueError(f"Archive checksum mismatch: {archive}")
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            local = Path(name).relative_to("Boyd-Round7")
            # The published README has links to the repository and its own checksum.
            if str(local) not in ("README.md", "SHA256SUMS") and (base / local).read_bytes() != z.read(name):
                raise ValueError(f"Archive differs from {base / local}")
    for line in (base / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        if sha256((base / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Round 7 checksum mismatch: {name}")
    subprocess.run([sys.executable, "-B", "audit.py"], cwd=base, check=True)
    print("All archives, reference checks and round 7 logs match.")


if __name__ == "__main__":
    main()
