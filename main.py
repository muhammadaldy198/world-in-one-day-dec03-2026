"""Copy the broadsheet image to the output path."""
import shutil
from pathlib import Path

# The image is held in the repository, so both runs write identical bytes.
here = Path(__file__).resolve().parent
out = Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(here / "entry.png", out)
