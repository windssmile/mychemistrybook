"""复算本轮关键算例并检查构建后站内链接；先运行 zensical build --clean。"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import math
import re

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / 'content/chapters'
checks = []


def check(name, actual, expected, rel=1e-3):
    assert math.isclose(actual, expected, rel_tol=rel, abs_tol=1e-12), (name, actual, expected)
    checks.append((name, actual))


check('硫酸铵摩尔质量', 2*14.01+8*1.008+32.06+4*16.00, 132.144)
check('限量反应剩余质量', 8-.05*100.1, 2.995)
check('BCC密度', 2*55.8/(6.02214076e23*(287e-10)**3), 7.839)
check('FCC密度', 4*107.9/(6.022e23*(4.08e-8)**3), 10.5526)
check('Arrhenius活化能kJ/mol', 8.314*math.log(5)/(1/300-1/330)/1000, 44.15686)
for ka, c, answer in [(1.8e-5,.1,2.875277),(.001,.1,2.021706)]:
    x=2*ka*c/(ka+math.sqrt(ka*ka+4*ka*c))
    check('弱酸二次解pH', -math.log10(x), answer)
check('弱酸盐pH', 14+math.log10(math.sqrt(1e-14/1.8e-5*.1)), 8.872364)
check('H2SO4二次解pH', -math.log10(.01+(-.02+math.sqrt(.0008))/2), 1.849485)
check('升温与相变kJ', (.378+6.01+7.524+40.7+.360), 54.972)
check('熵变J/mol/K', 2*256.8-2*248.2-205.2, -188)
check('Cu氨总常数', 1.78e4*2.30e3*9.77e2*63.1, 2.52386e12)
check('Ti吸收kJ/mol', 20300*.0119627, 242.843)
check('AgCl电势反求Ksp', 10**(-(.7996-.22233)/.05916), 1.746e-10, .002)
check('CuI歧化K', 10**((.521-.153)/.05916), 1.66e6, .01)
check('HgI歧化K', 10**((.7973-.92)/.05916), .00843, .01)
check('Sn反应K', 10**(2*.620/.05916), 9.1e20, .01)
check('Co条件电势', 1.82-.05916*28, .16352)
check('Eyring倍率', math.exp(5700/(8.314*298)), 9.98, .002)
ka=[10**-x for x in [2,2.67,6.16,10.26]]
for ph, expected in [(5,2.22e-4),(10,2.512e-7)]:
    h=10**-ph; k1,k2,k3,k4=ka
    alpha=math.prod(ka)/(h**4+k1*h**3+k1*k2*h*h+k1*k2*k3*h+math.prod(ka))
    kp=10**10.65*alpha; c=.001; x=2*c/(1+math.sqrt(1+4*kp*c))
    check(f'EDTA pH{ph}自由Ca', x, expected, .002)
    check(f'EDTA pH{ph}平衡回代',kp*x*x,c-x)
for ph,expected in [(9,.001915),(11,.004902)]:
    f=1/(1+10**(9.25-ph)); b=math.sqrt(1.8e-10*1.7e7)*f
    s=.1*b/(1+2*b)
    check(f'AgCl pH{ph}溶解度',s,expected)
    check(f'AgCl pH{ph}守恒',(.1-2*s)+2*s,.1)

def fit(xs,ys):
    xm=sum(xs)/len(xs);ym=sum(ys)/len(ys)
    b=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/sum((x-xm)**2 for x in xs)
    return ym-b*xm,b

a,b=fit(list(range(7)),[.003,.106,.207,.301,.392,.474,.549])
check('校准截距',a,.016107143);check('校准斜率',b,.091392857)
a,b=fit([0,1,2,3,4],[.002,.101,.203,.410,.402]);check('迁移全点斜率',b,.1109)
a,b=fit([0,1,2,4],[.002,.101,.203,.402]);check('迁移排除点斜率',b,.100114286)
check('相对标准不确定度',math.sqrt(.01**2+.02**2+.005**2),.02291288)
units=[p for p in CHAPTERS.glob('*/*.md') if re.match(r'\d\d-\d\d-',p.name)]
assert len(units)==96, len(units)

class Page(HTMLParser):
    def __init__(self,path):
        super().__init__();self.ids=set();self.links=[];self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and a.get('href'):self.links.append(a['href'])

site=ROOT/'site'
assert (site/'index.html').exists(), '先构建站点'
pages={p:Page(p) for p in site.rglob('*.html')}
errors=[]; count=0
for p,page in pages.items():
    for href in page.links:
        u=urlparse(href)
        if u.scheme or u.netloc:continue
        target=(site/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)).resolve() if u.path else p
        if target.is_dir():target=target/'index.html'
        count+=1
        if not target.exists():errors.append((str(p),href,'file'))
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
            # 模板404页本身没有正文跳转锚点，不属于书稿内容。
            if p==site/'404.html' and href=='#__skip':continue
            errors.append((str(p),href,'anchor'))
assert not errors, errors
for name,value in checks:print(f'{name}: {value:.9g}')
print(f'PASS: {len(checks)} numerical checks; {len(units)} core units; {len(pages)} HTML pages; {count} local links')
