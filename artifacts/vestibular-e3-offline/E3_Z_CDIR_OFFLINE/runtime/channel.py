"""Small HTTPS adapter. No launch, publication, object deletion or inherited storage slots."""
import http.client
import re
import time
import urllib.request
import urllib.error
from urllib.parse import parse_qs,urlsplit
from xml.etree import ElementTree
from bridge import require, meta, LIMIT, journal
import inherited as vc

PREFIX='gpt/thermal-g3/v6/2026-12-14/vestibular-e/e3-z-cdir-g270-v1/'
FOLDERS=('01_f',)
SLOTS=2048
PARTS=48

def batch_keys():
    names=[f'block-{i:06}.bin' for i in range(SLOTS)]
    names+=['transport.bin','admission.json']+[f'meta-{i:06}.bin' for i in range(PARTS)]+['INDEX.json']
    return ([PREFIX+'00_storage_probe/'+n for n in ('block-000000.bin','meta-000000.bin','INDEX.json')]
            +[PREFIX+folder+'/'+name for folder in FOLDERS for name in names])

class Pending(Exception):
    pass

def policy(status,code):
    if status in (401,403) and code is None:
        return 'proxy'
    if (status in (None,408,425,429) or (status and 500<=status<=599)
        or (status==404 and code=='NoSuchKey')):
        return 'temporary'
    return 'review'

def extension(prefix,start,end):
    require(prefix in [PREFIX+d+'/' for d in FOLDERS] and SLOTS<=start<end,'extension range')
    return [prefix+f'block-{i:06}.bin' for i in range(start,end)]

class Channel:
    def __init__(self, signed, binding, logpath):
        prefix=binding['prefix']
        require(prefix in [PREFIX+d+'/' for d in FOLDERS] and binding['slots']==SLOTS,'run scope')
        self.binding=binding
        self.logpath=logpath
        self.keys=[prefix+f'block-{i:06}.bin' for i in range(SLOTS)]
        self.allowed=set(batch_keys())
        self.objects=vc.read_objects(signed)
        extra=len(self.objects)-len(self.allowed)
        require(extra>=0 and extra%1024==0,'incomplete slot extension')
        if extra>0:
            added=extension(prefix,SLOTS,SLOTS+extra)
            self.keys.extend(added)
            self.allowed.update(added)
        require(self.allowed==set(self.objects),'signature key set')
        signatures=set()
        self.expiry=float('inf')
        for k in self.allowed:
            for method in ('GET','PUT'):
                q=parse_qs(urlsplit(self.link(k,method)).query)
                signatures.add(q['q-signature'][0])
                for name in ('q-key-time','q-sign-time'):
                    self.expiry=min(self.expiry,int(q[name][0].split(';')[1]))
        require(len(signatures)==2*len(self.allowed),'duplicate signature')

    def link(self,k,method):
        require(k in self.allowed and method in ('GET','PUT'),'unbound destination')
        url=self.objects[k][method.lower()]
        u=urlsplit(url)
        require(url.partition('?')[0]=='https://'+vc.HOST+'/'+k and not u.fragment,'wrong signed destination')
        q=parse_qs(u.query)
        require(q.get('q-sign-algorithm')==['sha1'] and q.get('q-header-list')==['host'] and
                len(q.get('q-signature',[]))==1 and re.fullmatch('[a-f0-9]{40}',q['q-signature'][0]),'signature format')
        for field in ('q-key-time','q-sign-time'):
            require(len(q[field])==1,'signature period')
            a,b=map(int,q[field][0].split(';'))
            if not a<=time.time()<b: raise Pending('signature expired')
        return url

    def request(self,k,method,data=None):
        headers={'x-cos-forbid-overwrite':'true'} if method=='PUT' else {}
        req=urllib.request.Request(self.link(k,method),method=method,data=data,headers=headers)
        code=rid=None
        body=b''
        try:
            try:
                reply=urllib.request.build_opener(vc.NoRedirect).open(req,timeout=60)
            except urllib.error.HTTPError as e:
                reply=e
            with reply:
                status=reply.code
                rid=reply.headers.get('x-cos-request-id')
                body=reply.read(LIMIT+1)
                require(len(body)<=LIMIT,'remote oversize')
                if getattr(reply,'length',0):
                    raise http.client.IncompleteRead(body)
                if status>=400 and len(body)<65536 and b'<!DOCTYPE' not in body.upper():
                    try:
                        xml=ElementTree.fromstring(body)
                        if xml.tag=='Error':
                            code=xml.findtext('Code') or 'UnknownError'
                    except ElementTree.ParseError:
                        pass
        except (OSError,http.client.HTTPException):
            status=None
        journal(self.logpath,method=method,key=k,status=status,code=code,request=rid)
        return status,code,body

    def transfer(self,k,expected,data=None):
        require(k.startswith(self.binding['prefix']) or k.startswith(PREFIX+'00_storage_probe/'),'cross-case access')
        short=iter((15,45,120))
        long=iter((300,600,900))
        confirmed=False
        while True:
            status,code,b=self.request(k,'GET')
            if status==200:
                require(meta(b)==expected and (data is None or b==data),'remote identity mismatch')
                return b
            if status==404 and code=='NoSuchKey' and data is not None and not confirmed:
                status,code,_=self.request(k,'PUT',data)
                if status in (200,409):
                    confirmed=True
                    continue
            retry=policy(status,code)
            if retry=='proxy':
                delay=next(short,None)
            elif retry=='temporary':
                delay=next(long,None)
            else:
                raise Pending('review COS response')
            if delay is None:
                raise Pending('retry budget exhausted')
            journal(self.logpath,key=k,next='GET',wait_seconds=delay)
            time.sleep(delay)

    def put_verified(self,i,data):
        require(0<len(data)<=LIMIT,'object length')
        k=self.keys[i]
        return k,self.transfer(k,meta(data),data)

    def fetch(self,i,key,expected):
        require(key==self.keys[i],'wrong receipt key')
        return self.transfer(key,expected)
