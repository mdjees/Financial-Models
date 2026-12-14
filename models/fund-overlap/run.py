
from pathlib import Path
from math import isclose
import csv, sys

here = Path(__file__).resolve().parent
model = here / "Model.xlsx"
TITLE = 'Mutual fund overlap'
UNIT = 'Portfolio weights'
TIP = 'Both funds must total 100%. Include cash as a holding if present.'
LABELS = ['Security', 'Fund A', 'Fund B', 'Shared weight', 'A minus B', 'Absolute gap', '50:50 blend', 'Exposure']
FORMATS = {1: '0.00%;[Red](0.00%);0.00%', 2: '0.00%;[Red](0.00%);0.00%', 3: '0.00%;[Red](0.00%);0.00%', 4: '0.00%;[Red](0.00%);0.00%', 5: '0.00%;[Red](0.00%);0.00%', 6: '0.00%;[Red](0.00%);0.00%'}
DATA = [['Atlas', 0.24, 0.14], ['Birch', 0.2, 0.26], ['Cobalt', 0.18, 0.1], ['Dune', 0.12, 0.2], ['Elm', 0.1, 0.0], ['Fern', 0.16, 0.0], ['Grove', 0.0, 0.22], ['Harbor', 0.0, 0.08]]
WIDTH = 3
METRIC = 3
SUMMARY = 'Portfolio overlap'
SUM_FORM = '=IF(AND(ABS(SUM(B6:B13)-1)<0.0000001,ABS(SUM(C6:C13)-1)<0.0000001,MIN(B6:C13)>=0),SUM(D6:D13),"Check inputs")'
FORMAT_SUM = '0.00%;[Red](0.00%);0.00%'
CHART = 'Common exposure by security'
EXPECTED = 0.56

def formulas(r):
    return [f'=MIN(B{r},C{r})',f'=B{r}-C{r}',f'=ABS(E{r})',f'=(B{r}+C{r})/2',
            f'=IF(D{r}>0,"Shared",IF(G{r}>0,"Single","Absent"))']

def calculate(data):
    assert len({row[0] for row in data})==len(data)
    for j in (1,2):
        assert all(row[j]>=0 for row in data)
        assert isclose(sum(row[j] for row in data),1,abs_tol=1e-7)
    out=[[min(a,b),a-b,abs(a-b),(a+b)/2,"Shared" if min(a,b)>0 else "Single" if a+b>0 else "Absent"] for name,a,b in data]
    assert isclose(aggregate(out),1-sum(r[2] for r in out)/2,abs_tol=1e-7)
    return out

def aggregate(rows):
    return sum(row[0] for row in rows)

def tests(rows):
    assert aggregate(calculate([["X",1,0],["Y",0,1]]))==0
    assert aggregate(calculate([["X",1,1]]))==1

def write_book(calculated):
    import xlsxwriter
    book = xlsxwriter.Workbook(model)
    book.set_properties({"title": TITLE, "author":"Md Jeeshan Abrar"})
    sheet = book.add_worksheet("Analysis")
    sheet.hide_gridlines(2)
    sheet.set_tab_color("#008174")
    sheet.freeze_panes(5,1)
    sheet.set_zoom(85)
    sheet.set_landscape()
    sheet.fit_to_pages(1,1)
    sheet.set_default_row(23)
    sheet.set_row(0,34)
    def fmt(bg,fg,size=10,bold=False,number="General"):
        return book.add_format(dict(font_name="Calibri",font_size=size,bold=bold,
            font_color=fg,bg_color=bg,valign="vcenter",indent=1,num_format=number))
    navy = "#102C46"
    teal = "#006759"
    head = fmt(navy,"white",17,True)
    stripe = fmt(teal,"white",10,True)
    note = fmt("#EAF2F7",navy)
    for i,(s,f) in enumerate([(TITLE,head),("SIMULATED INPUTS    /    " + UNIT, stripe),
            ("Edit blue cells only. Teal cells recalculate in Excel. See README.md for assumptions and checks.",note),
            (TIP,note)]):
        sheet.merge_range(i,0,i,len(LABELS)-1,s,f)
    sheet.set_row(4,30)
    for j, caption in enumerate(LABELS):
        sheet.set_column(j,j,max(len(caption)+5,16))
        sheet.write(4,j,caption,fmt(navy if j<WIDTH else teal,"white",10,True))
    styles = {}
    for i,(inputs,outputs) in enumerate(zip(DATA,calculated),5):
        for j,value in enumerate(inputs+outputs):
            edit = j<WIDTH
            number = FORMATS.get(j,'#,##0.00;[Red](#,##0.00);0.00')
            key = (number,edit,i%2)
            if key not in styles:
                styles[key]=fmt(("#F0F6FF" if i%2 else "#E5F0FF") if edit else
                    ("#F2FBF8" if i%2 else "#E6F5F0"),"#1654AE" if edit else teal,
                    10,not edit,number)
            f=styles[key]
            if edit:
                sheet.write(i,j,value,f)
            else:
                sheet.write_formula(i,j,formulas(i+1)[j-WIDTH],f,value)
    first=5
    last=first+len(DATA)-1
    sheet.conditional_format(first, METRIC, last, METRIC,
        {"type":"data_bar","bar_color":"#8ED2C2"})
    summary=last+2
    sheet.merge_range(summary,0,summary,2,SUMMARY,stripe)
    sheet.write_formula(summary,3,SUM_FORM,fmt(navy,"white",12,True,FORMAT_SUM),aggregate(calculated))
    sheet.merge_range(summary,4,summary,len(LABELS)-1,"Base case is illustrative. Re-run run.py after changing inputs.",note)
    sheet.set_row(summary,30)
    chart=book.add_chart({"type":"column"})
    chart.add_series({"name":LABELS[METRIC],"categories":["Analysis",first,0,last,0],
        "values":["Analysis",first,METRIC,last,METRIC],
        "fill":{"color":"#008174"},"border":{"none":True}})
    chart.set_title({"name":CHART,"name_font":{"size":12,"color":navy}})
    chart.set_legend({"none":True})
    chart.set_chartarea({"border":{"none":True}})
    chart.set_y_axis({"major_gridlines":{"visible":True,"line":{"color":"#E1E8EC"}}})
    chart.set_size({"width":710,"height":275})
    sheet.insert_chart(summary+2,0,chart)
    book.close()


def read_inputs():
    import openpyxl
    wb = openpyxl.load_workbook(model, data_only=False)
    ws = wb["Analysis"]
    rows = [list(row) for row in ws.iter_rows(min_row=6, max_row=5+len(DATA),
        max_col=WIDTH, values_only=True)]
    wb.close()
    return rows


def main():
    # A reference test runs on every invocation, even after editing the workbook.
    baseline = calculate(DATA)
    assert isclose(aggregate(baseline), EXPECTED, abs_tol=1e-7)
    tests(baseline)
    if not model.exists():
        write_book(baseline)
    inputs=read_inputs()
    rows=calculate(inputs)
    assert len(rows)==len(inputs) and all(len(row)==len(LABELS)-WIDTH for row in rows)
    with (here / "results.csv").open("w", encoding="utf-8", newline="") as file:
        writer=csv.writer(file)
        writer.writerow(LABELS)
        for row,output in zip(inputs,rows):
            writer.writerow([round(x,8) if isinstance(x,float) else x for x in row+output])
    print(SUMMARY,round(aggregate(rows),6))


if __name__ == "__main__":
    main()
