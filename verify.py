"""Offline structural and numerical checks for the original release."""
import csv, json, math, re, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
root = Path(__file__).resolve().parent
def check(ok, label):
    if not ok:
        raise ValueError(label)
def main():
    raw = list(csv.reader((root/'Quarterly.csv').read_text().splitlines()))[1:]
    data = json.loads(re.search(r'const data=(.*?);',(root/'Start.html').read_text(encoding='utf8')).group(1))
    check(len(raw)==len(data)==8,'Period count')
    with zipfile.ZipFile(root/'Analysis.xlsx') as book:
        check(book.testzip() is None,'Workbook archive')
        def cells(n):
            sheet=ET.fromstring(book.read('xl/worksheets/sheet%d.xml'%n))
            return {c.attrib['r']:c.findtext('{*}v') for c in sheet.findall('.//{*}c') if c.find('{*}v') is not None}
        d,b,s=map(cells,[1,2,3])
        for i,(row,a) in enumerate(zip(raw,data)):
            check(row[:2]+list(map(float,row[2:9]))+row[9:]==a,'CSV vs dashboard '+str(i))
            p,date,sales,x,y,n,r,o,m,u=a
            check(p=='FY%d Q%d'%(23+i//4,i%4+1) and u.startswith('https://investor.starbucks.com/'),'Source or period')
            check(abs(100*o/r-m)<0.051,'Reported margin')
            for col,v in zip('DEFGHIJ',[sales/100,x/100,y/100,n,r,o,m/100]):
                check(math.isclose(float(s[col+str(i+6)]),v),'Workbook input '+p)
            for col,v in [('I',(1+x/100)*(1+y/100)-1),('K',100/(100+x)-1)]:
                check(math.isclose(float(b[col+str(i+6)]),v,abs_tol=1e-8),'Workbook calculation '+p)
        check(math.isclose(float(d['I6']),.36) and d['B6']=='FY24 Q4','Starting selection')
        check(math.isclose(float(b['C18']),27009.3) and math.isclose(float(b['D18']),5355.3),'Annual totals')
    with zipfile.ZipFile(root/'Review.pptx') as slides:
        check(slides.testzip() is None and len([n for n in slides.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',n)])==5,'Presentation')
    check((root/'Review.pdf').read_bytes().startswith(b'%PDF'),'PDF')
    print('PASS. Eight periods, source values, workbook calculations, opening selection and report files checked.')
if __name__=='__main__':
    main()
