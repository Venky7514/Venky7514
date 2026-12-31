"""Refresh the star totals drawn into the four pinned project cards."""
from pathlib import Path
import json, os, re, urllib.request

for repo in ('Venky7514/Stalker-Search', 'Venky7514/FlashTruth',
             'Venky7514/fedora-sway-dotfiles', 'prash-p/anything'):
    request = urllib.request.Request('https://api.github.com/repos/' + repo)
    if os.getenv('GH_TOKEN'):
        request.add_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
    with urllib.request.urlopen(request, timeout=20) as response:
        count = int(json.load(response)['stargazers_count'])
    card = Path('assets/compact') / (repo.split('/')[1] + '.svg')
    updated, matches = re.subn(r'(?<=id="stars">)[0-9,]+', f'{count:,}', card.read_text())
    if matches != 1:
        raise ValueError(f'Missing star count in {card}')
    card.write_text(updated)
    print(repo, count)
