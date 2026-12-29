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
def heading(k):
    return ' · '.join(TOPICS[k][:2])
def count(rs):
    return len(rs), sum(r['code_status']=='source' for r in rs),sum(map(selected,rs))
def indexrow(label,rs):
    return '| '+label+' | '+' | '.join(map(str,count(rs)))+' |'
def page(label,rs,intro=''):
    lines=['# '+label,'','[中文首页](../README.md) · [English](../README.en.md) · [Evidence guide](../guides/evidence.md) · [CSV](../data/papers.csv)','',intro,'']
    nt,ns,nf=count(rs)
    lines += [f'**{nt} papers** · {ns} with an identified implementation · {nf} with a file check','',
        'A file check covers one representative artifact. Check version and modality before use. Some model links initiate downloads.','']
    for year in sorted({r['year'] for r in rs},reverse=True):
        group=sorted([r for r in rs if r['year']==year],key=lambda r:(not ready(r),not selected(r),r['code_status']!='source',r['venue'],r['title']))
        lines += [f'## {year} · {len(group)}','','| Paper | Venue | Code or project | Model | File evidence |','|---|---|---|---|---|']
        for r in group:
            def cell(s):return s.replace('|','&#124;').replace('[','&#91;').replace(']','&#93;')
            title=link(cell(r['title']),r['paper'])
            title+=f"<br><sub>{r['id']}</sub>"
            if r['note']:title+=f" <sub>· {cell(r['note'])}</sub>"
            code=link(r['code_status'],r['project'])
            if r['entry']:code+=' · '+link('file',r['entry'])
            model=link(r['weights_status'],r['weights'])
            evidence=link(r['file_check'] if selected(r) else ('source note' if r['source'] else '—'),r['source'])
            lines.append(f"| {title} | {r['venue']} | {code} | {model} | {evidence} |")
        lines.append('')
    return '\n'.join(lines)
def render(rows):
    output={}
    for k,(en,zh,slug) in TOPICS.items():
        output[f'topics/{slug}.md']=page(heading(k),[r for r in rows if r['topic']==k])
    for k,(en,zh,rule) in LENSES.items():
        output[f'topics/{k}.md']=page(en+' · '+zh,[r for r in rows if k in lens(r)],'Title matches only. Topics can overlap and some relevant papers use other terms.')
    for year in sorted({r['year'] for r in rows},reverse=True):
        output[f'years/{year}.md']=page(year,[r for r in rows if r['year']==year])
    strong=[r for r in rows if r['resource_evidence']=='strong']
    output['guides/strong.md']=page('Strong resource evidence · 优先复核',strong,'Implementation, identifiable repository license and a representative file check. Confirm model terms and runtime dependencies individually.')
    output['guides/files.md']=page('Model files · 权重文件',[r for r in rows if selected(r)],'Includes restricted variants. Read the note for each entry.')
    output['guides/follow-up.md']=page('Weights to revisit · 权重待补',[r for r in rows if r['code_status']=='source' and not ready(r) and r['weights_status']!='n/a'],'Papers with an identified implementation that still need a model link, a version check or another component.')
    for cn in [False,True]:
        tpl=(ROOT/'templates'/('cn.md' if cn else 'en.md')).read_text()
        h='| 方向 | 论文 | 公开实现 | 文件已核 |\n|---|---:|---:|---:|' if cn else '| Track | Papers | Source identified | File checked |\n|---|---:|---:|---:|'
        topic=[h];extra=[]
        for k,v in TOPICS.items():
            topic.append(indexrow(f"[{k} · {v[cn]}](topics/{v[2]}.md)",[r for r in rows if r['topic']==k]))
        for k,v in LENSES.items():
            extra.append(f'[{v[cn]}](topics/{k}.md) ({sum(k in lens(r) for r in rows)})')
        year=' · '.join(f'[{y}](years/{y}.md) ({n})' for y,n in sorted(Counter(r['year'] for r in rows).items(),reverse=True))
        nt,ns,nf=count(rows)
        fields=dict(strong=len(strong),topics='\n'.join(topic),lenses=' · '.join(extra),years=year,total=nt,sources=ns,verified=nf,day=max(r['reviewed'] for r in rows))
        output['README.md' if cn else 'README.en.md']=tpl.format(**fields)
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
        if path.endswith('.md'):
            for ref in re.findall(r'\]\(([^<)#][^)]*)\)',body):
                if not ref.startswith(('https://','#')):assert (p.parent/ref.split('#')[0]).is_file() or (p.parent/ref).resolve().relative_to(ROOT).as_posix() in views,(path,ref)
    print(len(rows),'papers,',len(views),'views. Data checks passed.')
if __name__=='__main__':main()
