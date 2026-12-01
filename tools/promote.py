"""승인: 미리보기(preview/) 내용을 실제 게시(live/)로 옮깁니다.
사용: python3 tools/promote.py ko/56 gl/60   (또는 all)
옮긴 뒤 git commit · push 하면 1분 안팎으로 아임웹 페이지에 반영됩니다."""
import sys,os,json,shutil,filecmp
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids=[p['id'] for p in json.load(open(os.path.join(R,'pages.json'),encoding='utf-8'))]
want=ids if sys.argv[1:]==['all'] else sys.argv[1:]
for i in want:
    if i not in ids: sys.exit(f'모르는 페이지: {i}')
    a,b=os.path.join(R,'preview',i+'.html'),os.path.join(R,'live',i+'.html')
    if filecmp.cmp(a,b,shallow=False): print(i,'변경 없음'); continue
    shutil.copyfile(a,b); print(i,'승인 → live')
