"""Create or verify a single local SHA256SUMS entry. No network or file writes."""
import argparse
import hashlib
from pathlib import Path
import re
import sys


def checksum(path):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*',path.name):
        raise ValueError('Use a simple ASCII release filename without spaces.')
    digest=hashlib.sha256()
    with path.open('rb') as source:
        while block:=source.read(1024*1024):
            digest.update(block)
    return digest.hexdigest()+'  '+path.name


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('artifact',type=Path)
    parser.add_argument('--check',type=Path,help='Single-entry UTF-8 checksum file')
    args=parser.parse_args()
    try:
        record=checksum(args.artifact)
        if args.check:
            if args.check.read_text(encoding='utf-8-sig').splitlines()!=[record]:
                sys.exit('Mismatch in filename, checksum or record format.')
            print('Filename and SHA-256 match.')
        else:
            print(record)
    except (OSError,ValueError) as error:
        parser.error(str(error))
