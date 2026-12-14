
from pathlib import Path
from math import isclose
import csv, sys

here = Path(__file__).resolve().parent
model = here / "Model.xlsx"
TITLE = 'Corporate spread monitor'
UNIT = 'Yields in decimals, spreads in basis points'
TIP = 'Each weekly observation uses a 2Y and 5Y government curve on the same date. Flag widening of at least 25 bp.'
LABELS = ['Week', 'Tenor (years)', 'Govt 2Y', 'Govt 5Y', 'Corporate yield', 'Govt estimate', 'Spread (bp)', 'Move (bp)', 'Decision']
FORMATS = {2: '0.00%;[Red](0.00%);0.00%', 3: '0.00%;[Red](0.00%);0.00%', 4: '0.00%;[Red](0.00%);0.00%', 5: '0.00%;[Red](0.00%);0.00%'}
DATA = [['W01', 4.0, 0.06, 0.065, 0.076], ['W02', 3.980769230769231, 0.06, 0.065, 0.0765], ['W03', 3.9615384615384617, 0.06, 0.065, 0.0762], ['W04', 3.9423076923076925, 0.06, 0.065, 0.0794], ['W05', 3.923076923076923, 0.06, 0.065, 0.0801], ['W06', 3.9038461538461537, 0.06, 0.065, 0.079], ['W07', 3.8846153846153846, 0.06, 0.065, 0.0818], ['W08', 3.8653846153846154, 0.06, 0.065, 0.0812]]
WIDTH = 5
METRIC = 6
SUMMARY = 'Latest spread (bp)'
SUM_FORM = '=G13'
FORMAT_SUM = '#,##0.00;[Red](#,##0.00);0.00'
CHART = 'Credit spread over interpolated benchmark (bp)'
EXPECTED = 180.91

def formulas(r):
    return [f'=C{r}+(B{r}-2)*(D{r}-C{r})/3',f'=ROUND((E{r}-F{r})*10000,2)',
            '=0' if r==6 else f'=ROUND(G{r}-G{r-1},2)',f'=IF(H{r}>=25,"Review","Monitor")']

def calculate(data):
    out=[]
    for week,years,short,long,yield_ in data:
        assert 2<=years<=5
        reference=((5-years)*short+(years-2)*long)/3
        spread=round((yield_-reference)*10000,2)
        move=round(spread-out[-1][1],2) if out else 0
        out.append([reference,spread,move,"Review" if move>=25 else "Monitor"])
    return out

def aggregate(rows):
    return rows[-1][1]

def tests(rows):
    assert [i for i,r in enumerate(rows,1) if r[-1]=="Review"]==[4,7]
    assert calculate([["A",2,.05,.06,.05],["B",5,.05,.06,.06]])[-1][1]==0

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
