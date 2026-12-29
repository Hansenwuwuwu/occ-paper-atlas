"""Build the browsing views using only the Python standard library."""
import argparse
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    'A': ('3D occupancy and semantic scene completion', '三维占据与语义场景补全', '3d-occupancy'),
    'B': ('4D occupancy, forecasting and generation', '四维占据、预测与生成', '4d-world-models'),
    'C': ('Robotic mapping and navigation', '机器人建图与导航', 'robot-mapping'),
    'D': ('Implicit occupancy fields and shape', '隐式占据场与形状', 'implicit-fields'),
    'E': ('Downstream tasks using occupancy', '占据表示的下游应用', 'downstream'),
}
LENSES = {
    'world-models': ('World models', '世界模型', r'world[ -]model|world simulator|occworld|occ-world|gaussianworld|sparseworld|occdriv|occ[ -]?sora|geniedrive'),
    'panoptic': ('Panoptic, instance and tracking', '全景、实例与跟踪', r'panoptic|instance|tracking|trackocc|occtrack'),
    'open-vocabulary': ('Open vocabulary and language', '开放词汇与语言', r'open[ -]?(?:world|set|vocab|ended)|language|vocabulary|text[ -]|zero.shot|vision.language|(?:^|[ -])llm'),
    'generation': ('Generation and diffusion', '生成与扩散', r'generati(?:on|ve|ng)|synthesis|diffusion|flow matching'),
    'gaussians': ('Gaussian representations and splatting', '高斯表示与泼溅', r'gaussian|splatting|splat|3dgs'),
    'forecasting': ('Forecasting and motion', '未来预测与运动', r'forecast|future|flow field|occupancy.flow|motion|trajectory|trajectories'),
    'supervision': ('Self-supervision and distillation', '自监督与蒸馏', r'self[ -]?supervis|weakly[ -]?supervis|unsupervised|distill|semi[ -]?supervis'),
    'efficiency': ('Efficiency and sparse models', '效率与稀疏方法', r'(?<!in)efficien|real.time|sparse|lightweight|fast|accelerat|low.latency'),
}
CHECKS = {'none','publisher-sha256','full-crc','full-legacy','tensor-index','split-index','legacy-markers','archive-list','tensor-offsets'}
CODES = set('source announced unconfirmed partial on-request third-party version-unclear docs-data project-page unavailable hardware'.split())
WEIGHTS = set('unconfirmed structure other-model n/a filename version-unclear access-required announced unavailable landing-page partial link dataset-limited component-only'.split())
def selected(r):
    return r['file_check'] != 'none'
def ready(r):
    return r['code_status']=='source' and selected(r) and r['weights_status']=='structure'
def lens(r):
    return [key for key, (_, _, rule) in LENSES.items() if re.search(rule, r['title'], re.I)]
def validate(rows):
    for k in ('id','paper'):
        assert len(set(r[k].strip().lower() for r in rows)) == len(rows), 'Duplicate '+k
    for r in rows:
        ident=r['id']
        assert re.fullmatch(r'OCC-\d{3,}',ident),ident
        assert r['title'] and r['topic'] in TOPICS and r['venue'] and 1990 <= int(r['year']) <= 2100,ident
        date.fromisoformat(r['reviewed'])
        assert r['paper'] and r['weights_status'] in WEIGHTS and r['code_status'] in CODES and r['file_check'] in CHECKS,ident
        if r['code_status']=='source':
            assert r['project'],ident
        expected='strong' if ready(r) and r['code_license'] not in ('unconfirmed','see-repository','') else ('source' if r['code_status']=='source' else 'unconfirmed')
        assert r['resource_evidence']==expected,ident
        if selected(r):
            assert r['entry'] and (r['weights'] or r['project']) and int(r['size_bytes'])>0,ident
            assert r['weights_status'] in {'structure','dataset-limited','component-only'},ident
        else:
            assert r['weights_status']!='structure',ident
        if r['sha256'] or r['file_check'] in ('full-crc','full-legacy','publisher-sha256'):
            assert re.fullmatch('[0-9a-f]{64}',r['sha256']),ident
        for field in ('project','paper','entry','source','weights'):
            u=r[field]
            if not u:continue
            p=urlsplit(u)
            assert p.scheme=='https' and p.hostname and not p.username and not p.password and not re.search(r'[\s<>"]',u),ident
            assert not re.search(r'(?:token|pwd|signature|authkey|access_key|x-amz-[^=]*)=',u,re.I),ident
        assert all(not s.startswith(('=','+','-','@')) and '\n' not in s for s in r.values()),ident
