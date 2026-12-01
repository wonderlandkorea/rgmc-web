"""승인 대기 목록: preview/ 와 live/ 가 다른 페이지를 보여 줍니다."""
import os,json,filecmp
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in json.load(open(os.path.join(R,'pages.json'),encoding='utf-8')):
    same=filecmp.cmp(os.path.join(R,'preview',p['id']+'.html'),os.path.join(R,'live',p['id']+'.html'),shallow=False)
    print(('  ' if same else '▶ ')+p['id'].ljust(8),p['page'],'' if same else '· 승인 대기')
