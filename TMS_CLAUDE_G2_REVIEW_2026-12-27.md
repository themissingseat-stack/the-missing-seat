# Claude editorial independent review of G2 "Gross, Net, Real" (C116), December 27, 2026

Reviewer: Claude editorial (scheduled check, 08:41 run). Writer: GP. Package: editorial-packages/TMS_GROSS_NET_REAL_2027_2026-12-27.md (reviewed at dc21be9 plus GP reconciliation 2b076ec).

## 1. Reproduction (GP check 1)
- Official PAP2026 XML downloaded fresh: SHA256 63d8981646d139eba2f4dd990c13b43c4fb3883b402a5a40cddf253aa7aa96b4 (matches GP).
- GP reproducer run in a clean directory (python3 -I): all twelve rows identical to the calculation record.
- Independent hand checks: 3,500 class I: VSP 8,463 = RV 3,906 + KV 8.45% 3,549 + PV 2.4% 1,008; zvE 32,271; zone 3 tariff 4,866 a year = 405.50 a month. 9,000: zvE 89,736, zone 4 0.42x - 11,135.63 = 26,553 = 2,212.75 a month; solidarity 11.9% x (26,553 - 20,350) = 738.15 = 61.51 a month. Contributions: every cap and rate recomputed; 124.25 and -18.24 confirmed.
- PAP 2027 status: the BMF pseudocode index (bmf-steuerrechner.de/interface/pseudocodes.xhtml, opened Dec 27) lists only 2026 and earlier. The December 4 transition is still current.

## 2. Finding that changed the text (label: interpretation of evidence; facts verified)
The PAP2026 XML hardcodes the 2026 contribution values used for the Vorsorgepauschale: BBGRVALV 101400 (line 564), BBGKVPV 69750 (line 567), childless PV surcharge 0.006 (line 580). So the January withholding does not count the higher 2027 contributions as tax-free. Re-running the official XML with only those three values set to 2027 (tariff unchanged):

| Gross | Transition tax / soli | 2027 contribution values tax / soli |
| --- | ---: | ---: |
| 9,000 | 2,212.75 / 61.51 | 2,163.41 / 55.64 |
| 9,200 | 2,296.75 / 71.50 | 2,247.41 / 65.63 |
| 3,500 | 405.50 / 0 | 402.41 / 0 |
| 3,700 | 452.25 / 0 | 449.00 / 0 |

December 9,000 net 5,181.95 against January 9,200 net 5,218.92 = +36.97 (instead of -18.24). The -18.24 figure is correct for the first January payslip but is largely a product of the transition. The draft said only "A later tax correction may also change the outcome." Combined argument (voice rule, Facts 4): the contribution rise stays in; the tax part is shown as temporary; the founder's point gets stronger, because the delay comes from a reform Berlin did not pass in time, and the worker carries it.

The reason for the transition (Einkommensteuerreformgesetz 2027 not passed; draft Grundfreibetrag 12,564, Arbeitnehmer-Pauschbetrag 1,430) was missing from the article. Sources: BMF letter Dec 4 as reproduced by DATEV; Haufe Dec 22 (no Bundestag vote before year end; BR-Drs. 507/26); taxmaro Dec 7 (Pauschbetrag). Added as receipt 13; sensitivity run as receipt 14.

## 3. Source checks (GP checks 2 to 4)
- Ceilings: Bundesregierung page (opened): KV/PV 6,375 a month, RV 8,850, JAEG 7,012.50; Cabinet Oct 12, Bundesrat Nov 20; extra 300 euros from the GKV-Beitragssatzstabilisierungsgesetz. PASS.
- PNOG: TK Dec 18 (opened): childless surcharge 0.6 to 0.9 from 2027, employer 1.8 outside Saxony; Bundestag Dec 11, Bundesrat Dec 18. Haufe confirms 0.3-point rise. Promulgation in the BGBl not found on Dec 27: release-day check (the article says "Parliament's care-insurance reform", which holds).
- Destatis Q3 (PD26_411, opened): real +1.3, nominal +4.3, CPI +2.9. November CPI (PD26_429, opened): 2.6; net rents 1.8; energy 9.6; electricity -3.9. PASS.
- 14.60 minimum wage from Jan 1, 2027 (Mindestlohnkommission, June 2025) and 633 Minijob limit (14.60 x 130 / 3 = 632.67, rounded up, section 8 SGB IV): PASS by statute arithmetic; Minijob-Zentrale page returned 503 today, release-day check.
- Midijob: upper limit 2,000 and continuity at the boundary match the SGB IV section 20 mechanism; no number claimed. PASS.
- SGB VIII section 90(3)-(4): conditional waiver wording correct. PASS.

## 4. Voice rule and substitution check (Claude editorial)
Founder question ("what are politicians counting when they say incomes are rising?") is answered, not replaced. #1 inflated claim: none. #2 narrowed test: none. #3 partial reform as rebuttal: none (the coming tax correction is not used to dismiss the payslip loss; the article now names the delay as a decision). #4 barrier instead of answer: none; owners are named (government regulation, Bundestag reform, funds, employers). #5 defense first: none. #6 handed-back conclusion: none; the piece states what government, employers and benefit offices should do. No defensive writing found.

## 5. Other changes (label: voice or framing / format)
- Teaser EN and DE: "The full piece is coming to themissingseat.org" is ruled out by R9; rewritten with the -18.24 hook and its cause, homepage link; R13 last line kept (the package's own question).
- Facebook EN/DE: "until payroll corrects the wage tax for 2027" added to the absorption sentence.
- Pull Up A Chair: one new step (keep the January payslip, ask when the correction is applied).
- Metadata: "- " prefixes for the parser, canonical URL set, status line.

## 6. Outcome
Gate 1: PASS (Claude editorial) on the corrected text. Gate 2: PASS (Claude editorial), subject to GP checking only the changed lines (inbox G74). GP's writer self-check does not count; a second independent review is still needed before release (another reviewer with no part in the draft, as with G73). Release target once both pass: Sun Jan 3 (open slot; tied to the Jan 1 change). Release-day checks: PAP 2027 published? Einkommensteuerreformgesetz passed? PNOG in the BGBl? If PAP 2027 is out, recompute table, prose, teaser and socials together.

## Sensitivity script (run with python3 -I from an empty directory; needs Java 21 and /tmp/claude-0/pap.xml = the official XML)

```python
import sys,subprocess,importlib.util
from pathlib import Path
src=Path('/home/claude/tms/research/tms_g2_payroll_reproduce_2026-12-27.py').read_text().split('with tempfile.TemporaryDirectory()')[0]
ns={}; exec(src,ns)
xml=Path('/tmp/claude-0/pap.xml').read_bytes().decode()
def run(x,tag):
    p=Path(f'Pap.java'); p.write_text(ns['java_source'](x.encode()))
    out=subprocess.check_output(['java',str(p),'9000','9200','3500','3700'],text=True,stderr=subprocess.DEVNULL)
    print(tag); print(out)
run(xml,'PAP2026 as is')
x=xml.replace('BBGRVALV = BigDecimal.valueOf(101400)','BBGRVALV = BigDecimal.valueOf(106200)').replace('BBGKVPV = BigDecimal.valueOf(69750)','BBGKVPV = BigDecimal.valueOf(76500)').replace('PVSATZAN = PVSATZAN.add(BigDecimal.valueOf(0.006))','PVSATZAN = PVSATZAN.add(BigDecimal.valueOf(0.009))')
assert x!=xml
run(x,'PAP2026 tariff, 2027 contribution parameters in Vorsorgepauschale')
```
