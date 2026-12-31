import json, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
r = json.load(open('../data/parsed.json'))
FIX = {'ऊँ चा':'ऊँचा','कं ठ':'कंठ','कु छ':'कुछ','कु लीन':'कुलीन','कुं जी':'कुंजी','के वल':'केवल','कै से':'कैसे',
       'प्रतिकू ल':'प्रतिकूल','के न्द्रित':'केन्द्रित','राके श':'राकेश','फे र':'फेर','कु शल':'कुशल',
       'व्यक्तिके':'व्यक्ति के','व्यक्तिया ':'व्यक्ति या ','सिद्धिका':'सिद्धि का','व्यक्तिका':'व्यक्ति का','explantion':'explanation','therfore':'therefore'}
def clean(s):
    s = s.replace('‍','').replace('‌','')
    for a,b in FIX.items(): s = s.replace(a,b)
    return s
def flat(s): return re.sub(r'[ \t]+',' ',s).strip()
def para(s):  # keep paragraph/line breaks for passages
    lines=[flat(l) for l in s.split('\n')]
    return '\n'.join(l for l in lines if l)
POEM = para(r['EN']['pre'].split('correct/most appropriate option.')[-1])
EN_PASS = r['EN']['qs'][20]['raw']  # Q111 raw contains following passage
q111_raw, aimee = EN_PASS.split('Directions : Read the passage')
aimee = para(aimee.split('appropriate options.')[-1])
HI1 = para(r['HI']['pre'].split('चुनिए ।')[-1])
q127_raw = r['HI']['qs'][6]['raw']; q127, hi2 = q127_raw.split('निर्देश :')
HI2 = para(hi2.split('चुनिए ।',1)[-1])
q135_raw = r['HI']['qs'][14]['raw']; q135 = q135_raw.split('निर्देश :')[0]
def split_opts(body):
    f=flat(body.replace('\n',' '))
    m=re.search(r'^(.*?)\(1\)\s*(.*?)\s*\(2\)\s*(.*?)\s*\(3\)\s*(.*?)\s*\(4\)\s*(.*)$',f)
    return m.group(1).strip(), [m.group(k).strip() for k in range(2,6)]
Qs = {}
for k in ['P1','P2','EN','HI']:
    for q in r[k]['qs']:
        raw=q['raw']
        if q['n']==111: raw=q111_raw
        if q['n']==127: raw=q127
        if q['n']==135: raw=q135
        stem,opts=split_opts(clean(raw)); Qs[q['n']]=[stem,opts]
# fixes for formula questions (from page images)
Qs[33]=['If (5 − 7x)/(8 + 3x) = −40/7, then what is the value of (2x + 3)/(x + 9) ?',['−7/4','11/13','−5/2','13/14']]
Qs[36][0]='The expression 9x² – 12xy + 21x + 4y² – 14y + 12 is factorised as :'; Qs[36][1][3]='(3x + 2y – 3) (3x + 2y – 4)'
Qs[39]=['(5/7) of (35/12) ÷ (28/9) + (96/15) ÷ (8/5) × (3/4) – (7/56) is equal to :',['6 9/16','3 9/16','6 61/112','3 61/112']]
Qs[45]=['[(x² + y² − z²)² − (x² − y² + z²)²] ÷ [(y + z)(z − y)] is equal to :',['4x²','– 2x²','– 4x²','2x²']]
Qs[47]=['If 12500 = 5ˣ × 2ʸ, then which of the following can be expressed in the form 5⁽ˣ⁻¹⁾ × 2⁽²ʸ⁾ ?',['500','10000','2500','62500']]
Qs[49]=['ABC is a right triangle, right‑angled at B. D and E are points on side AB such that AD = DE = EB. Then, (DC² − BC²) / (AC² − EC²) is equal to :',['2/5','4/9','1/3','1/2']]
Qs[50][1]=['12/85','13/84','1/7','13/85']
Qs[119][0]="Identify the clause in the underlined part of the following sentence.\nA year later, [she broke the world record in it]. (underlined part in brackets)"
Qs[120][0]="Which part of speech does the underlined word in the following sentence belong to ?\nHer mother, [however], treated her as a self‑sufficient person. (underlined word in brackets)"
for n in Qs:
    s=Qs[n][0]
    s=re.sub(r'\s*(\((?:i|ii|iii|iv)\))', r'\n\1', s); s=re.sub(r'\s*(Choose the correct option :|Options :)', r'\n\1', s)
    s=re.sub(r'\s*(Assertion \(A\) :|Reason \(R\) :|Statement I :|Statement II :|S1 :|S2 :)', r'\n\1', s)
    s=re.sub(r'(?<=\S) (A\. |B\. )(?=[A-Z])', r'\n\1', s)
    s=re.sub(r' ([XYZ] : )', r'\n\1', s)
    Qs[n][0]=s.strip()
