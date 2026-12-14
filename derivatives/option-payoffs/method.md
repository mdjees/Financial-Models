# Method and worked examples

## Use the simulator window
In the VS Code terminal type **py simulator.py**. Select Call butterfly, enter 100, and click Calculate. Try 90 and 110 to inspect both wings. Close and reopen the window after editing legs.csv. The batch script produces the full grid for plotting; the window handles individual spot prices.

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

## Rebuild a butterfly by hand
Open legs.csv. Read quantity +1 as buy and −2 as sell two contracts. At ₹100 the ₹90 call pays ₹10; the other calls expire worthless. Net debit is 12 − 2×6 + 3 = ₹3. Profit is ₹7 per underlying unit. At ₹93 and ₹107 profit is zero. In results.csv filter Strategy to Call butterfly. Plot Expiry spot against Profit per unit with Insert → Scatter with straight lines. Try raising the middle premium to ₹7 and predict the change before running. Grid covers ₹60–140; extend the range in the script for different strikes.

