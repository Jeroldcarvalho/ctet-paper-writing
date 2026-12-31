import json, os, re, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
qfile, setc, title, out, sheetname = sys.argv[1:6]
passages = set(int(x) for x in sys.argv[6].split(','))
hindi_note = sys.argv[7] if len(sys.argv)>7 else 'Q121–150 Hindi (Language II)'
K = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','keys.json')))
Qs = {}
for blk in re.split(r'^## ', open(qfile).read(), flags=re.M)[1:]:
    lines = blk.rstrip('\n').split('\n'); n = int(lines[0].strip())
    stem=[]; opts={}
    for l in lines[1:]:
        m = re.match(r'^\(([1-4])\)\s*(.*)$', l)
        if m: opts[int(m.group(1))]=m.group(2).strip(); last=int(m.group(1))
        elif opts: opts[last]+=' '+l.strip()
        else: stem.append(l)
    assert len(opts)==4, (n, opts)
    Qs[n]=['\n'.join(stem).strip(), [opts[i] for i in range(1,5)]]
NQ=max(Qs); SUB=NQ+6; LAST=NQ+4; RES=NQ+8
assert sorted(Qs)==list(range(1,NQ+1)), [i for i in range(1,151) if i not in Qs]
hin_off = int(sys.argv[8]) if len(sys.argv)>8 else 0   # Hindi key question offset
ANS={}
for n in range(1,NQ+1):
    if n<=90: ANS[n]=K[f'{setc}_math'][str(n)]
    elif n<=120: ANS[n]=K[f'{setc}_eng'][str(n)]
    else: ANS[n]=K[f'{setc}_hin'][str(n-hin_off)]
wb=Workbook(); ws=wb.active; ws.title=sheetname
F='Arial'; thin=Side(style='thin',color='BFBFBF'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical='top'); center=Alignment(horizontal='center',vertical='center',wrap_text=True)
ws['A1']=title; ws['A1'].font=Font(name=F,size=16,bold=True,color='1F3864'); ws.merge_cells('A1:I1')
SECS = 'Q1–30 CDP · Q31–60 Maths · Q61–90 Science' + ('' if NQ<150 else ' · Q91–120 English (Language I) · '+hindi_note)
TIME = '2 h 30 min' if NQ==150 else '1 h 30 min'
ws['A2']=(f'HOW TO TAKE THE TEST: Set a {TIME} timer. Choose 1, 2, 3 or 4 in the yellow "Your Answer" column (same option numbers as the exam). '
          f'When you finish, set SUBMIT (cell C{SUB}, below Q{NQ}) to YES.   Sections: {SECS}. '
          f'Pass mark: {int(NQ*0.6)}/{NQ} (60%). Marked with the OFFICIAL CBSE final answer key (where CBSE accepted more than one option, any of them counts as correct).')
ws['A2'].font=Font(name=F,size=10,italic=True); ws['A2'].alignment=wrap; ws.merge_cells('A2:I2'); ws.row_dimensions[2].height=58
for c,h in enumerate(['Q','Question','(1)','(2)','(3)','(4)','Your Answer','Result','Note'],1):
    cell=ws.cell(row=4,column=c,value=h); cell.font=Font(name=F,bold=True,color='FFFFFF'); cell.fill=PatternFill('solid',fgColor='1F3864'); cell.alignment=center; cell.border=B
yellow=PatternFill('solid',fgColor='FFF2CC'); secfill={1:'DDEBF7',31:'E2EFDA',91:'FCE4D6',121:'EDE7F6'}
MULTI={'A':'1 or 2','B':'1 or 3','C':'1 or 4','D':'2 or 3','E':'2 or 4','F':'3 or 4','Z':'any option'}
def ok(r):  # correctness test for row r
    return f'OR(G{r}&""=K{r}&"",AND(K{r}="Z",G{r}<>""),ISNUMBER(SEARCH(G{r}&"",M{r}))*(G{r}<>"")*(LEN(K{r})=1)*(M{r}<>""))'
