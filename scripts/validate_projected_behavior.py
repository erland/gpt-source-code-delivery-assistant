#!/usr/bin/env python3
"""Domain-level distribution regression: all original instructions and templates."""
import argparse
from pathlib import Path
import zipfile, hashlib, json
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--version',required=True)
    version=parser.parse_args().version
    instruction=(ROOT/'gpt-instructions.md').read_text().strip()
    knowledge={p.name:p.read_bytes() for p in (ROOT/'knowledge').glob('*.md')}
    skill='source-code-delivery-assistant'
    layouts={
        'chat':'assistant/instructions.md',
        'claude-project':'project/instructions.md',
        'claude-skills':f'skills/{skill}/SKILL.md',
        'claude-plugin':f'skills/{skill}/SKILL.md',
        'plugin':f'skills/{skill}/SKILL.md',
        'opencode':'AGENTS.md',
    }
    for target, entry in layouts.items():
        path=ROOT/'dist'/f'{skill}-{target}-{version}.zip'
        with zipfile.ZipFile(path) as z:
            assert z.testzip() is None, path
            names=z.namelist()
            assert instruction in z.read(entry).decode(), (target,'canonical instruction')
            for name,data in knowledge.items():
                matches=[n for n in names if n.endswith('/'+name)]
                assert matches and all(z.read(n)==data for n in matches), (target,name)
            assert not any(n.startswith(('examples/','evals/','scripts/')) or n.endswith('.zip') for n in names), target
            if target == 'chat':
                start=z.read('START-HERE.md').decode()
                for marker in ('Mode routing','INSTALL','EXECUTE','REPAIR','repositoryts eget `AGENTS.md`','generiska templates','`examples/`','EXECUTE state machine','READ → SELECT → LOCK → IMPLEMENT → VERIFY → PROGRESS → PACKAGE → STOP','`selected_step`','root-shape','uppdaterad ZIP faktiskt skapats'):
                    assert marker in start, ('chat', marker)
                assert z.read('assistant/conversation-starters.md')==(ROOT/'conversation-starters/starters.md').read_bytes()
            manifest=json.loads(z.read('MANIFEST.json'))
            assert z.read('VERSION').decode().strip()==version, target
            for file in manifest.get('files',[]):
                assert hashlib.sha256(z.read(file['path'])).hexdigest()==file['sha256'], (target,file)
        print(f'{target}: canonical behavior, templates, scope, archive integrity PASS')
if __name__=='__main__': main()