def link(name,u):
    return f'[{name}](<{u}>)' if u else name


# The two labels for SAILOR refer to a single DOI. Keep its original label in the data.
VENUES = {
    'conferences': 'CVPR ICCV ECCV NeurIPS ICLR ICML AAAI ICRA IROS CoRL 3DV WACV SIGGRAPH SIGGRAPHAsia'.split(),
    'journals': 'TPAMI IJCV TIP TCSVT TRO RAL IJRR TIV TITS TMM TMLR PR TASE JFR NN TVCG AURO TCDS TGRS TRC'.split(),
}
VENUE_NAMES = {'SIGGRAPHAsia': 'SIGGRAPH Asia', 'RAL': 'RA-L', 'TRO': 'T-RO'}
KINDS = {'conferences': ('Conferences', '会议论文'), 'journals': ('Journals', '期刊论文')}
TIERS = {
    'strong': ('strong', '🟢', 'High', '高置信',
               'Implementation, named code license and checked task weights.',
               '有源码和明确的代码许可，已检查对应权重文件。'),
    'source': ('medium', '🟡', 'Medium', '中置信',
               'Implementation found. License, weights, version or components need review.',
               '有源码，许可、权重、版本或配套组件仍需核对。'),
    'unconfirmed': ('low', '🔴', 'Low', '低置信',
                    'Full implementation unconfirmed. Some entries only have a project page or partial code.',
                    '完整实现待核实，可能只找到项目页或部分代码。'),
}
CODE_LABELS = {
    'source': '源码', 'announced': '待发布', 'unconfirmed': '待核实', 'partial': '部分代码',
    'on-request': '需申请', 'third-party': '第三方', 'version-unclear': '版本待核',
    'docs-data': '说明或数据', 'project-page': '项目页', 'unavailable': '链接异常', 'hardware': '硬件工具',
}
MODEL_LABELS = {
    'unconfirmed': '待核实', 'structure': '文件已核', 'other-model': '其他模型', 'n/a': '不适用',
    'filename': '仅见文件名', 'version-unclear': '版本待核', 'access-required': '需申请',
    'announced': '待发布', 'unavailable': '链接异常', 'landing-page': '仅分享页',
    'partial': '部分权重', 'link': '发布链接', 'dataset-limited': '数据集受限', 'component-only': '仅部分组件',
}


def venue(r):
    return 'SIGGRAPHAsia' if r['venue'] == 'SIGGRAPH Asia / TOG' else r['venue']


def venue_kind(r):
    matches = [key for key, names in VENUES.items() if venue(r) in names]
    if len(matches) != 1:
        raise ValueError(f"Classify venue {r['venue']} in VENUES")
    return matches[0]


def venue_name(key):
    return VENUE_NAMES.get(key, key)


def anchor(label):
    return label.lower().replace(' ', '-')


def tier_counts(rows):
    return Counter(r['resource_evidence'] for r in rows)


def marked_count(n, target):
    return f'[{n}]({target})' if n else '0'


def paper_row(r):
    def cell(s):
        return s.replace('|', '&#124;').replace('[', '&#91;').replace(']', '&#93;')

    _, icon, _, zh, _, _ = TIERS[r['resource_evidence']]
    title = link(cell(r['title']), r['paper'])
    title += f"<br><sub>{icon} {zh} · {r['id']}</sub>"
    if r['note']:
        title += f" <sub>· {cell(r['note'])}</sub>"
    publication = f"{VENUE_NAMES.get(r['venue'], r['venue'])}<br>{r['year']}"
    code = link(CODE_LABELS[r['code_status']], r['project'])
    if r['entry']:
        code += ' · ' + link('文件', r['entry'])
    if r['code_status'] == 'source':
        license_name = {'unconfirmed': '许可待核', 'see-repository': '见仓库许可'}.get(r['code_license'], r['code_license'])
        code += f'<br><sub>{cell(license_name)}</sub>'
    model = link(MODEL_LABELS[r['weights_status']], r['weights'])
    if selected(r) or r['source']:
        detail = link(r['file_check'] if selected(r) else '核查依据', r['source'])
        model += f'<br><sub>{detail}</sub>'
    return f'| {title} | {publication} | {code} | {model} |'


