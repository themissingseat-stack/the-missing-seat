# G2 payroll calculation record — December 27, 2026

**Writer research and reproducibility record, not an independent review PASS.**

Package: [Gross, Net, Real](editorial-packages/TMS_GROSS_NET_REAL_2027_2026-12-27.md).
Reproducer: [Python generator and decimal arithmetic](research/tms_g2_payroll_reproduce_2026-12-27.py).

## What was actually executed

Python3 downloads the original official BMF PAP2026 XML, checks SHA256, mechanically emits the XML's Java expressions and branch/method structure, and runs it under OpenJDK21 source-file mode. The official tax expressions and rounding are retained; they are not replaced with a hand-estimated tax percentage. Actual social contributions are calculated separately with Decimal and branch-by-branch cent rounding.

This is the December4,2026 BMF transition method: PAP2026 withholding and separate January2027 contribution assumptions. It is not a final2027tax assessment and does not silently replace fixed2026 PAP constants with2027social ceilings. No external BMF calculation API was used.

Official XML:
https://www.bmf-steuerrechner.de/jakarta.faces.resource/daten/xmls/Lohnsteuer2026.xml.xhtml

SHA256:
`63d8981646d139eba2f4dd990c13b43c4fb3883b402a5a40cddf253aa7aa96b4`

Transition PDF was retrieved by Python urllib after web open failed, pdftotext extracted all1page, and paragraphs2–3 read. December4 letter GZ IV C5-S2361/00025/017/034, DOK COO.7005.100.2.16346178, tells employers to continue PAP2026 pending later specified transition end and normally correct under EStG41c.

## Inputs

- 40-year-old, tax classI, childless over23, outsideSaxony, statutory health coverage; highsalary voluntarystatutory membership.
- No churchtax, bonuses, benefits in kind, salaryconversion, special allowance, pensionbenefit, ageallowance, other income or wage components.
- Monthly regular gross, LZZ2, RE4grossincents, STKL1, KVZ2.9, PVZ1, PVS0, PKV0; other officialdefaults retained.
- Model assumes the actual insurer additional rate equals official2.9average, for both2026comparison and2027. Not a claim everyfundcharges2.9.
-2027employee RV9.3%,AV1.3%,KV8.75%,PV2.7%; RV/AVcap8850monthly,KV/PVcap6375.
-2026comparison sameRV/AV/KVpercentages,PV2.4%; RV/AVcap8450,KV/PVcap5812.50.
- Rates/caps independently documented in packageReceipts. PNOGpromulgation and latest PAPstatus remain external review/releasedaychecks.

## Verification actually done

1. Original local generation and a fresh-download run of the self-contained reproducer both completed with identical results.
2. Every payslip balances gross = net + all six deductions.
3. Three same-year raise pairs increase net, as shown below.
4. Independent arithmetic check at3500: annualgross42000−employeeallowance1230−specialallowance36−PAPinsuranceallowance8463=taxable32271. EStG32a2026secondprogressive-zone formula, y=(32271−17799)/10000; floor((173.1y+2397)y+1034.87)=4866annual,405.50monthly. Matches PAPoutput.
5. Highsalary same-year contributions are capped and equal for9000and9200; wage-tax difference84.00, solidaritydifference9.99, netgain106.01.
6. December9000→January9200: employeecontributionsincrease124.25 after each branch rounds; withholdingincrease84.00+9.99;200−124.25−84−9.99=−18.24.
7. Deflated-income illustration2431.90/1.029−2322.75=40.612487...; rounded40.61. This is a hypothetical2.9%basket, not a2027forecast.

The checks establish reproducibility and arithmetic, not independent editorialreview or authority for unverified legislation.

## Results

Same-year2027 monthly net pairs:
-2530.67→2730.67gross:1779.08→1893.31net, gain114.23.
-3500→3700gross:2322.75→2431.90net, gain109.15.
-9000→9200gross:5057.70→5163.71net, gain106.01.

At9000grossDecember2026net5181.95;9200grossJanuary2027net5163.71. Result is initialwithholding−18.24, not proof finalannualtaxworsens.

Full machine-readable output follows. Amounts in euros; no real individual's data.

