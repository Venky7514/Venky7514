"""Refresh the star totals in the profile README."""
from pathlib import Path
import json, os, re, urllib.request

readme = Path('README.md')
text = readme.read_text()
for repo in ('Venky7514/Stalker-Search', 'Venky7514/FlashTruth',
             'Venky7514/fedora-sway-dotfiles', 'prash-p/anything'):
    request = urllib.request.Request('https://api.github.com/repos/' + repo)
    if os.getenv('GH_TOKEN'):
        request.add_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
    with urllib.request.urlopen(request, timeout=20) as response:
        count = int(json.load(response)['stargazers_count'])
    link = re.escape(f'href="https://github.com/{repo}"')
    pattern = rf'({link}[^\n]*?☆\s*)[0-9,]+'
    text, matches = re.subn(pattern, lambda m: m[1] + f'{count:,}', text)
    if matches != 1:
        raise ValueError(f'Missing star count for {repo}')
    print(repo, count)

readme.write_text(text)
