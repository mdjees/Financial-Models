# Method and worked examples

## Run the calculation in VS Code
1. Choose File → Open Folder and select this project folder. Click run.py in Explorer on the left.
2. Choose Terminal → New Terminal. On Windows type **py run.py** and press Enter. The script uses the Python standard library.
3. Open results.csv. Each run replaces this output. Close the CSV in Excel before running again. To rebuild by hand, create a blank Python file beside the inputs and type the listing at the end of this guide, one block at a time.

Use a decimal for each annual rate. A volatility of 20% is 0.20; one volatility point means 0.20 → 0.21. Start with the ATM case. The call should be about ₹6.89. Increase spot by ₹1 and compare the new price change with the original delta. For a second check, subtract put from call: it should equal discounted spot minus discounted strike. Assumptions include constant volatility and continuous dividend yield.

