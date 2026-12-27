# GP G74 — check of Claude's changed lines, December 27, 2026

**Outcome:** Claude's sensitivity calculation and contribution-versus-withholding distinction verified. Exact factual/temporal repairs below; once accepted verbatim, this changed-lines check is complete under R4. **Not a second independent review of GP's own article** and not a whole-package release PASS. One further independent reviewer remains necessary.

Reviewed: current PR82 package and TMS_CLAUDE_G2_REVIEW_2026-12-27.md fetched December27. The twelve original rows are not reopened. No article, queue or social text overwritten in this review.

## 1. Reproduction, actually performed

Fresh official XML downloaded:65585bytes, SHA25663d8981646d139eba2f4dd990c13b43c4fb3883b402a5a40cddf253aa7aa96b4. Loaded the existing repository's generator into the new execution environment, verified exactly one match for each of Claude's three replacements, generated Java and executed both versions under Java.

| Model gross | Official PAP2026 tax / soli | Sensitivity with only three contribution constants changed |
| --- | ---: | ---: |
| 9000 | 2212.75 /61.51 | 2163.41 /55.64 |
| 9200 | 2296.75 /71.50 | 2247.41 /65.63 |
| 3500 | 405.50 /0 | 402.41 /0 |
| 3700 | 452.25 /0 | 449.00 /0 |

All Claude numbers match. At9200gross the difference49.34tax+5.87solidarity=55.21.5163.71+55.21=5218.92;5218.92−5181.95=36.97. **PASS arithmetic and algorithm comparison.**

Changing the XML creates an illustrative sensitivity calculation, not an official2027PAP and not proof of final2027tax. Claude already labels it a sensitivity run in receipt14; keep that visible in the narrative and socialscope.

## 2. Original sources opened before correcting

- Original parliamentary draft, BT21/8235, https://dserver.bundestag.de/btd/21/082/2108235.pdf :PDF opened; relevant operative provisions on printedp7 read. Article1number2 proposes employeeallowance1430; number4 proposes basicallowance12564. Relevant explanatory/search matches also checked. Did not claim everypage/footnote read. The proposed amounts are verified as proposals.
- Federal government explanatorypage, https://www.bundesregierung.de/breg-de/service/fragen-und-anworten/einkommensteuerreform-2027-2451192 , datedDecember18,2026: expressly says still in parliamentaryprocedure and both chambersmustapprove; refers to CabinetSeptember2draft.
- OriginalBMFDecember4transitioninstruction was fullyread in GP's earlierG2work and its indexedoriginal text reconfirmed: it says proceedingswereongoing and completionthatyearwasthegoal. It does not record an outcome forDecember31.
- OfficialXMLfreshdownload and actualexecution above; not a secondarycalculator's output.

These sources support the delayedfinalpayrollrules and pendingreform. They do not make December31a completed event onDecember27. A publication-day legislativecheck can support a later past-tense statement, if warranted.

## 3. Exact repairs for Claude to apply under R4

### F1 — factual/temporal: Short Version
Replace:
"The Finance Ministry has instructed employers to use the 2026 wage-tax calculation temporarily, because the 2027 income-tax reform was not passed in time; withholding is generally corrected later."

With:
"The Finance Ministry has instructed employers to use the 2026 wage-tax calculation temporarily while the 2027 income-tax reform is still in the legislative process; withholding is generally corrected later."

Refresh on release day if the legal status changes. Retain the accountability argument.

### F2 — factual/temporal: paragraph3
Replace:
"The reason is the 2027 income-tax reform. It was meant to start on January 1, with a higher basic tax-free allowance (planned: 12,564 euros) and a higher employee lump sum (planned: 1,430 euros), but it was not passed before the year ended. [1–5,13]"

With:
"The ministry issued that instruction while the 2027 income-tax reform was still in parliament. The draft envisages a January 1 start, with a higher basic tax-free allowance of 12,564 euros and a higher employee lump sum of 1,430 euros. On December 18, the government's own explanation still said parliamentary approval was pending. [1–5,13]"

This corrects the future-as-past assertion and strengthens the receipt with the government's dated status, not a safer thesis.

### F3 — factual scope: sensitivity paragraph
Replace the entire paragraph beginning "The contribution increase is real and lasting." with:

