"""Preview or add missing instructions in a trusted local checkout. Python 3.9+."""
import argparse
from pathlib import Path

BASE = Path(__file__).resolve().parent
ADAPTERS = {'claude':'CLAUDE.md', 'gemini':'GEMINI.md',
            'copilot':'.github/copilot-instructions.md'}

def install(root, agents=(), apply=False):
    root = Path(root).resolve(strict=True)
    if not root.is_dir() or not (root/'.git').exists():
        raise ValueError('Choose the root of a local Git checkout')
    plan = [('AGENTS.md', BASE/'AGENTS.md')]
    for name in dict.fromkeys(agents):
        if name != 'codex':
            rel = ADAPTERS[name]
            plan.append((rel, BASE/'adapters'/rel))
    new = []
    for rel, src in plan:
        dest = root/rel
        if dest.is_symlink() or dest.parent.is_symlink():
            raise ValueError('Refusing symbolic link at '+rel)
        if dest.exists():
            if not dest.is_file():
                raise ValueError('Expected regular file at '+rel)
            print(('KEEP ' if dest.read_bytes()==src.read_bytes() else 'REVIEW existing ')+rel)
        else:
            new.append((dest,src.read_bytes()))
    for dest, data in new:
        if apply:
            dest.parent.mkdir(exist_ok=True)
            with dest.open('xb') as out:
                out.write(data)
        print(('ADDED ' if apply else 'WOULD ADD ')+str(dest.relative_to(root)))
    return len(new)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root')
    parser.add_argument('--agents', nargs='+', choices=['codex',*ADAPTERS], default=['codex'])
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        install(args.root, args.agents, args.apply)
    except (OSError,ValueError) as error:
        parser.error(str(error))