```json
{
  "xml_sha256": "63d8981646d139eba2f4dd990c13b43c4fb3883b402a5a40cddf253aa7aa96b4",
  "source": "https://www.bmf-steuerrechner.de/jakarta.faces.resource/daten/xmls/Lohnsteuer2026.xml.xhtml",
  "model": "BMF2026 transition withholding plus separate2027employee contributions; classI childless over23 outsideSaxony statutoryKVZ2.9",
  "rows": [
    {
      "year": 2026,
      "gross": "2530.67",
      "pension": "235.35",
      "unemployment": "32.90",
      "health": "221.43",
      "care": "60.74",
      "wage_tax": "193.58",
      "solidarity": "0",
      "net": "1786.67"
    },
    {
      "year": 2026,
      "gross": "2730.67",
      "pension": "253.95",
      "unemployment": "35.50",
      "health": "238.93",
      "care": "65.54",
      "wage_tax": "235.25",
      "solidarity": "0",
      "net": "1901.50"
    },
    {
      "year": 2026,
      "gross": "3500",
      "pension": "325.50",
      "unemployment": "45.50",
      "health": "306.25",
      "care": "84.00",
      "wage_tax": "405.5",
      "solidarity": "0",
      "net": "2333.25"
    },
    {
      "year": 2026,
      "gross": "3700",
      "pension": "344.10",
      "unemployment": "48.10",
      "health": "323.75",
      "care": "88.80",
      "wage_tax": "452.25",
      "solidarity": "0",
      "net": "2443.00"
    },
    {
      "year": 2026,
      "gross": "9000",
      "pension": "785.85",
      "unemployment": "109.85",
      "health": "508.59",
      "care": "139.50",
      "wage_tax": "2212.75",
      "solidarity": "61.51",
      "net": "5181.95"
    },
    {
      "year": 2026,
      "gross": "9200",
      "pension": "785.85",
      "unemployment": "109.85",
      "health": "508.59",
      "care": "139.50",
      "wage_tax": "2296.75",
      "solidarity": "71.5",
      "net": "5287.96"
    },
    {
      "year": 2027,
      "gross": "2530.67",
      "pension": "235.35",
      "unemployment": "32.90",
      "health": "221.43",
      "care": "68.33",
      "wage_tax": "193.58",
      "solidarity": "0",
      "net": "1779.08"
    },
    {
      "year": 2027,
      "gross": "2730.67",
      "pension": "253.95",
      "unemployment": "35.50",
      "health": "238.93",
      "care": "73.73",
      "wage_tax": "235.25",
      "solidarity": "0",
      "net": "1893.31"
    },
    {
      "year": 2027,
      "gross": "3500",
      "pension": "325.50",
      "unemployment": "45.50",
      "health": "306.25",
      "care": "94.50",
      "wage_tax": "405.5",
      "solidarity": "0",
      "net": "2322.75"
    },
    {
      "year": 2027,
      "gross": "3700",
      "pension": "344.10",
      "unemployment": "48.10",
      "health": "323.75",
      "care": "99.90",
      "wage_tax": "452.25",
      "solidarity": "0",
      "net": "2431.90"
    },
    {
      "year": 2027,
      "gross": "9000",
      "pension": "823.05",
      "unemployment": "115.05",
      "health": "557.81",
      "care": "172.13",
      "wage_tax": "2212.75",
      "solidarity": "61.51",
      "net": "5057.70"
    },
    {
      "year": 2027,
      "gross": "9200",
      "pension": "823.05",
      "unemployment": "115.05",
      "health": "557.81",
      "care": "172.13",
      "wage_tax": "2296.75",
      "solidarity": "71.5",
      "net": "5163.71"
    }
  ]
}

```

## Remaining independent review

Claude must check sources, effective-law status and method before release. If a final PAP2027 supersedes the transition, recompute the table, prose, socials and teaser together. Check Midijob statutory formula image (not parsed by HTML); no quantitative Midijob claim is made. Full KBSnotice returned503; indexed14.60/633figures need accessibleprimaryconfirmation. No unverified radioeinsquotation used.

No production code, queue, Buffer, website page or publication date changed by this research.