def page(label, rows, intro='', group_by='tier'):
    """Use short, stable headings so links survive changes to paper counts."""
    if group_by == 'kind':
        labels = {k: v[1] for k, v in KINDS.items()}
        key = venue_kind
    elif group_by == 'venue':
        labels = {k: venue_name(k) for names in VENUES.values() for k in names}
        key = venue
    else:
        labels = {k: v[3] for k, v in TIERS.items()}
        key = lambda r: r['resource_evidence']
    groups = {k: [] for k in labels}
    for r in rows:
        groups[key(r)].append(r)
    groups = {k: g for k, g in groups.items() if g}
    nav = ' · '.join(f'[{labels[k]} {len(g)}](#{anchor(labels[k])})' for k, g in groups.items())
    lines = ['# ' + label, '',
             '[中文首页](../README.md) · [English](../README.en.md) · [分档说明 / Evidence](../guides/evidence.md) · [CSV](../data/papers.csv)', '']
    if intro:
        lines += [intro, '']
    lines += [f'**{len(rows)} 篇**　{nav}', '']
    if group_by == 'venue':
        lines += ['🟢 高置信 High　·　🟡 中置信 Medium　·　🔴 低置信 Low', '']
    lines += ['点击标题查看论文，部分权重链接会直接下载文件。Some model links start downloads.', '']
    for k, group in groups.items():
        lines += ['## ' + labels[k], '']
        if group_by == 'venue':
            counts = tier_counts(group)
            lines += [' · '.join(f'{v[1]} {v[3]} {counts[t]}' for t, v in TIERS.items()), '']
        lines += ['| 论文 Paper | 发表 Venue | 代码与许可 Code | 权重与证据 Model |', '|---|---|---|---|']
        ordered = sorted(group, key=lambda r: (list(TIERS).index(r['resource_evidence']),
                                                -int(r['year']), venue(r), r['title']))
        lines.extend(map(paper_row, ordered))
        lines.append('')
    return '\n'.join(lines).rstrip() + '\n'


def homepage(rows, cn):
    counts = Counter((r['resource_evidence'], venue_kind(r)) for r in rows)
    by_kind = Counter(venue_kind(r) for r in rows)
    files = tier_counts(r for r in rows if selected(r))
    confidence = ['| 复现置信度 | 会议 | 期刊 | 分档依据 |' if cn else
                  '| Confidence | Conf. | Journal | Evidence |', '|---|---:|---:|---|']
    for tier, (slug, icon, en, zh, desc_en, desc_zh) in TIERS.items():
        path = f'guides/{slug}.md'
        total = sum(counts[tier, k] for k in KINDS)
        name = f'{zh} · {total} 篇' if cn else f'{en} · {total}'
        cells = [f'{icon} **[{name}]({path})**']
        cells.extend(marked_count(counts[tier, k], f'{path}#{v[1]}') for k, v in KINDS.items())
        cells.append(desc_zh if cn else desc_en)
        confidence.append('| ' + ' | '.join(cells) + ' |')

    venues = []
    shortcuts = {'conferences': 'CVPR ICCV ECCV NeurIPS ICRA IROS',
                 'journals': 'TPAMI IJCV TIP TCSVT TRO RAL'}
    for k, names in shortcuts.items():
        links = []
        for name in names.split():
            n = sum(venue(r) == name for r in rows)
            if n:
                title = venue_name(name)
                links.append(f'[{title} {n}](venues/{k}.md#{anchor(title)})')
        all_label = ('全部会议' if k == 'conferences' else '全部期刊') if cn else 'All ' + k
        links.append(f'**[{all_label} →](venues/{k}.md)**')
        venues.append(f'**{KINDS[k][cn]}**　' + ' · '.join(links))

    topics = ['| 主方向 | 总数 | 🟢 高 | 🟡 中 | 🔴 低 |' if cn else
              '| Main track | Total | 🟢 High | 🟡 Medium | 🔴 Low |', '|---|---:|---:|---:|---:|']
    for k, v in TOPICS.items():
        path = f'topics/{v[2]}.md'
        dist = tier_counts(r for r in rows if r['topic'] == k)
        cells = [f'[{k} · {v[cn]}]({path})', str(sum(dist.values()))]
        cells.extend(marked_count(dist[t], f'{path}#{labels[3]}') for t, labels in TIERS.items())
        topics.append('| ' + ' | '.join(cells) + ' |')
    years = Counter(r['year'] for r in rows)
    year_links = ' · '.join(f'[{y} ({years[y]})](years/{y}.md)' for y in sorted(years, reverse=True))
    lenses = ' · '.join(f'[{v[cn]} ({sum(k in lens(r) for r in rows)})](topics/{k}.md)' for k, v in LENSES.items())
    tpl = (ROOT / 'templates' / ('cn.md' if cn else 'en.md')).read_text()
    return tpl.format(total=len(rows), period=f'{min(years)}–{max(years)}', **by_kind,
                      confidence='\n'.join(confidence), venues='\n\n'.join(venues), topics='\n'.join(topics),
                      years=year_links, lenses=lenses, sources=sum(r['code_status'] == 'source' for r in rows),
                      verified=sum(files.values()), strong_files=files['strong'], medium_files=files['source'],
                      day=max(r['reviewed'] for r in rows))


