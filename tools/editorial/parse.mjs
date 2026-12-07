import { readFileSync } from 'node:fs';
const { parsePackage, releaseProblems } = await import((process.env.TMS_PUBLISHER||'../tms-social-publisher')+'/lib/package-parser.js');
for (const f of process.argv.slice(2)) {
  const p = parsePackage(readFileSync(f,'utf8'), { path: f.replace(/.*the-missing-seat\//,'') });
  const probs = releaseProblems(p, { now: new Date(), maxAgeDays: 14 });
  console.log(f.split('/').pop(), JSON.stringify({status:p.status??p.lifecycle, url:p.articleUrl, country:p.country, seat:p.seatStatus, langs:Object.keys(p.posts||p.variants||{}), visual:p.visual?.policy??p.socialVisualPolicy, notes:p.notes}), 'problems:', JSON.stringify(probs));
}
