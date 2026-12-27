"""Builds <show>/feed.xml from <show>/show.json for every show in this repository.
An episode goes in the feed once its "release" time has passed. "release": null means it is waiting for a date.
"date" is the day it first came out years ago. Usage: python3 build_feed.py [show]"""
import json,sys,glob,os,datetime
from email.utils import format_datetime
from xml.sax.saxutils import escape as x, quoteattr as q
BASE='https://snapshoty19.github.io/podcast-feeds'
def build(slug):
    s=json.load(open(f'{slug}/show.json',encoding='utf-8'));assert s['owner_email'],'owner_email is needed before the feed can go out'
    now=datetime.datetime.now(datetime.timezone.utc);when=lambda e:datetime.datetime.fromisoformat(e['release'])
    ep=sorted((e for e in s['episodes'] if e.get('release') and when(e)<=now),key=when)
    if not ep: print(slug,'nothing released yet');return
    o=['<?xml version="1.0" encoding="UTF-8"?>','<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom">','<channel>',
     f"<title>{x(s['title'])}</title>",f'<link>{BASE}/{slug}/</link>',f'<atom:link href="{BASE}/{slug}/feed.xml" rel="self" type="application/rss+xml"/>','<language>en-us</language>',
     f"<description>{x(s['description'])}</description>",f"<itunes:author>{x(s['author'])}</itunes:author>",f"<itunes:owner><itunes:name>{x(s['author'])}</itunes:name><itunes:email>{x(s['owner_email'])}</itunes:email></itunes:owner>",
     f'<itunes:image href="{BASE}/{slug}/cover.jpg"/>',f"<itunes:category text={q(s['category'])}/>",'<itunes:explicit>true</itunes:explicit>','<itunes:type>episodic</itunes:type>']
    for e in reversed(ep):
        d=when(e);h=x(e['description'].strip()).replace('\n','<br/>\n')
        o+=['<item>',f"<title>{x(e['title'])}</title>",f"<guid isPermaLink=\"false\">{e['id']}</guid>",f'<pubDate>{format_datetime(d)}</pubDate>',
         f"<enclosure url=\"https://archive.org/download/{e['id']}/{e['file']}\" length=\"{e['bytes']}\" type=\"audio/mpeg\"/>",f"<itunes:duration>{e['seconds']}</itunes:duration>",
         '<itunes:explicit>true</itunes:explicit>','<itunes:episodeType>full</itunes:episodeType>',f"<description>{x(h)}</description>",f"<content:encoded><![CDATA[{h}]]></content:encoded>",'</item>']
    open(f'{slug}/feed.xml','w',encoding='utf-8').write('\n'.join(o+['</channel>','</rss>',''])) ;print(slug,len(ep),'episodes')
if __name__=='__main__':
    for s in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob('*/show.json')): build(s)
