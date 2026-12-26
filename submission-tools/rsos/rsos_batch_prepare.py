#!/usr/bin/env python3
"""RSOS / ScholarOne offline submission preflight, v1.0 (2026-12-26).
No network, credentials, browser automation, submission, deletion or payment.
Only explicitly listed files are copied. The journal's configured ZIP option
must be confirmed before using --zip-confirmed. Python 3.10+ standard library.
"""
from __future__ import annotations
import argparse,csv,hashlib,json,os,re,shutil,subprocess,sys,zipfile
from datetime import datetime,timezone
from pathlib import Path
from xml.sax.saxutils import escape
from xml.etree import ElementTree as ET

ROLES={
 "Main Document":{".pdf",".doc",".docx",".tex"},
 "Figure":{".png",".jpg",".jpeg",".tif",".tiff",".eps"},
 "Table":{".docx",".doc",".xlsx",".xls",".csv"},
 "Electronic supplementary material (ESM)":{".pdf",".docx",".doc",".csv",".txt",".xlsx",".xls",".png",".jpg",".jpeg",".mp4"},
 "Waiver request document":{".pdf"},
}
NAMES=re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.() -]*$')
XMLNS="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
def now():return datetime.now(timezone.utc).isoformat()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
 return h.hexdigest()
def write_json(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def write_csv(p,fields,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def read_csv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def read_table(p):
 with p.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.reader(f))
 if len(rows)<2 or not rows[0] or any(len(r)!=len(rows[0]) for r in rows):raise ValueError(f"Ragged or empty CSV: {p.name}; check delimiter/encoding.")
 if len(rows)>150 or len(rows[0])>12:raise ValueError(f"{p.name}: too large for a typeset table. Keep complete data as ESM, and explicitly identify a smaller manuscript table.")
 return rows

def make_table_docx(path, rows, caption):
 # Standard OOXML, fixed widths, literal strings. No numeric conversion.
 n=len(rows[0]);wide=n>6 or sum(max(len(row[i]) for row in rows) for i in range(n))>90
 page_w,page_h=(15840,12240) if wide else (12240,15840)
 content_w=page_w-2304
 scores=[max(6,min(40,max(len(r[i]) for r in rows)+2)) for i in range(n)]
 widths=[max(500,int(content_w*x/sum(scores))) for x in scores]
 widths[-1]+=content_w-sum(widths)
 if min(widths)<500:raise ValueError('Table is too wide for reliable rendering; author must split or reformat it.')
 def para(s,bold=False,right=False):
  # Escape text and preserve whitespace. Newlines become explicit Word breaks.
  txt='<w:br/>'.join('<w:t xml:space="preserve">'+escape(x)+'</w:t>' for x in s.split('\n'))
  return '<w:p><w:pPr><w:spacing w:after="30"/><w:jc w:val="'+('right' if right else 'left')+'"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="20"/>'+('<w:b/>' if bold else '')+'</w:rPr>'+txt+'</w:r></w:p>'
 grid=''.join(f'<w:gridCol w:w="{w}"/>' for w in widths)
 body=[]
 for j,row in enumerate(rows):
  cells=[]
  for i,value in enumerate(row):
   shade='<w:shd w:fill="E8EDF3"/>' if j==0 else ''
   cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{widths[i]}" w:type="dxa"/>{shade}<w:vAlign w:val="center"/></w:tcPr>{para(value,j==0,j>0 and i>0)}</w:tc>')
  body.append('<w:tr><w:trPr>'+('<w:tblHeader/>' if j==0 else '')+'<w:cantSplit/></w:trPr>'+''.join(cells)+'</w:tr>')
 borders=''.join(f'<w:{k} w:val="single" w:sz="4" w:color="C9CFD8"/>' for k in ('top','left','bottom','right','insideH','insideV'))
 doc=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="{XMLNS}"><w:body>{para(caption,True)}<w:tbl><w:tblPr><w:tblW w:w="{content_w}" w:type="dxa"/><w:tblLayout w:type="fixed"/><w:tblBorders>{borders}</w:tblBorders></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{"".join(body)}</w:tbl><w:sectPr><w:pgSz w:w="{page_w}" w:h="{page_h}" w:orient="{"landscape" if wide else "portrait"}"/><w:pgMar w:top="1008" w:right="1152" w:bottom="1008" w:left="1152" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr></w:body></w:document>'
 types='<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>'
 rel='<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml',types);z.writestr('_rels/.rels',rel);z.writestr('word/document.xml',doc)
 # Confirm XML round trip, preserving text including signed values and exponents.
 ns={'w':XMLNS}
 with zipfile.ZipFile(path) as z:
  r=ET.fromstring(z.read('word/document.xml'))
  got=[]
  for tr in r.findall('.//w:tbl/w:tr',ns):
   vals=[]
   for tc in tr.findall('w:tc',ns):
    vals.append(''.join(('\n' if k.tag==f'{{{XMLNS}}}br' else (k.text or '')) for k in tc.iter() if k.tag in {f'{{{XMLNS}}}t',f'{{{XMLNS}}}br'}))
   got.append(vals)
 if got!=rows:raise ValueError('Table XML roundtrip mismatch; output must not be uploaded.')
 return wide

