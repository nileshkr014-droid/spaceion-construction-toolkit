# Spaceion Construction Toolkit

Eight offline worksheets for estimating residential construction and interior work in India. Developed by Spaceion Design Private Limited for civil engineers, architects, contractors and students.

**[Download the toolkit](https://github.com/nileshkr014-droid/spaceion-construction-toolkit/archive/refs/heads/main.zip)** · [Calculation guide](CALCULATIONS.md) · [Report an issue](https://github.com/nileshkr014-droid/spaceion-construction-toolkit/issues/new)

## Start in your browser

1. Download and extract the ZIP. Open **index.html** in a recent version of Chrome or Edge.
2. Choose a worksheet. On a phone, swipe the tool list horizontally.
3. Replace the sample project name, measurements and rates. Results update as you type.
4. Use **Export CSV** for a spreadsheet report or **Print / PDF** to save the current worksheet as a PDF.

The app uses plain HTML, CSS and JavaScript. It runs without a server, account or external dependencies. Python is only needed to run the optional tests.

## Choose a worksheet

| Worksheet | What you can estimate |
| --- | --- |
| Construction cost | Built-up area, base value, extra work, contingency and project management fee |
| BOQ builder | Measured items with units, quantities, rates and line totals |
| Brickwork | Net masonry volume and brick count including waste |
| Concrete materials | Cement bags, sand and aggregate for an entered volume ratio |
| Stair geometry | Equal risers, tread count and horizontal run for a straight flight |
| Interior cost | Cabinetry, wardrobes, furniture and additional charges |
| Labour attendance | Full, half and extended shifts, payments and outstanding balance |
| Paint & putty | Finish quantities and paint packs after deducting openings |

## Try a sample estimate

For two 1,000 ft² floors at ₹1,800/ft², the base estimate is ₹36,00,000. A 5% contingency adds ₹1,80,000 for a total of **₹37,80,000** before taxes, with zero extras and management fees. All sample figures are illustrative. Confirm local rates and specifications before quoting.

## Data and limitations

The browser tries to save one project locally. Renaming it changes the label on the existing data. Export reports before changing projects or clearing browser storage. Browser settings may disable local saving. CSV reports cannot be imported back into the app.

Use the results for preliminary estimates. Confirm measurements, approved mix designs, structural details and applicable local requirements with the responsible professional.

## Test the app

Run these commands in the extracted directory with Python 3 installed.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

The tests check all eight sample results and their CSV reports, BOQ row editing, invalid opening area, local persistence and mobile page width.

## Report a calculation problem

Include the worksheet, input values with units, expected result, actual result and browser. Use fictional data and remove client information from screenshots.
