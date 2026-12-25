// Send changed addresses to IndexNow (Bing, Yandex and others). Google does not use IndexNow.
// Run: node seo/indexnow.mjs                 -> sends every address in the sitemaps
//      node seo/indexnow.mjs /about/ /dubai/  -> sends only these
import fs from "node:fs";
const KEY = "8934a67ea7f313a254936ac1d4155917", HOST = "www.posteeze.com", SITE = "https://" + HOST;
let urls = process.argv.slice(2).map((u) => (u.startsWith("http") ? u : SITE + u));
if (!urls.length) for (const f of ["sitemap.xml", "sitemap-cities.xml", "sitemap-guides.xml"]) {
  const p = new URL("../public/" + f, import.meta.url);
  if (fs.existsSync(p)) urls.push(...[...fs.readFileSync(p, "utf8").matchAll(/<loc>(.*?)<\/loc>/g)].map((m) => m[1]));
}
const res = await fetch("https://api.indexnow.org/indexnow", {
  method: "POST",
  headers: { "Content-Type": "application/json; charset=utf-8" },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: SITE + "/" + KEY + ".txt", urlList: urls }),
});
console.log("IndexNow", res.status, urls.length, "addresses");
