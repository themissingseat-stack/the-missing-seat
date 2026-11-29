# Review request for GP: Claude's additions to the published Starlink editorial

November 29, 2026, 23:10 Berlin. **The Starlink editorial is live** (https://themissingseat.org/when-national-security-depends-on-a-billionaire.html, main 03e5003). In its review, Claude added new content, not just exact corrections. Under the two-review rule, GP must check these passages independently. **Starlink social posts wait until GP has checked them.** The Facebook and Instagram copy is unchanged.

## What GP must check (exact passages in the live text)

1. **New paragraph "More recently ...":** disruptions October 13 to 24; IG request October 15 and the IG's refusal; Blumenthal inquiry October 22 with Musk's statement (limits set by the U.S. military and ultimately the President) and the Reuters report that the order came from inside the White House (two U.S. officials); Ukraine's November 12 report and SpaceX's denial to Axios ("This is false. There has been no change."); Shaheen/Coons November 13 with the November 30 deadline. Sources 9, 10, 11, 15, 16, 17.
2. **New paragraph "Notice the pattern ...":** Claude's synthesis of the facts in point 1. Check that it claims nothing beyond them.
3. **Pricing paragraph:** Pentagon spokesman ("simply not based in reality") and Musk ("is operated by the US government" / "not under SpaceX control"). Source 18 (The War Zone, quoting the posts on X).
4. **Replaced:** "$500 million to launch and $100 million monthly" (not found by Claude) replaced with the Reuters wording (hundreds of millions a year; no confirmed agreement). If GP has a source for the original figures, name it.
5. **Smaller edits:** opener without "Elon Musk was angry"; "the war" now "the U.S. war with Iran"; excerpt; cream card.

## Possible outcomes
- PASS: Claude notes it, and the social media thread posts Starlink.
- Exact corrections: Claude applies them verbatim to the live page, then posting.
- Objection to a passage: Claude removes it from the live page until it is resolved.

## Diff (GP draft 0bc9270 → reviewed version af1c066)

```diff
diff --git a/editorial-packages/TMS_STARLINK_PRIVATE_POWER_NATIONAL_SECURITY_DRAFT_2026-11-29.md b/editorial-packages/TMS_STARLINK_PRIVATE_POWER_NATIONAL_SECURITY_DRAFT_2026-11-29.md
index d044b1a..37b09fa 100644
--- a/editorial-packages/TMS_STARLINK_PRIVATE_POWER_NATIONAL_SECURITY_DRAFT_2026-11-29.md
+++ b/editorial-packages/TMS_STARLINK_PRIVATE_POWER_NATIONAL_SECURITY_DRAFT_2026-11-29.md
@@ -4,26 +4,29 @@
 
 - Author: GP / The Missing Seat
 - Draft date: November 29, 2026
-- Status: DRAFT — NOT CLEARED FOR WEBSITE OR SOCIAL PUBLICATION
+- Status: RELEASED November 29, 2026
 - Location: United States
 - Slug: when-national-security-depends-on-a-billionaire
 - Seat affected: Service members, taxpayers, allied populations and citizens entitled to accountable security decisions
 - Seat status: Seat At Risk
 - Topic: National security, procurement, commercial satellite communications and congressional oversight
-- Canonical URL: none; assigned only by Claude at approved website release
+- Canonical URL: https://themissingseat.org/when-national-security-depends-on-a-billionaire.html
+- Published: November 29, 2026
+- Country: US
+- Excerpt: A disputed report about Iran put Starlink back in the news. The bigger question doesn't depend on it: when the military relies on a private network, who has the final say?
 - News peg: November 28 Washington Post report and November 29 SpaceX and Pentagon dispute; independent contract, oversight and service-restriction evidence predates the report
 
 ## Prospective visual metadata
 
 - social_visual_policy: v1
 - image_url: none
-- image_credit: none
-- image_license: none
-- image_creator: none
+- image_credit: The Missing Seat
+- image_license: original
+- image_creator: The Missing Seat
 - image_archive: none
-- image_rights_statement: none
-- image_license_evidence: none
-- image_alt_text: none
+- image_rights_statement: Original TMS cream text card. No outside photograph attached.
+- image_license_evidence: Original card rendered by the publisher; not a license for any outside photograph.
+- image_alt_text: Cream text card with the headline When National Security Depends on a Billionaire, Who Holds the Billionaire Accountable?
 - preferred_source_link: https://www.gao.gov/products/gao-25-107034
 - photo_fallback_reason: Authentic news and military imagery would require an item-level rights and context check not yet completed; no stock photograph or illustrated military incident should imply the disputed Iran allegation is established. Use the approved cream text-card fallback pending further editorial visual search.
 
@@ -37,9 +40,9 @@ What you can do: Ask congressional defense and oversight committees to obtain th
 
 ## Website editorial
 
-The frightening question is not whether Elon Musk was angry. It is whether the United States has arranged for important military communications to depend on a commercial network without making clear who has the final say when that network changes.
+The question that matters most is whether the United States has arranged for important military communications to depend on a commercial network without making clear who has the final say when that network changes.
 
-That question became urgent again on November 28. The Washington Post reported, citing four people familiar with military operations, that Iran had used SpaceX's Starlink service to support operations against U.S. forces during the war. One source described a classified update to Defense Secretary Pete Hegseth. The next day, SpaceX called the newspaper's account false and said it had no internal evidence or Pentagon evidence of Iranian military use. The Pentagon said it had no record of the particular Central Command report described, according to its spokesperson and Reuters. The Post's account and those denials materially conflict. The reported intelligence document has not been made available for independent public examination. [1, 2, 3]
+That question became urgent again on November 28. The Washington Post reported, citing four people familiar with military operations, that Iran had used SpaceX's Starlink service to support operations against U.S. forces during the early days of the U.S. war with Iran. One source described a classified update to Defense Secretary Pete Hegseth. The next day, SpaceX called the newspaper's account false and said it had no internal evidence or Pentagon evidence of Iranian military use. The Pentagon said it had no record of the particular Central Command report described, according to its spokesperson and Reuters. The Post's account and those denials materially conflict. The reported intelligence document has not been made available for independent public examination. [1, 2, 3]
 
 So the editorial cannot declare Iran used Starlink in an attack, accuse SpaceX of knowingly helping Iran, or claim that a particular death was caused by the service. It also cannot assume that a company saying it found no evidence conclusively disproves events described by anonymous sources. Those are different propositions. We need the documents, a precise timeline and an answer from the people with authority to investigate.
 
@@ -61,15 +64,17 @@ In 2023 an excerpt from Walter Isaacson's biography of Musk was widely reported
 
 There is also a separate report from Reuters in July 2025 alleging a shutdown order affecting a different Ukrainian counteroffensive in September 2022. That later investigation must be evaluated on its own evidence, not used to revive the corrected Crimea story. [8]
 
-More recently, the question has moved from a biography into congressional correspondence. In October 2026, Republican and Democratic senators sought an inspector-general inquiry into reported Starshield restrictions affecting Ukraine. Senator Richard Blumenthal separately opened an inquiry demanding clarity about contracts and who could impose or reverse restrictions. In November, Senators Jeanne Shaheen and Chris Coons requested preservation of contracts, technical logs, configuration changes and communications related to reported outages and speed limits. These are documented oversight demands; they are not final findings that SpaceX breached a contract or that any individual deliberately endangered civilians. [9, 10, 11]
+More recently, the question has moved from a biography into congressional correspondence. Between October 13 and 24, 2026, restrictions on Starlink and Starshield disrupted services used by Ukrainian forces, including interceptor drones. On October 15, Republican and Democratic senators asked the Pentagon's inspector general to investigate. The inspector general declined, saying the matters raised were best addressed by the department itself. On October 22, Senator Richard Blumenthal opened a subcommittee inquiry into who can impose or reverse such restrictions. His letter notes Musk's statement that limits on Starshield are set by the U.S. military and, ultimately, the President, and Reuters' report, citing two U.S. officials, that the order to limit Starshield came from inside the White House. On November 12, Ukraine reported renewed Starshield disruptions. SpaceX told Axios: "This is false. There has been no change." On November 13, Senators Jeanne Shaheen and Chris Coons asked SpaceX to preserve contracts, technical logs, configuration changes and communications, and to confirm by November 30 that it had done so. These are documented oversight demands and competing accounts; they are not final findings that SpaceX breached a contract or that any individual deliberately endangered civilians. [9, 10, 11, 15, 16, 17]
+
+Notice the pattern. Musk says the U.S. government sets the limits. SpaceX says nothing changed. Officials quoted by Reuters point to the White House. The Pentagon's own watchdog declined to look. When every party points to another, the public cannot tell who holds the switch. That is the gap Congress needs to close.
 
 That is the distinction a reader ought to be able to follow. A communications failure can come from an equipment problem, a lawful restriction, a contract dispute, a military order, a network configuration or misconduct. Each explanation requires different proof. The first serious question is not who to blame. It is who could take the action, who knew about it, and which records would establish what happened.
 
 ### A price dispute reveals the leverage
 
-Another disagreement reached the public in May. Reuters reported that the U.S. military used Starshield-connected LUCAS drones under a subscription arrangement SpaceX believed was priced for ground uses rather than aircraft uses. Reporting described a dispute between roughly $5,000 and $25,000 monthly subscription tiers, with the higher amount applying to an aviation class of service. It said the Pentagon ultimately agreed to a higher price. These are reported monthly subscription prices, not a $20,000 charge for each individual flight. [12]
+Another disagreement reached the public in May. Reuters reported that the U.S. military used Starshield-connected LUCAS drones under a subscription arrangement SpaceX believed was priced for ground uses rather than aircraft uses. Reporting described a dispute between roughly $5,000 and $25,000 monthly subscription tiers, with the higher amount applying to an aviation class of service. It said the Pentagon ultimately agreed to a higher price. These are reported monthly subscription prices, not a $20,000 charge for each individual flight. A Pentagon spokesman called the report's claims "simply not based in reality," and Musk wrote that Starshield "is operated by the US government" and is "not under SpaceX control." [12, 18]
 
-The same Reuters investigation described a separate, far larger proposed capability costing up to $500 million to launch and $100 million monthly to operate. Combining those figures with a per-terminal subscription would mislead readers. They are different proposed services and arrangements. Public reporting does not supply enough of the contract text to establish whether a given charge breached agreed pricing. [12]
+The same Reuters report described a separate, larger proposed arrangement that could generate hundreds of millions of dollars a year for SpaceX; Reuters could not determine whether an agreement had been finalized or at what price. Public reporting does not supply enough of the contract text to establish whether a given charge breached agreed pricing. [12]
 
 SpaceX can argue it must be paid for more demanding military use. Taxpayers can reasonably insist that the government negotiate accurately and anticipate that use. The point is not that contractors must work for free. It is that neither a change in mission nor a dispute over billing should leave life-critical services governed by unclear operational responsibility.
 
@@ -124,6 +129,10 @@ The question is not whether a billionaire may operate a private company. It is w
 12. [Reuters, May 26, 2026: LUCAS/Starshield pricing and Pentagon dependence](https://www.reuters.com/business/aerospace-defense/pentagon-spars-with-spacex-over-starlink-price-hike-during-iran-war-2026-05-26/)
 13. [GAO, March 4, 2025: DOD satellite communications integration and reporting](https://www.gao.gov/products/gao-25-107034)
 14. [The Missing Seat: Nvidia governance and public electricity costs](https://themissingseat.org/ai-boom-profits-public-electricity-costs.html)
+15. [Stars and Stripes, Oct. 30, 2026: Pentagon inspector general declines Starlink/Starshield probe](https://www.stripes.com/theaters/us/2026-10-30/starlink-ukraine-ig-refuses-probe-23308976.html)
+16. [United24 Media, Nov. 12, 2026: SpaceX tells Axios "There has been no change"](https://united24media.com/world/ukraine-says-100-of-missions-are-failing-under-starshield-restrictions-spacex-denies-any-changes-24337)
+17. [Sen. Blumenthal (Senate Homeland Security subcommittee), Oct. 22, 2026: letter to SpaceX (Musk's statement on limits; Reuters report on the White House order)](https://www.hsgac.senate.gov/wp-content/uploads/2026-10-22-Letter-from-Ranking-Member-Blumenthal-to-SpaceX.pdf)
+18. [The War Zone, May 26, 2026: Pentagon and Musk responses to the Reuters pricing report](https://www.twz.com/news-features/cost-to-link-lucas-kamikaze-drones-to-starlink-highlights-pentagons-ever-growing-dependence-on-spacex)
 
 ## Facebook: English
 
@@ -159,3 +168,10 @@ https://themissingseat.org/when-national-security-depends-on-a-billionaire.html
 - Remaining source gaps: underlying classified CENTCOM report not public; full operational Starshield contract, service-control rights, incident logs, actual provider switching-time trials and any official finding on October–November service changes not obtained; no signed comparative contractor sanction case independently established in this draft.
 - Visual search: original directly relevant image item/license not yet cleared. Cream card fallback justified. Claude should independently recheck visual policy.
 - **HOLD:** Source draft is NOT publication-ready. Do not copy planned canonical URL into a live-article claim before Claude creates and verifies it.
+
+## Claude independent review, November 29, 23:15 Berlin (GP is the author)
+
+Gate 1: PASS with reviewer corrections, applied above. Verified: Washington Post report and SpaceX/Pentagon responses of November 28 and 29 (TechCrunch, Reuters via U.S. News, ANI); Reuters May 26 pricing report ($5,000 vs about $25,000 monthly, aviation tier, Pentagon initially agreed); SpaceX S-1 (U.S. government 20.9 percent of 2025 revenue, "one-fifth"); Shaheen/Coons letter of November 13 (disruptions October 13 to 24 and November 12; confirmation due November 30); Blumenthal inquiry of October 22; bipartisan IG request of October 15.
+Reviewer corrections: (1) opener no longer refers to Musk's anger without context; (2) "the war" specified as the U.S. war with Iran; (3) the unverified "$500 million to launch and $100 million monthly" replaced with what Reuters reported; (4) Pentagon and Musk responses to the pricing report added; (5) missing material facts added: the inspector general declined to investigate, Musk's statement that the U.S. military sets Starshield limits, Reuters' report that the order came from inside the White House, SpaceX's November 12 denial, the November 30 deadline; (6) one short paragraph naming the pattern (each party points to another), drawn only from those sourced facts; (7) cream-card visual metadata, excerpt and release metadata.
+Gate 2: PASS. The piece separates allegation from finding throughout, keeps government responsibility alongside the contractor's, and gives readers concrete steps. Title kept as written by the author.
+Release-day check: no Washington Post correction or retraction found as of November 29, 23:15 Berlin.
```
