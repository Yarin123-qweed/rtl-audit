"""Local HTML checks for right-to-left websites."""
from html.parser import HTMLParser
import re

RTL = re.compile(r'[\u0590-\u08ff]')
class Auditor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.issues=[]; self.html=None; self.rtl=False; self.ids=set(); self.labels=set(); self.inputs=[]; self.hidden=0
        self.implicit_label = False
    def issue(self, code, message, line=None):
        self.issues.append({'code':code,'line':line or self.getpos()[0],'message':message})
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); line=self.getpos()[0]
        if tag=='html': self.html=a
        if tag in ('script','style'): self.hidden+=1
        if 'dir' in a and a['dir'] not in ('rtl','ltr','auto'): self.issue('DIR_INVALID','Invalid dir attribute.')
        if a.get('id'):
            if a['id'] in self.ids: self.issue('DUPLICATE_ID','Duplicate element ID.')
            self.ids.add(a['id'])
        if tag=='img' and 'alt' not in a: self.issue('IMG_ALT','Image has no alt attribute.')
        if tag == 'label':
            self.implicit_label = 'for' not in a
            if a.get('for'):
                self.labels.add(a['for'])
        if tag in ('button', 'meter', 'output', 'progress', 'select', 'textarea'):
            self.implicit_label = False
        if tag == 'input':
            kind = (a.get('type') or 'text').lower()
            if kind != 'hidden':
                if not self.implicit_label and kind not in ('submit', 'button', 'reset', 'image'):
                    self.inputs.append((a, line))
                self.implicit_label = False
    def handle_endtag(self,tag):
        if tag == 'label':
            self.implicit_label = False
        if tag in ('script','style'): self.hidden=max(0,self.hidden-1)
    def handle_data(self,data):
        if not self.hidden and RTL.search(data): self.rtl=True
    def finish(self):
        a=self.html or {}
        if not a.get('lang'): self.issue('HTML_LANG','Declare the document language on html.',1)
        if self.rtl and a.get('dir') not in ('rtl','auto'): self.issue('RTL_ROOT','RTL text detected; review document direction (mixed-language pages may be intentional).',1)
        for a,line in self.inputs:
            if not (a.get('aria-label') or a.get('aria-labelledby') or a.get('id') in self.labels): self.issue('INPUT_LABEL_REVIEW','Review input: no matching label or ARIA label found.',line)
        return sorted(self.issues,key=lambda x:(x['line'],x['code']))

def audit(html):
    parser=Auditor(); parser.feed(html); parser.close(); return parser.finish()
