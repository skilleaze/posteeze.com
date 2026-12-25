// Facts, words and links for Posteeze. Change them here, then run node seo/build.mjs
const fill = (t, c, l = "") => t.replace(/\{c\}/g, c.name).replace(/\{l\}/g, l);
export const B = {
 "name": "Posteeze",
 "site": "https://www.posteeze.com",
 "out": "public",
 "mode": "folder",
 "theme": "#121417",
 "og": "/assets/og-image.png",
 "icons": "<link rel=\"icon\" href=\"/assets/favicon.ico\">\n<link rel=\"icon\" type=\"image/svg+xml\" href=\"/assets/icon.svg\">",
 "fonts": "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600&display=swap",
 "logo": "<img src=\"/assets/logo-text-dark.svg\" alt=\"Posteeze\">",
 "nav": [
  [
   "How it works",
   "/#how"
  ],
  [
   "Features",
   "/#features"
  ],
  [
   "Pricing",
   "/#pricing"
  ]
 ],
 "cta": [
  "Start free for a month",
  "https://app.posteeze.com"
 ],
 "cta2": [
  "Compare plans",
  "/#pricing"
 ],
 "trust": "First month of posting free. No card needed.",
 "end": [
  "Let your next month of posts plan itself.",
  "Start free, connect your channels and approve your first post today."
 ],
 "foot": "Posteeze by Skilleaze Global LLP. support@posteeze.com",
 "footLinks": [
  [
   "Privacy",
   "/privacy/"
  ],
  [
   "Terms",
   "/terms/"
  ]
 ],
 "whatHeads": [
  "How it works",
  "Why it helps",
  "What it does for you"
 ],
 "useHead": "Ideas for businesses in {city}",
 "descEnd": "First month of posting free.",
 "ldType": "SoftwareApplication",
 "ldCat": "BusinessApplication",
 "time": "Posts are planned in your own time zone, so holidays and quiet days are easy to skip.",
 "sectors": {
  "port": "Share shipment tips, arrivals and services that importers ask about, and show the people behind them.",
  "tour": "Post rooms, dishes and local events while the season is on, even on your busiest days.",
  "health": "Turn common patient questions into clear, careful posts that you check before they go out.",
  "edu": "Show courses, results and campus life before each intake, on the channels students use.",
  "it": "Explain what your team does with short project stories, tips and open roles.",
  "gov": "Publish notices and useful services in simple words, on time.",
  "agri": "Show what is fresh, how it is grown and where people in {city} can buy it.",
  "ind": "Show machines, quality checks and finished work to win trust with buyers.",
  "retail": "Post new arrivals, offers and opening hours every week without hiring a team.",
  "fin": "Explain products simply, with every post approved before it appears.",
  "con": "Show progress, floor plans and finished homes in posts and short videos.",
  "energy": "Share safety, projects and people in a steady, professional tone.",
  "craft": "Let the work speak with close photos, reels and the story of how it is made.",
  "media": "Plan teasers, launches and behind the scenes clips around each release."
 },
 cityH1: (c) => fill("Social media on autopilot in {c}", c),
 cityLead: (c) => fill("Posteeze plans, designs and publishes social media for businesses in {c}, while you approve.", c),
 cityLine: (c) => fill("People here look at social pages before they visit or call, so a quiet page costs more than it seems.", c),
 lang: (c, l) => fill("You can post in {l}. Tell Posteeze which language to use for each brand.", c, l),
 local: (s, c) => [fill("Can I use Posteeze in {c}?", c), ({})[c.slug] || fill("Yes. Posteeze works in the browser, so businesses in {c} can sign up and start the same day.", c)],
};
