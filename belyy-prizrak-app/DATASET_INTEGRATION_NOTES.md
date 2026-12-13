# Dataset integration notes

## Source workbook selection
The supplied `elements.zip` contained seven standardized master workbooks. The aluminium v2 workbook was selected instead of the older aluminium duplicate. The separate lithium material LCI register was retained as a supporting source file.

## Adapter behaviour
`backend/lca_data.py` reads standardized sheets and retains original field values, units, geography, data years, data-quality status, source IDs, and limitations. The Plastic workbook has a title row before its actual column headings; the parser detects the header row rather than assuming row 1.

Simple arithmetic-only formulas (for example `=0.7375/15`) are evaluated safely. Formulas referencing other workbook sheets are not interpreted by openpyxl as cached results; where required for the aluminium four-rim model, the backend independently evaluates the calculation steps from the workbook's input records. It does not treat blank cached formulas as zero.

## Boundaries and comparability
- CO2-only and CO2e values remain separately labelled.
- Steel crude-steel tcs and finished-coil tfs factors remain distinct.
- The aluminium reference function is four rims per vehicle (42 kg finished rim mass) and not one wheel.
- Aluminium use phase is displayed as CO2-only and is not added to the CO2e cradle-to-gate total.
- Module D is a separate benefit beyond the product system boundary.
- Component totals for chassis, battery pack and tyres remain unavailable until verified BOM and compatible process data are available.

## No external repository operations
This build was assembled locally from the supplied source ZIP and data ZIP. It does not modify, push to, or otherwise interact with the GitHub repository.
