import json
import shutil, inspect
from pathlib import Path

shutil.rmtree("fake_bids", ignore_errors=True)   # start clean every run
shutil.rmtree("fake_nii", ignore_errors=True) # start clean every run

import nii_to_bids as mod
print("=== CODE ACTUALLY RUNNING ===")
print(inspect.getsource(mod.nii_to_bids))
print("=============================")


print("1. script started")

from nii_to_bids import nii_to_bids
print("2. import worked")

fake = Path("fake_nii")
fake.mkdir(exist_ok=True)
for name in ["math_judged_run1", "math_unjudged_run1", "rest_run1", "speech_prep_run1", "t1_mprage", "dwi_scan", "localizer"]:
    (fake / f"{name}.nii.gz").write_bytes(b"")
    (fake / f"{name}.json").write_text(json.dumps({"RepetitionTime": 2.0}))

for ext in [".bval", ".bvec"]:
    (fake / f"dwi_scan{ext}").write_text("0 1000")

print("3. fake data created at", fake.resolve())

nii_to_bids(fake, "fake_bids", subject="01", session="01")
print("4. nii_to_bids finished")

for p in sorted(Path("fake_bids").rglob("*")):
    print(p)