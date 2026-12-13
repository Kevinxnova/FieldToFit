"""Topic publication, reviewed dates and client checkpoints on disposable SQLite."""
import hashlib
import json

from bs4 import BeautifulSoup
from test_knowledge import client
from test_search_pages import site
from test_content_workspace import call, make, migrate, publish, valid
from test_mcp_reading import call as rpc


def read(client, name, **args):
    result = rpc(client, name, **args)
    assert not result['isError'], result
    return result['structuredContent']


def test_science_lifecycle(site):
    migrate(site)
    ids = []
    def poll(**args):
        return read(site, 'curated_changes', scope='ai-science', limit=1, **args)
    baseline = poll()['resume_cursor']
    for num in range(4):
        ident, _ = make(site, 'news')
        valid(site, 'news', ident)
        draft = call(site, '/content/news/'+ident, method='get').json
        item = draft['draft']
        item.update(organization='OpenAI', source_published_at=f'2025-02-0{num+1}')
        item['ai_science'] = dict(field='physics' if num else 'math', question='An isolated question?',
            contribution='Author contribution', method='Symbolic method', verification='Checked by recursion',
            limits='Special conditions', status='Preprint', source_id=item['sources'][0]['id'],
            locator='Equation 39', previous_id=ids[-1] if ids else '')
        assert call(site,'/content/news/'+ident,draft,'patch').status_code==200
        assert ident not in [i['id'] for i in read(site,'curated_news',topic='ai-science')['items']]
        publish(site,'news',ident)
        ids.append(ident)
    for prefix, lang in [('', 'zh'),('/en','en')]:
        home = BeautifulSoup(site.get(prefix+'/for-you').data,'html.parser')
        module = home.select_one('#ai-science')
        assert module.find_previous('section')['id']=='technical-evolution-maps'
        assert module.find_next_sibling('section')['id']=='llm-evolution'
        assert [a['href'].split('/')[-1] for a in module.select('h3 a')]==ids[:0:-1]
        boot = json.loads(home.select_one('#fieldtofit-reading').string)['data']
        public = site.get('/api/v1/platform/news', query_string={'lang': lang, 'topic': 'ai-science'}).json
        assert public == read(site, 'curated_news', topic='ai-science', lang=lang)
        assert boot['news']['revision'] == public['revision']
        assert boot['home_preview']['ai_science'] == [i['id'] for i in public['items'][:3]]
        assert 'INTERNAL-SECRET' not in json.dumps(public)
        result = read(site,'curated_news',topic='ai-science',since='2025-02-03',lang=lang)
        assert [i['id'] for i in result['items']]==ids[:1:-1]
        summary=read(site,'curated_news',topic='ai-science',response_mode='summary',page_size=1,lang=lang)['items'][0]
        assert summary['detail_url'].endswith(prefix+'/news/'+ids[-1])
        assert summary['source_url'] and summary['reading']['arguments']['topic']=='ai-science'
        assert summary['previous_id'] == ids[-2]
        for ident in (summary['id'], summary['previous_id']):
            params = {'lang': lang, 'topic': 'ai-science', 'id': ident, 'revision': public['revision']}
            record = site.get('/api/v1/platform/news', query_string=params).json
            chunk = read(site, 'curated_news', **params, response_mode='chunk')
            encoded = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
            assert chunk['content_hash'] == hashlib.sha256(encoded).hexdigest()
        article=site.get(prefix+'/news/'+ids[-1])
        assert 'Checked by recursion' in article.text
        archive=BeautifulSoup(site.get(prefix+'/for-you/ai-science?field=math').data,'html.parser')
        assert len(archive.select('#ai-science article'))==1
    page=poll(cursor=baseline)
    changes=[]
    while True:
        changes.extend(page['items'])
        if not page['has_more']:break
        page=poll(cursor=page['next_cursor'])
    assert {e['id'] for e in changes if e['kind']=='added'}==set(ids)
    cursor=page['resume_cursor']
    assert poll(cursor=cursor)['items']==[]
    # Remove the previous study from topic membership; its successor loses the link.
    draft=call(site,'/content/news/'+ids[-2],method='get').json
    draft['draft'].pop('ai_science')
    assert call(site,'/content/news/'+ids[-2],draft,'patch').status_code==200
    publish(site,'news',ids[-2])
    page=poll(cursor=cursor)
    events=page['items']+poll(cursor=page['next_cursor'])['items']
    assert {(e['kind'],e['id']) for e in events}=={('updated',ids[-1]),('removed',ids[-2])}
    assert next(e for e in events if e['kind']=='removed')=={'id':ids[-2],'kind':'removed'}
    result=read(site,'curated_news',id=ids[-1],topic='ai-science')
    assert result['items'][0]['ai_science']['previous_id']==''
    # During pagination a withdrawal invalidates the old window. A fresh baseline
    # can replace the cache, and a completed checkpoint still reports the tombstone.
    first=poll()
    checkpoint=page['next_cursor']
    checkpoint=poll(cursor=checkpoint)['resume_cursor']
    cur=call(site,'/content/news/'+ids[-1],method='get').json
    assert call(site,'/content/news/'+ids[-1]+'/withdraw',
                {'draft_version':cur['draft_version'],'reason':'Isolated withdrawal'}).status_code==200
    assert rpc(site,'curated_changes',scope='ai-science',limit=1,cursor=first['next_cursor'])['isError']
    assert poll(cursor=checkpoint)['items']==[{'id':ids[-1],'kind':'removed'}]
    assert rpc(site,'curated_news',topic='ai-science',id=ids[-1])['isError']
    for prefix, lang in [('', 'zh'), ('/en', 'en')]:
        assert site.get('/api/v1/platform/news', query_string={'lang': lang, 'topic': 'ai-science', 'id': ids[-1]}).status_code == 404
        assert site.get(prefix+'/news/'+ids[-1]).status_code in (404, 410)
        fresh = site.get('/api/v1/platform/reading', query_string={'view': 'home', 'lang': lang}).json
        assert ids[-1] not in fresh['home_preview']['ai_science']
        stale = rpc(site, 'curated_news', topic='ai-science', lang=lang, revision=public['revision'])
        assert stale['isError'] and stale['structuredContent']['code'] == 'news_revision_changed'
    from backend.db import get_db
    with get_db() as db:
        db.execute("UPDATE knowledge_read_snapshots SET expires_at='2000-01-01' WHERE id=?", (checkpoint.split(':')[0],))
    assert rpc(site,'curated_changes',scope='ai-science',limit=1,cursor=checkpoint)['isError']
    assert poll()['mode']=='full'
