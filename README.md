# Spaceion Construction Toolkit 2.0

Sixteen offline worksheets for estimating residential construction and interior work in India. Developed by Spaceion Design Private Limited for civil engineers, architects, contractors and students.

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
| GST calculator | Enter your own rate to add GST or extract it from an inclusive figure |
| Steel weight | Nominal mass from diameter, bar length, count and waste |
| Plaster | Mortar volume, cement bags and sand |
| Flooring | Tiles, whole boxes and box cost |
| Waterproofing | Consumption by coat, pack quantity and cost |
| Contractor bill | Retention, deductions, payments and balance for one bill |
| Client quotation | Copy BOQ items, apply a discount and GST, enter terms and print |
| Project expenses | Dated costs by category, payments, dues and budget variance |

## Prepare a quotation

1. Select **BOQ builder**, remove the sample items and enter your own measurements and rates.
2. Select **Client quotation → Copy BOQ**. This takes a snapshot. Later BOQ edits do not change a prepared quotation.
3. Enter client, reference, date, discount, applicable tax percentage and terms. Review the amounts and use **Print / PDF** to save the branded A4 report. Turn off the browser's own headers and footers to avoid printing a local file path.
4. Select **हिन्दी** or **English** to switch labels. User-entered descriptions stay as written.

GST starts at zero. Confirm the correct rate independently. The quotation is a planning document, not a tax invoice. Clear or export the current bill before starting another one. Version 2 uses separate browser storage and does not automatically import version 1 entries.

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

The tests check all sixteen sample results and their CSV reports, BOQ row editing, invalid opening area, local persistence and mobile page width.

## Report a calculation problem

Include the worksheet, input values with units, expected result, actual result and browser. Use fictional data and remove client information from screenshots.

## Licence

[MIT](LICENSE) · Spaceion Design Private Limited
