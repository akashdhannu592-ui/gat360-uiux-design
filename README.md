# GAT360 ERP — UI/UX Design Internship Work

UI/UX design work by **Akash PM** during a UI/UX Design internship at
**Genius Automation Technologies, Hosur** (25 Jul – 24 Sep 2026).

GAT360 is ERP software for manufacturing companies — quotations, production,
delivery challans and invoices.

## What I designed
- Colour palette: navy sidebar, primary blue buttons/progress, amber highlights,
  light blue secondary actions (e.g. Scan Drawing), soft cream info banners
- Screens: sidebar navigation, address book, two-step quotation form,
  bulk entry table, drawings list view, Scan Drawing popup
- Details: status labels (Completed / In Progress / Pending), progress bars,
  strike-out effect for finished processes, lock icons on non-editable fields,
  error/popup messages, text-size options (Normal / Large / Extra Large),
  help wizard and tutorial window for new users

## Tools used
Figma (screens + flow), MockFlow (wireframes), Canva (icons, palette sheet),
XML editor (screen layout files), Gemini (design ideas, reviewed before use)

## Code
`qr_barcode_scanner.py` — Python QR/barcode scanner (OpenCV + pyzbar) studied
during the internship; it is the idea behind the ERP's Scan Drawing feature:
read an image, detect the barcode, print its data and type.
