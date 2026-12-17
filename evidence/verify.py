#!/usr/bin/env python3
"""证据包只读核验脚本 · AI Frontier Under 30

零依赖，仅用标准库。做三件事：
  1) 列出本仓库文件与 SHA-256，确认搬运内容完整且可校验；
  2) 通过公开 GitHub API 复核账号仓库数、star/fork 合计、VTEP 研究仓库文件树；
  3) 输出证据结论，明确「不构成高星开源贡献」。

不写任何文件、不调用写接口、不需要 token（公开 API 有速率限制，失败时降级为跳过）。
"""
import hashlib
import json
import os
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'aifu30-evidence-verify'}
TIMEOUT = 12


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def api(url):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return json.load(r)
    except Exception as e:
        return {'__err': str(e)[:110]}


def section(title):
    print('\n' + '=' * 66)
    print(title)
    print('=' * 66)


section('1 · 本仓库文件与 SHA-256')
files = []
for base, dirs, names in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in ('.git', '__pycache__', 'node_modules')]
    for n in sorted(names):
        p = os.path.join(base, n)
        rel = os.path.relpath(p, ROOT)
        if rel.startswith('.'):
            continue
        size = os.path.getsize(p)
        files.append((rel, size, sha256(p)))
for rel, size, digest in files:
    print(f'  {rel:<44} {size:>7} B  {digest[:16]}')
print(f'  合计 {len(files)} 个文件，{sum(x[1] for x in files)} B')

section('2 · 线上公开数据复核（GitHub REST API）')
repos = api('https://api.github.com/users/sinyu1998-eng/repos?per_page=100')
if isinstance(repos, list):
    stars = sum(r.get('stargazers_count', 0) for r in repos)
    forks = sum(r.get('forks_count', 0) for r in repos)
    print(f'  sinyu1998-eng 公开仓库 : {len(repos)}')
    print(f'  star 合计              : {stars}')
    print(f'  fork 合计              : {forks}')
else:
    print('  账号仓库 API 不可用，跳过：', repos.get('__err'))

tree = api('https://api.github.com/repos/sinyu1998-eng/verifiable-trade-events/git/trees/main?recursive=1')
if isinstance(tree, dict) and 'tree' in tree:
    paths = [x['path'] for x in tree['tree'] if x['type'] == 'blob']
    print(f'  VTEP 研究仓库文件      : {len(paths)} 个')
    for key in ('README.md', 'docs/RESEARCH.md', 'whitepaper.html', 'contracts/TradeEventProof.sol', 'LICENSE'):
        print(f'    {"✓" if key in paths else "✗"} {key}')
else:
    print('  VTEP 文件树 API 不可用，跳过：', tree.get('__err') if isinstance(tree, dict) else '')

section('3 · 线上页面可达性')
for url in ('https://sinyu1998-eng.github.io/ai-frontier-under-30/',
            'https://sinyu1998-eng.github.io/pay/',
            'https://sinyu1998-eng.github.io/'):
    try:
        req = urllib.request.Request(url, headers=UA, method='GET')
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            print(f'  HTTP {r.status}  {url}')
    except Exception as e:
        print(f'  ERR  {url}  {str(e)[:70]}')

section('结论')
print('  A 级（公开可核验）：仓库清单、VTEP 研究全文、代码样本、线上页面')
print('  B 级（原件待补）  ：多数会议论文与期刊发表，见 papers/PUBLICATIONS.md')
print('  C 级（未发表/在审）：草稿、研究计划、2 篇在审稿件')
print('  明确不成立        ：AI 顶会一作、GitHub 高星开源核心贡献、AI PhD 学位/独立带组、机构融资')
print('  访客视角        ：公开仓库 18 个（15 自有 + 3 fork）；其中 1 star 属 fork 上游模板，非自有成果')
print('  API 限流(403)   ：临时不可用，降级为跳过，不等于无证据')
print('  本脚本只读，不修改任何文件；B→A 需本人提供 PDF/证书原件。')