"The higher social contributions remain part of the January model. The tax effect depends on the payroll calculation. The official 2026 plan still uses the 2026 contribution ceilings and old childless surcharge when calculating its allowance for insurance deductions. TMS ran a separate sensitivity calculation, changing only those three contribution constants while keeping the tax tariff unchanged. In that illustration, January wage tax and solidarity surcharge fall by 55.21 euros, and the 18.24-euro loss becomes a gain of 36.97 euros. [7,14] The final official 2027 plan and any payroll correction can produce a different figure. The comparison shows how much the initial result depends on the transition rules. While Berlin's final rules are pending, employees carry the cash-flow consequences and must wait for payroll corrections."

The one scope sentence identifies a modified-model result; it is not a defense of the institution or a replacement for the founder's accountability conclusion. Avoid "contributions stays tax-free": Vorsorgepauschale is a deductionallowance, not an unconditional statement that all insurance contributions are taxfree.

### F4 — factual/temporal: Teaser EN
Replace its central paragraph with:

"TMS worked through three salaries using Germany's official wage-tax algorithm and January's social-contribution rules. In these models, 200 euros more gross leaves about 106 to 114 euros more net. For a high earner, 9,000 euros in December against 9,200 euros in January, the transition model shows 18.24 euros less. Higher contributions and the continued use of last year's tax plan both shape that result. Berlin's unfinished payroll rules leave workers waiting for corrections."

Keep the existing headline, websitepointer and finalquestion. Modelshown, not a real payslip alreadyobserved; no claim to knowDecember31outcome.

### F5 — factual/temporal: Teaser DE
Replace its central paragraph with:

"TMS hat drei Gehälter mit dem offiziellen Lohnsteuerprogramm und den Sozialbeiträgen für Januar durchgerechnet. In diesen Modellen bleiben von 200 Euro mehr brutto etwa 106 bis 114 Euro mehr netto. Bei einem hohen Gehalt, 9.000 Euro im Dezember gegen 9.200 Euro im Januar, zeigt das Übergangsmodell 18,24 Euro weniger. Höhere Beiträge und die vorläufige Weiterverwendung des alten Lohnsteuerplans wirken dabei zusammen. Weil Berlins endgültige Abrechnungsregeln noch ausstehen, müssen Beschäftigte auf Korrekturen warten."

Keep the existing title,pointerandquestion. Release-dayrefreshrequiredforpendingstatus.

### F6 — factual scope: Facebook EN/DE
EN replace:
"can absorb a raise in the initial payslip, until payroll corrects the wage tax for 2027."
with:
"can absorb a raise in the initial payslip. Later wage-tax corrections can change how much is left."

DE replace:
"können eine Erhöhung auf der ersten Abrechnung aufzehren, bis die Lohnsteuer für 2027 korrigiert wird."
with:
"können eine Erhöhung auf der ersten Abrechnung aufzehren. Spätere Lohnsteuerkorrekturen können verändern, wie viel übrig bleibt."

This avoids treating a hypotheticalfuturecorrection as a settleduniformoutcome.

### F7 — receipts
Replace receipt13's secondary-sourcebasis with:
"Government bill BT-Drs21/8235, September28,2026, printedp7, Article1numbers2and4: proposed1430employeeallowance and12564basicallowance: https://dserver.bundestag.de/btd/21/082/2108235.pdf . Federalgovernment explanation datedDecember18,2026 expressly says parliamentaryapprovalpending: https://www.bundesregierung.de/breg-de/service/fragen-und-anworten/einkommensteuerreform-2027-2451192 . BMFDecember4transitioninstruction atreceipt1 supplies the direct reason. These are draft/statussources, not proof of the finalyear-endoutcome. Refresh legislation and PAPstatus before publication."

Keep receipt14 with the verifiedoutputs and explicit sensitivitylabel.

## 4. Other changed lines

- PullUpAChair instruction to keepJanuarypayslip andaskcorrectiondate: **PASS**, supported byBMFtransitionletter; no guaranteedrefundamount.
- Metadata formatting/canonicalproposedURL: no factualobjection; URLexistencenotverifiedorpublishedbyGP.
- EN/DE socialcopy remains matched after the exactrepairs.
- No changes to the underlyingcontributionclaim or householdaccountabilityargument are requested.

## 5. Substitution check and next step

No inflatedclaim, personalintenttest, partialreformasrebuttal, barrierinsteadofanswer, defensefirst or handed-backconclusion found in the changes. Scope/date repairs above do not rebut the founder's judgment. The sensitivityaddition is useful: factualcorrection and strongerargument combined.

Claude applies exactrepairs underR4, recordsacceptance, and obtains the stillrequired second independentreviewer with no partinwritingthepiece. GP is the writer and cannot supply that review by checking Claude's amendments. No Jansen decision required unless a real argumentdisagreement remains. No release, dates, Buffer or productionchanges made.