Qs[91][0]="📖 POEM (Q91–96):\n\n"+POEM+"\n\nQ91. "+Qs[91][0]
Qs[112][0]="📖 PASSAGE (Q112–120):\n\n"+aimee+"\n\nQ112. "+Qs[112][0]
Qs[121][0]="📖 गद्यांश (प्र. 121–127):\n\n"+clean(HI1)+"\n\nप्र. 121. "+Qs[121][0]
Qs[128][0]="📖 गद्यांश (प्र. 128–135):\n\n"+clean(HI2)+"\n\nप्र. 128. "+Qs[128][0]
ANS = {1:2,2:3,3:2,4:4,5:1,6:1,7:1,8:1,9:1,10:1,11:3,12:4,13:3,14:2,15:3,16:2,17:4,18:3,19:3,20:4,21:2,22:2,23:4,24:4,25:3,26:3,27:1,28:3,29:4,30:1,
31:4,32:4,33:1,34:2,35:2,36:1,37:1,38:4,39:4,40:2,41:4,42:4,43:2,44:3,45:3,46:2,47:2,48:1,49:4,50:1,
51:4,52:3,53:4,54:1,55:4,56:3,57:1,58:4,59:2,60:3,61:3,62:3,63:2,64:2,65:4,66:2,67:2,68:1,69:1,70:3,
71:1,72:4,73:1,74:3,75:3,76:3,77:4,78:3,79:4,80:4,81:1,82:2,83:2,84:2,85:1,86:2,87:2,88:2,89:2,90:2,
91:2,92:4,93:1,94:3,95:3,96:2,97:3,98:3,99:3,100:4,101:2,102:4,103:2,104:4,105:1,106:3,107:1,108:1,109:2,110:1,
111:3,112:4,113:4,114:3,115:4,116:1,117:1,118:3,119:1,120:1,
121:3,122:2,123:1,124:1,125:3,126:4,127:1,128:2,129:3,130:1,131:3,132:3,133:4,134:1,135:1,136:4,137:3,138:1,139:4,140:1,
141:3,142:2,143:2,144:1,145:1,146:3,147:1,148:3,149:2,150:1}
UNSURE = {51,67,68,82,99,116,138,146,148,29}
NOTE = {31:'Subtract 6: 276, 690, 1610 → HCF = 46.',33:'Cross-multiply: 35 − 49x = −320 − 120x → x = −5 → (−7)/4.',34:'Area = d²/2 = 32 → 3(32) − 15 = 81.',
35:'P × 1.4 = 6300 → P = 4500; 4500 × 1.1² = 5445.',36:'Let u = 3x − 2y: u² + 7u + 12 = (u + 3)(u + 4).',37:'∠P = ∠R → x = 40; ∠Q = ∠S → y = 60.',38:'Alternate interior angles are equal → y = 40.',
39:'BODMAS: "of" first → 75/112 + 3 − 7/56 = 3 61/112.',40:'CPs = 680 and 1000; profit 170 − loss 150 = ₹20.',41:'9 + x divisible by 3 → x = 0, 3, 6, 9 → sum 18.',42:'∠BOC = 90° − A/2 = 65°.',
44:'Parallel sides sum = 52 − 20 = 32 → ½ × 32 × 8 = 128.',45:'Numerator = (2x²)(2y² − 2z²) = 4x²(y − z)(y + z); denominator (y + z)(z − y) → −4x².',46:'Median 14.5, mode 12 → 2.5.',
47:'12500 = 5⁵ × 2² → 5⁴ × 2⁴ = 10000.',48:'6πr² = 4πr(6) → r = 4 → V = 96π.',49:'DC² − BC² = (2a)², AC² − EC² = (3a)² − a² → 4/8 = 1/2.',50:'85 numbers; multiples of 7 from 14 to 91 = 12.',
4:"'Equal exchange of favours' = Kohlberg stage 2 (instrumental exchange), which is pre-conventional.",20:'Both are true, but diversity does not explain wait time.',96:"Repeated 's' sound: sunny, summer, spring.",
63:'Swallow quickly → store in rumen → partial digestion → chew the cud.',72:'C-horizon = rocky; A (topsoil) = soft and porous; B = compact, mineral-rich.',77:'Concave magnifies, plane = same size, convex diminishes.',
51:'Unsure: (3) is also false, because dividing by 0 (a whole number) is not allowed. (4) wrongly calls the expression 6y + 10 an "equation".',
67:'Assuming uniform speed: Seema T = 16 s, Ashutosh T ≈ 13.3 s.',68:'Unsure: bacterial decay causes a foul smell; option (2) (fungi) is also plausible.',138:'Unsure: paraphrasing/interpreting is my best judgement.',146:'Unsure: a bilingual adult is my best judgement.'}
wb=Workbook(); ws=wb.active; ws.title='Full Paper (Set 1)'
F='Arial'; thin=Side(style='thin',color='BFBFBF'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical='top'); center=Alignment(horizontal='center',vertical='center',wrap_text=True)
ws['A1']='CTET Paper II — 1 March 2026 (Set 1, Booklet O) — FULL LENGTH PRACTICE'; ws['A1'].font=Font(name=F,size=16,bold=True,color='1F3864'); ws.merge_cells('A1:I1')
ws['A2']=('HOW TO TAKE THE TEST: Set a 2 h 30 min timer. Choose 1, 2, 3 or 4 in the yellow "Your Answer" column (same option numbers as the exam). '
          'When you finish, set SUBMIT (cell C156, below Q150) to YES.   Sections: Q1–30 CDP · Q31–90 Maths & Science · Q91–120 English (Language I) · Q121–150 Hindi (Language II). '
          'Pass mark: 90/150 (60%). Answer key prepared by Claude (not the official CBSE key); ⚠ marks answers I am less sure of.')
