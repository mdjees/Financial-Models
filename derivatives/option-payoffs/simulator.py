import csv
from pathlib import Path
import tkinter as tk
from tkinter import ttk

with Path(__file__).with_name('legs.csv').open(newline='') as file:
    legs = list(csv.DictReader(file))

window = tk.Tk()
window.title('Options at expiry')
panel = ttk.Frame(window, padding=20)
panel.pack()
ttk.Label(panel, text='Strategy').grid(row=0, column=0, sticky='w')
choice = ttk.Combobox(panel, values=list(dict.fromkeys(r['Strategy'] for r in legs)), state='readonly')
choice.grid(row=0, column=1)
choice.current(0)
ttk.Label(panel, text='Expiry spot (₹)').grid(row=1, column=0, sticky='w')
spot_text = ttk.Entry(panel)
spot_text.insert(0, '100')
spot_text.grid(row=1, column=1)
answer = tk.StringVar()
def calculate(*args):
    try:
        spot = float(spot_text.get())
        if not 0 <= spot < float('inf'):
            raise ValueError
    except ValueError:
        answer.set('Enter a finite, non-negative spot price.')
        return
    payoff = debit = 0
    for leg in legs:
        if leg['Strategy'] != choice.get():
            continue
        strike = float(leg['Strike'])
        qty = int(leg['Quantity'])
        intrinsic = max(0, spot-strike) if leg['Type']=='C' else max(0, strike-spot)
        payoff += qty*intrinsic
        debit += qty*float(leg['Premium'])
    answer.set(f'Payoff ₹{payoff:.2f}    Net debit ₹{debit:.2f}    Profit ₹{payoff-debit:.2f}')
ttk.Button(panel, text='Calculate', command=calculate).grid(row=2,column=1)
ttk.Label(panel, textvariable=answer).grid(row=3,column=0,columnspan=2,pady=12)
choice.bind('<<ComboboxSelected>>',calculate)
window.bind('<Return>',calculate)
calculate()
window.mainloop()
