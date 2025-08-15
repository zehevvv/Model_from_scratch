import os
from pathlib import Path

isKaggle = os.environ.get('KAGGLE_KERNEL_RUN_TYPE', '')
if isKaggle: path = Path('../input/titanic')
else:
    path = Path('titanic')
    if not path.exists():
        import zipfile,kaggle
        kaggle.api.competition_download_cli(str(path))
        zipfile.ZipFile(f'{path}.zip').extractall(path)