def init(args):
 p=Path(args.manifest);p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():raise ValueError('Manifest already exists; no overwrite.')
 write_json(p,{"paper_key":"REPLACE_WITH_UNIQUE_KEY","title":"REPLACE_WITH_EXACT_PAPER_TITLE","figure_count":1,"table_count":1,"batch_slots":10,"total_limit_mb":781.25,"files":[
 {"path":"Main/Manuscript.pdf","designation":"Main Document"},
 {"path":"Figures/Figure_01.png","designation":"Figure","number":1,"caption":"Figure 1. Replace with exact caption.","link_text":"Figure 1"},
 {"path":"Tables/Table_01.csv","designation":"Table","number":1,"caption":"Table 1. Replace with exact caption.","link_text":"Table 1"},
 {"path":"Supplementary/dataset.csv","designation":"Electronic supplementary material (ESM)","title":"Exact dataset title","description":"Describe contents and scope."}
 ]})
 print('Wrote',p,'— edit all placeholders and explicitly list intended files.')

def prepare(args):
 manifest=Path(args.manifest).resolve(); cfg=json.loads(manifest.read_text(encoding='utf-8-sig'))
 if not cfg.get("title") or "REPLACE" in cfg["title"] or not cfg.get("paper_key") or "REPLACE" in cfg["paper_key"]:raise ValueError("Set exact title and unique paper key.")
 base=manifest.parent; out=Path(args.out).resolve()
 if out.exists():raise ValueError("Output directory exists; choose a new directory (no overwrite).")
 files=cfg.get("files",[]);slots=int(cfg.get("batch_slots",10))
 if not 1<=slots<=10:raise ValueError("RSOS observed ten slots; choose 1–10, or adjust downward to the current live form.")
 if sum(x.get("designation")=="Main Document" for x in files)!=1:raise ValueError("Exactly one Main Document required.")
 if sum(x.get("designation")=="Waiver request document" for x in files)>1:raise ValueError("At most one waiver PDF; do not include private evidence without explicit permission.")
 for kind,key in (("Figure","figure_count"),("Table","table_count")):
  nums=sorted(int(x.get("number",0)) for x in files if x.get("designation")==kind)
  if nums!=list(range(1,int(cfg.get(key,0))+1)):raise ValueError(f"{kind} counts/numbering inconsistent: {nums}.")
 # Preflight all explicitly selected inputs before creating any output.
 planned=[]; seen_names=set();seen_digests=set()
 for item in files:
  role=item.get('designation');src=(base/item['path']).resolve()
  if not src.is_relative_to(base) or not src.is_file():raise ValueError(f"Missing or outside manifest folder: {item['path']}")
  if any(z.lower() in {"author_review_only","private","archive","backups","drafts"} for z in src.relative_to(base).parts[:-1]):raise ValueError(f"Excluded author-only/archive source: {item['path']}")
  if role not in ROLES or src.suffix.lower() not in ROLES[role]:raise ValueError(f"Unsupported role/extension: {role} {src.name}. Never rename executable files to evade site security.")
  if not src.stat().st_size or src.stat().st_size>350_000_000:raise ValueError(f"Empty or above 350 MB: {src.name}")
  name=(src.stem+'.docx') if role=='Table' and src.suffix.lower()=='.csv' else src.name
  if not NAMES.fullmatch(name) or len(name)>120:raise ValueError(f"Use simple ASCII filename before preparing: {name}")
  h=digest(src)
  if name.casefold() in seen_names or h in seen_digests:raise ValueError(f"Duplicate filename or identical file bytes: {name}")
  seen_names.add(name.casefold());seen_digests.add(h)
  if role in {'Figure','Table'} and (not item.get('caption') or not item.get('link_text') or re.search(r'["\'<>()]',item['link_text'])):raise ValueError(f"Exact caption and simple link text required for {name}.")
  if role in {'Figure','Table'} and "replace" in item['caption'].lower():raise ValueError(f"Unedited caption placeholder: {name}")
  if role== "Electronic supplementary material (ESM)" and (not item.get('title') or not item.get('description')):raise ValueError(f"ESM title and description required: {name}")
  if role=='Waiver request document' and not item.get('author_approved',False):raise ValueError('Signed waiver and privacy review required: set author_approved true only after actual approval.')
  rows=read_table(src) if role=='Table' and src.suffix.lower()=='.csv' else None
  planned.append((item,src,name,h,rows))
 esm_count=sum(i['designation']=='Electronic supplementary material (ESM)' for i,_,_,_,_ in planned)
 if esm_count>5:raise ValueError('RSOS has five ESM caption slots. For more files, prepare the journal-required separate descriptive title/caption document; do not silently merge data.')
 out.mkdir(parents=True); upl=out/'upload_files';upl.mkdir(); rows_out=[]
 for j,(item,src,name,h,rows) in enumerate(planned,1):
  target=upl/name;conversion='unchanged'
  if rows is not None:
   make_table_docx(target,rows,item['caption']); conversion='CSV to editable DOCX; literal-cell roundtrip verified'
  else:shutil.copy2(src,target)
  rows_out.append(dict(order=j,batch=(j-1)//slots+1,slot=(j-1)%slots+1,filename=name,designation=item['designation'],caption=item.get('caption',''),link_text=item.get('link_text',''),esm_title=item.get('title','') if item['designation']=='Electronic supplementary material (ESM)' else '',esm_description=item.get('description',''),source_path=item['path'],source_sha256=h,upload_sha256=digest(target),bytes=target.stat().st_size,transformation=conversion,status='PREPARED_NOT_UPLOADED'))
 total=sum(x['bytes'] for x in rows_out)
 if total>int(float(cfg.get('total_limit_mb',781.25))*1024*1024):raise ValueError('Package exceeds configured total byte limit. Do not upload; recheck current portal.')
 fields=list(rows_out[0]);write_csv(out/'UPLOAD_REGISTER.csv',fields,rows_out);write_json(out/'UPLOAD_REGISTER.json',{"paper_key":cfg['paper_key'],"title":cfg['title'],"created":now(),"files":rows_out})
 write_csv(out/'PORTAL_RECEIPT_TEMPLATE.csv',['filename','designation','observed_status','portal_evidence'],[{"filename":x['filename'],"designation":x['designation'],"observed_status":"NOT_CHECKED","portal_evidence":""} for x in rows_out])
 for batch in sorted({x['batch'] for x in rows_out}):
  write_csv(out/f'BATCH_{batch:02d}.csv',fields,[x for x in rows_out if x['batch']==batch])
 (out/'SHA256SUMS.txt').write_text('\n'.join(x['upload_sha256']+'  '+x['filename'] for x in rows_out)+'\n')
 # Only use the archive when the exact journal explicitly supports generic ZIP expansion.
 if args.zip_confirmed:
  zip_rows=[x for x in rows_out if x['designation']!='Waiver request document']
  with zipfile.ZipFile(out/'UPLOAD_ONLY_IF_PORTAL_ACCEPTS_ZIP.zip','w',zipfile.ZIP_DEFLATED) as z:
   for x in zip_rows:z.write(upl/x['filename'],x['filename'])
  with zipfile.ZipFile(out/'UPLOAD_ONLY_IF_PORTAL_ACCEPTS_ZIP.zip') as z:
   assert z.testzip() is None and len(z.namelist())==len(zip_rows)
  print('ZIP contains only manuscript/figure/table/ESM files; any waiver PDF stays separate.')
 print(f"{len(rows_out)} files prepared in {max(x['batch'] for x in rows_out)} batches; {total:,} bytes. No files uploaded.")
 print("Verify Word/PDF rendering before upload. Data accessibility, copyright, disclosure, authorship and final Submit require author confirmation.")

def reconcile(args):
 reg=Path(args.register).resolve(); prep=json.loads(reg.read_text(encoding='utf-8-sig'))
 expected={x['filename']:x for x in prep['files']}; actual=read_csv(Path(args.receipt)); seen={}; issues=[]
 for a in actual:
  # ScholarOne may append a visible version label; only remove that suffix.
  name=re.sub(r'\s+\(\d+\.\d+\)$','',a.get('filename','').strip())
  if name in seen:issues.append(f"duplicate observed row: {name}")
  seen[name]=a
 for name,x in expected.items():
  local=reg.parent/'upload_files'/name
  if not local.exists() or digest(local)!=x['upload_sha256']:issues.append(f"local bytes changed or missing: {name}")
  a=seen.get(name)
  if not a:issues.append(f"not observed: {name}")
  elif a.get('designation','').strip()!=x['designation']:issues.append(f"designation mismatch: {name}")
  elif a.get('observed_status','').upper()!='UPLOADED' or not a.get('portal_evidence','').strip():issues.append(f"unconfirmed portal evidence: {name}")
 for name in set(seen)-set(expected):issues.append(f"unexpected portal file: {name}")
 result={"paper_key":prep['paper_key'],"time":now(),"expected":len(expected),"observed":len(seen),"issues":issues,"status":"OBSERVED_FILE_LIST_MATCH" if not issues else "REVIEW_REQUIRED","scope":"Manifest names/designations/author-entered observations and local hashes only. Not a server byte/hash or publication verification."}
 p=Path(args.report);p.parent.mkdir(parents=True,exist_ok=True);write_json(p,result);print(json.dumps(result,indent=2));return 2 if issues else 0

def proof(args):
 p=Path(args.proof)
 if p.suffix.lower()=='.pdf':
  cmd=shutil.which('pdftotext')
  if cmd:txt=subprocess.check_output([cmd,'-layout',str(p),'-']).decode('utf-8','replace')
  else:
   try:
    from pypdf import PdfReader
   except ImportError:raise ValueError("PDF audit needs pdftotext or optional pypdf. Alternatively save extracted text as .txt.")
   txt='\f'.join((x.extract_text() or '') for x in PdfReader(str(p)).pages)
 else:txt=p.read_text(encoding='utf-8-sig')
 pages=txt.split('\f');over=[i for i,t in enumerate(pages,1) if re.search(r'#{4,}',t)]
 print(json.dumps({'pages_with_hash_mark_overflow':over,'note':'Inspect these pages for spreadsheet numeric overflow. Hash marks alone are not file checksums. This check is not a proof of mathematics or visual completeness.'},indent=2))
 return 2 if over else 0

def main():
 parser=argparse.ArgumentParser(description=__doc__);sp=parser.add_subparsers(dest='cmd',required=True)
 i=sp.add_parser('init');i.add_argument('manifest');i.set_defaults(func=init)
 p=sp.add_parser('prepare');p.add_argument('manifest');p.add_argument('--out',required=True);p.add_argument('--zip-confirmed',action='store_true',help='Only after the exact journal explicitly confirms generic ZIP expansion; not a network request.');p.set_defaults(func=prepare)
 r=sp.add_parser('reconcile');r.add_argument('register');r.add_argument('receipt');r.add_argument('--report',required=True);r.set_defaults(func=reconcile)
 a=sp.add_parser('proof');a.add_argument('proof');a.set_defaults(func=proof)
 args=parser.parse_args()
 try:return args.func(args) or 0
 except (OSError,ValueError,KeyError,TypeError,zipfile.BadZipFile,ET.ParseError,subprocess.CalledProcessError) as e:print('PRECHECK STOP:',e,file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())