for n in range(1,NQ+1):
    rr=4+n
    if n in secfill: cur=PatternFill('solid',fgColor=secfill[n])
    stem,opts=Qs[n]
    for c,v in enumerate([n,stem]+opts,1):
        cell=ws.cell(row=rr,column=c,value=v); cell.font=Font(name=F,size=10); cell.alignment=wrap if c>1 else center; cell.border=B
    ws.cell(row=rr,column=1).fill=cur
    a=ws.cell(row=rr,column=7); a.fill=yellow; a.border=B; a.alignment=center; a.font=Font(name=F,size=11,bold=True); a.protection=Protection(locked=False)
    k=ANS[n]
    if k in MULTI and k!='Z':
        ws.cell(row=rr,column=11,value='X'); ws.cell(row=rr,column=13,value=MULTI[k].replace(' or ',','))
        shown=MULTI[k]; note=f'CBSE accepted options {MULTI[k]}.'
    elif k=='Z': ws.cell(row=rr,column=11,value='Z'); shown='any'; note='CBSE awarded marks for any attempted option (question dropped/ambiguous).'
    else: ws.cell(row=rr,column=11,value=int(k)); shown=k; note=''
    ws.cell(row=rr,column=12,value=note); ws.cell(row=rr,column=14,value=shown)
    ws.cell(row=rr,column=8,value=f'=IF($C${SUB}="YES",IF(G{rr}="","Not attempted (Ans: "&N{rr}&")",IF({ok(rr)},"Correct","Wrong (Ans: "&N{rr}&")")),"")')
    ws.cell(row=rr,column=8).font=Font(name=F,size=10,bold=True); ws.cell(row=rr,column=8).alignment=center; ws.cell(row=rr,column=8).border=B
    ws.cell(row=rr,column=9,value=f'=IF($C${SUB}="YES",L{rr},"")'); ws.cell(row=rr,column=9).font=Font(name=F,size=9); ws.cell(row=rr,column=9).alignment=wrap; ws.cell(row=rr,column=9).border=B
    ws.row_dimensions[rr].height = 330 if n in passages else max(45, min(170, 15*(stem.count('\n')+1+len(stem)//70)))
dv=DataValidation(type='list',formula1='"1,2,3,4"',allow_blank=True); ws.add_data_validation(dv); dv.add(f'G5:G{4+NQ}')
ws[f'A{SUB}']='SUBMIT?'; ws[f'A{SUB}'].font=Font(name=F,bold=True,size=12); ws.merge_cells(f'A{SUB}:B{SUB}'); ws[f'A{SUB}'].alignment=Alignment(horizontal='right')
ws[f'C{SUB}']='NO'; ws[f'C{SUB}'].font=Font(name=F,bold=True,size=12); ws[f'C{SUB}'].alignment=center; ws[f'C{SUB}'].fill=PatternFill('solid',fgColor='F8CBAD'); ws[f'C{SUB}'].border=B
dv2=DataValidation(type='list',formula1='"NO,YES"'); ws.add_data_validation(dv2); dv2.add(f'C{SUB}')
ws[f'D{SUB}']='← change to YES when you finish'; ws[f'D{SUB}'].font=Font(name=F,italic=True,size=10)
# per-row correctness flag in hidden column O, summed for scores
for n in range(1,NQ+1):
    rr=4+n; ws.cell(row=rr,column=15,value=f'=IF({ok(rr)},1,0)')
def sc(a,b): return f'SUM(O{a}:O{b})'
rows=[('Answered',f'=COUNTA(G5:G{LAST})&" / {NQ}"'),
      ('TOTAL SCORE',f'=IF($C${SUB}="YES",{sc(5,LAST)}&" / {NQ}","Submit to see")'),
      ('Percentage',f'=IF($C${SUB}="YES",{sc(5,LAST)}/{NQ},"")'),
      ('Result',f'=IF($C${SUB}="YES",IF({sc(5,LAST)}>={NQ*0.6},"PASS (60%+)","Below 60%"),"")'),
      ('CDP (Q1–30)',f'=IF($C${SUB}="YES",{sc(5,34)}&" / 30","")'),
      ('Maths (Q31–60)',f'=IF($C${SUB}="YES",{sc(35,64)}&" / 30","")'),
      ('Science (Q61–90)',f'=IF($C${SUB}="YES",{sc(65,94)}&" / 30","")'),
] + ([] if NQ<150 else [
      ('English (Q91–120)',f'=IF($C${SUB}="YES",{sc(95,124)}&" / 30","")'),
      ('Hindi (Q121–150)',f'=IF($C${SUB}="YES",{sc(125,154)}&" / 30","")')])
for j,(lab,f) in enumerate(rows):
    rr=RES+j; ws.cell(row=rr,column=1,value=lab).font=Font(name=F,bold=True); ws.merge_cells(start_row=rr,start_column=1,end_row=rr,end_column=2)
    ws.cell(row=rr,column=1).alignment=Alignment(horizontal='right')
    c=ws.cell(row=rr,column=3,value=f); c.font=Font(name=F,bold=True,size=12,color='1F3864'); c.alignment=Alignment(horizontal='left')
ws.cell(row=RES+2,column=3).number_format='0%'
green=PatternFill('solid',fgColor='C6EFCE'); red=PatternFill('solid',fgColor='FFC7CE'); grey=PatternFill('solid',fgColor='EDEDED')
ws.conditional_formatting.add(f'H5:H{LAST}',FormulaRule(formula=['H5="Correct"'],fill=green,font=Font(color='006100')))
ws.conditional_formatting.add(f'H5:H{LAST}',FormulaRule(formula=['LEFT(H5,5)="Wrong"'],fill=red,font=Font(color='9C0006')))
ws.conditional_formatting.add(f'H5:H{LAST}',FormulaRule(formula=['LEFT(H5,3)="Not"'],fill=grey))
for col,w in zip('ABCDEFGHI',[5,62,22,22,22,22,10,18,40]): ws.column_dimensions[col].width=w
for col in 'JKLMNO': ws.column_dimensions[col].hidden=True
ws.freeze_panes='C5'
wb.save(out); print('ok', out, {k:v for k,v in ANS.items() if not v.isdigit()})