ws['A2'].font=Font(name=F,size=10,italic=True); ws['A2'].alignment=wrap; ws.merge_cells('A2:I2'); ws.row_dimensions[2].height=58
hdr=['Q','Question','(1)','(2)','(3)','(4)','Your Answer','Result','Note']
for c,h in enumerate(hdr,1):
    cell=ws.cell(row=4,column=c,value=h); cell.font=Font(name=F,bold=True,color='FFFFFF'); cell.fill=PatternFill('solid',fgColor='1F3864'); cell.alignment=center; cell.border=B
yellow=PatternFill('solid',fgColor='FFF2CC'); secfill={1:'DDEBF7',31:'E2EFDA',91:'FCE4D6',121:'EDE7F6'}
cur=None
for n in range(1,151):
    rr=4+n
    if n in secfill: cur=PatternFill('solid',fgColor=secfill[n])
    stem,opts=Qs[n]
    vals=[n,stem]+opts
    for c,v in enumerate(vals,1):
        cell=ws.cell(row=rr,column=c,value=v); cell.font=Font(name=F,size=10); cell.alignment=wrap if c>1 else center; cell.border=B
    ws.cell(row=rr,column=1).fill=cur
    a=ws.cell(row=rr,column=7); a.fill=yellow; a.border=B; a.alignment=center; a.font=Font(name=F,size=11,bold=True); a.protection=Protection(locked=False)
    ws.cell(row=rr,column=11,value=ANS[n])
    note=NOTE.get(n,''); 
    if n in UNSURE and not note.startswith('Unsure'): note=('⚠ '+note) if note else '⚠ Unsure: this is my best judgement.'
    elif note.startswith('Unsure'): note='⚠ '+note
    ws.cell(row=rr,column=12,value=note)
    ws.cell(row=rr,column=8,value=f'=IF($C$156="YES",IF(G{rr}="","Not attempted (Ans: "&K{rr}&")",IF(G{rr}=K{rr},"Correct","Wrong (Ans: "&K{rr}&")")),"")')
    ws.cell(row=rr,column=8).font=Font(name=F,size=10,bold=True); ws.cell(row=rr,column=8).alignment=center; ws.cell(row=rr,column=8).border=B
    ws.cell(row=rr,column=9,value=f'=IF($C$156="YES",L{rr},"")'); ws.cell(row=rr,column=9).font=Font(name=F,size=9); ws.cell(row=rr,column=9).alignment=wrap; ws.cell(row=rr,column=9).border=B
    L=len(stem)+max(len(o) for o in opts)
    ws.row_dimensions[rr].height = 330 if n in (91,112,121,128) else max(45, min(170, 15*(stem.count('\n')+1+len(stem)//70)))
dv=DataValidation(type='list',formula1='"1,2,3,4"',allow_blank=True); ws.add_data_validation(dv); dv.add('G5:G154')
ws['A156']='SUBMIT?'; ws['A156'].font=Font(name=F,bold=True,size=12); ws.merge_cells('A156:B156'); ws['A156'].alignment=Alignment(horizontal='right')
ws['C156']='NO'; ws['C156'].font=Font(name=F,bold=True,size=12); ws['C156'].alignment=center; ws['C156'].fill=PatternFill('solid',fgColor='F8CBAD'); ws['C156'].border=B
dv2=DataValidation(type='list',formula1='"NO,YES"'); ws.add_data_validation(dv2); dv2.add('C156')
ws['D156']='← change to YES when you finish'; ws['D156'].font=Font(name=F,italic=True,size=10)
def sc(a,b): return f'SUMPRODUCT(--(G{a}:G{b}=K{a}:K{b}))'
rows=[('Answered','=COUNTA(G5:G154)&" / 150"'),
      ('TOTAL SCORE',f'=IF($C$156="YES",{sc(5,154)}&" / 150","Submit to see")'),
      ('Percentage',f'=IF($C$156="YES",{sc(5,154)}/150,"")'),
      ('Result',f'=IF($C$156="YES",IF({sc(5,154)}>=90,"PASS (60%+)","Below 60%"),"")'),
      ('CDP (Q1–30)',f'=IF($C$156="YES",{sc(5,34)}&" / 30","")'),
      ('Maths (Q31–60)',f'=IF($C$156="YES",{sc(35,64)}&" / 30","")'),
      ('Science (Q61–90)',f'=IF($C$156="YES",{sc(65,94)}&" / 30","")'),
      ('English (Q91–120)',f'=IF($C$156="YES",{sc(95,124)}&" / 30","")'),
      ('Hindi (Q121–150)',f'=IF($C$156="YES",{sc(125,154)}&" / 30","")')]
for j,(lab,f) in enumerate(rows):
    rr=158+j; ws.cell(row=rr,column=1,value=lab).font=Font(name=F,bold=True); ws.merge_cells(start_row=rr,start_column=1,end_row=rr,end_column=2)
    ws.cell(row=rr,column=1).alignment=Alignment(horizontal='right')
    c=ws.cell(row=rr,column=3,value=f); c.font=Font(name=F,bold=True,size=12,color='1F3864'); c.alignment=Alignment(horizontal='left')
ws['C160'].number_format='0%'
green=PatternFill('solid',fgColor='C6EFCE'); red=PatternFill('solid',fgColor='FFC7CE'); grey=PatternFill('solid',fgColor='EDEDED')
ws.conditional_formatting.add('H5:H154',FormulaRule(formula=['H5="Correct"'],fill=green,font=Font(color='006100')))
ws.conditional_formatting.add('H5:H154',FormulaRule(formula=['LEFT(H5,5)="Wrong"'],fill=red,font=Font(color='9C0006')))
ws.conditional_formatting.add('H5:H154',FormulaRule(formula=['LEFT(H5,3)="Not"'],fill=grey))
for col,w in zip('ABCDEFGHI',[5,62,22,22,22,22,10,18,40]): ws.column_dimensions[col].width=w
ws.column_dimensions['K'].hidden=True; ws.column_dimensions['L'].hidden=True
ws.freeze_panes='C5'
wb.save('../practice-tests/CTET_P2_1March2026_Set1_Full.xlsx')
print('ok', len(Qs))
