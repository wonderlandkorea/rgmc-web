"""아임웹에 처음 한 번만 붙여 넣는 '설치 코드'를 만듭니다.
사용: python3 tools/build_install.py https://OWNER.github.io/rgmc-web/ [출력폴더]
- 각 코드 = 감추기 스타일 + <div class="rgmc-live" data-rgmc="ko/56"> + 지금 승인된 내용(스냅숏) + </div> + 로더
- 스냅숏은 로더가 못 불러올 때(인터넷 차단 등)와 네이버처럼 스크립트를 실행하지 않는 검색엔진용입니다."""
import sys,os,json,subprocess,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base=sys.argv[1].rstrip('/')+'/'
out=sys.argv[2] if len(sys.argv)>2 else os.path.join(R,'install')
os.makedirs(out,exist_ok=True)
mini=os.path.join(R,'tools','loader.min.js')
src=os.path.join(R,'tools','loader.js')
if not os.path.exists(mini) or os.path.getmtime(mini)<os.path.getmtime(src):
    js=subprocess.run(['npx','--yes','terser@5',src,'-c','-m','--comments','false'],capture_output=True,text=True,check=True).stdout.strip()
    open(mini,'w',encoding='utf-8').write(js)
js=open(mini,encoding='utf-8').read().replace('__BASE__',base)
STYLE='<style>.rgmc-live:not(.rgmc-on){visibility:hidden;animation:rgmc-show 0s 4s forwards}@keyframes rgmc-show{to{visibility:visible}}</style>'
pages=json.load(open(os.path.join(R,'pages.json'),encoding='utf-8'))
res={}
for p in pages:
    frag=open(os.path.join(R,'live',p['id']+'.html'),encoding='utf-8').read().replace('__RGMC_BASE__',base)
    head=f"<!-- RGMC 자동 업데이트 위젯 · {p['id']} · {p['page']} · 이 코드는 처음 한 번만 붙여 넣습니다. 이후 내용은 승인하면 자동으로 바뀝니다. -->\n"
    code=head+STYLE+'\n<div class="rgmc-live" data-rgmc="'+p['id']+'">\n'+frag+'\n</div>\n<script>'+js+'</script>\n'
    fn=os.path.join(out,p['id'].replace('/','-')+'.html')
    open(fn,'w',encoding='utf-8').write(code); res[p['id']]=code
    print(p['id'],len(code.encode()))
json.dump(res,open(os.path.join(out,'_all.json'),'w',encoding='utf-8'),ensure_ascii=False)
