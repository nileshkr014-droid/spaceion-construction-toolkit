# Calculation guide

Rates are entered in Indian rupees. Area inputs use square feet unless marked otherwise. Values generally display up to two decimal places. Keep unrounded quantities when checking a calculation.

| Worksheet | Method |
| --- | --- |
| Construction | Uniform area × floors × rate plus extras. PMC and contingency each use this subtotal. |
| BOQ | Sum of measured quantities × rates rounded per line to paise. |
| Brickwork | Deduct openings, convert cubic feet to cubic metres and apply the user’s masonry count and waste. |
| Concrete | Split adjusted dry volume by mix parts. Use the entered bulk density and round cement bags up. |
| Stair | Round height divided by maximum riser up, then compute equal rises and one fewer tread. |
| Interiors | Face areas × unit rates plus fixed charges. |
| Labour | Whole, half and extended shifts weighted by 1, 0.5 and 1.5. Subtract payments. |
| Paint | Net area × coats × waste factor divided by single-coat coverage. |

## Measurement notes

- **Construction** assumes equal floor areas. For unequal floors, enter the measured total area and set the floor count to one. Enter extra work only once. Both percentages use the same subtotal.
- **Brickwork** uses 0.028316846592 m³ per ft³. Convert thickness from inches to feet by dividing by 12. Select a brick count per cubic metre that includes mortar joints.
- **Concrete** uses dry volume × cement fraction × bulk density to estimate cement mass in kg. Divide by the selected bag weight and round up. The example ratio is for demonstrating arithmetic only.
- **Stairs** use the finished floor-to-floor rise. For a rise of 132 inches and a maximum riser of 7 inches, the result is 19 risers and 18 treads. At 10 inches per tread the run is 15 feet. Landings, headroom and structural checks are separate.
- **Interiors** use face areas. Check if the selected unit rates already include hardware.
- **Labour** covers one crew and pay period. An excess payment appears as an advance. For 5 full shifts, 1 half shift and 2 extended shifts, the equivalent is 8.5 days.
- **Paint and putty** use coverage for one coat. The worksheet excludes primer and rounds only the paint pack count up.

## Version 2 worksheets

| Tool | Calculation |
| --- | --- |
| GST | Exclusive tax = amount × rate / 100. For inclusive amounts divide the total by (1 + rate / 100) and subtract the rounded base from the total. |
| Steel | Mass in kg = π × (diameter in mm / 2000)² × length in m × count × 7850. Apply waste before pricing. No structural sizing is performed. |
| Plaster | Convert net ft² to m² using 0.09290304 and multiply by thickness in metres. Apply dry factor and waste. Divide by 1 + sand parts to obtain cement volume. Use 1440 kg/m³ and round bags up. |
| Flooring | Multiply ft² by 92903.04 to get mm². Include waste and divide by tile area. Round tiles up, then boxes up. |
| Waterproofing | Total area in m² × coat count × consumption per coat × waste factor. Round pack count up before pricing. |
| Contractor | Measured value less retention on gross value, other deductions and payments. A negative balance is shown as an excess. |
| Quotation | Sum line values rounded to paise. Subtract the fixed discount before applying one user-entered GST rate. |
| Expenses | Remaining budget = budget less all recorded costs, including unpaid amounts. Outstanding = cost less paid. Record advance payments separately. |