def render(rows):
    output = {}
    for k, (en, zh, slug) in TOPICS.items():
        output[f'topics/{slug}.md'] = page(zh + ' · ' + en, [r for r in rows if r['topic'] == k])
    for k, (en, zh, _) in LENSES.items():
        output[f'topics/{k}.md'] = page(zh + ' · ' + en, [r for r in rows if k in lens(r)],
                                       '按标题关键词匹配，专题可以重叠。Title matches only. Topics may overlap.')
    for year in sorted({r['year'] for r in rows}, reverse=True):
        output[f'years/{year}.md'] = page(year, [r for r in rows if r['year'] == year])
    for k, (slug, icon, en, zh, desc_en, desc_zh) in TIERS.items():
        output[f'guides/{slug}.md'] = page(f'{icon} {zh} · {en} confidence',
                                          [r for r in rows if r['resource_evidence'] == k],
                                          desc_zh + ' ' + desc_en, 'kind')
    for k, (en, zh) in KINDS.items():
        output[f'venues/{k}.md'] = page(f'OCC {zh} · {en}', [r for r in rows if venue_kind(r) == k],
                                        '各来源内先按复现置信度，再按年份倒序排列。Sorted by confidence, then newest first.', 'venue')
    output['guides/files.md'] = page('权重文件 · Model files', [r for r in rows if selected(r)],
                                     '仅核查代表性文件，使用前请核对适用范围。Includes restricted variants.')
    output['guides/follow-up.md'] = page('权重待补 · Weights to revisit',
                                         [r for r in rows if r['code_status'] == 'source' and not ready(r) and r['weights_status'] != 'n/a'],
                                         '已找到源码，仍需补充权重或核对版本与组件。Check the model link, version and dependencies.')
    output['README.md'] = homepage(rows, True)
    output['README.en.md'] = homepage(rows, False)
    # Keep previously shared Chinese links working.
    output['README.zh-CN.md']=output['README.md']
    data=json.dumps([dict(r,tags=lens(r)) for r in rows],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    output['index.html']=(ROOT/'templates/explorer.html').read_text().replace('__DATA__',data)
    return output
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true',help='Verify the current files without writing them')
    args=parser.parse_args()
    with (ROOT/'data/papers.csv').open(encoding='utf-8',newline='') as fp:rows=list(csv.DictReader(fp))
    validate(rows)
    views=render(rows)
    for path,body in views.items():
        p=ROOT/path
        if args.check:
            if not p.is_file() or p.read_text()!=body:raise SystemExit('Rebuild '+path)
        else:
            p.parent.mkdir(exist_ok=True,parents=True);p.write_text(body)

    # Verify links against generated views, including intra-page sections on a fresh build.
    for path, body in views.items():
        if not path.endswith('.md'):
            continue
        for ref in re.findall(r'\]\(([^<)][^)]*)\)', body):
            if ref.startswith('https://'):
                continue
            name, _, fragment = ref.partition('#')
            target = (ROOT / path).parent / name if name else ROOT / path
            key = target.resolve().relative_to(ROOT).as_posix()
            assert key in views or target.is_file(), (path, ref)
            if fragment:
                content = views[key] if key in views else target.read_text()
                headings = re.findall(r'^## (.+)$', content, re.M)
                assert sum(anchor(h) == fragment for h in headings) == 1, (path, ref)
    print(len(rows),'papers,',len(views),'views. Data checks passed.')
if __name__=='__main__':main()
