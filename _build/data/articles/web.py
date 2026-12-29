"""Articles about building a website (Zac, December 26, 2026: research the questions people ask about building or buying a website, answer them, and write an article for each).

Twenty articles, each with four more questions under it: a hundred answers. The other eighty get an article of their own in weekly batches, the ones people actually search first (Search Console will say which).
Every price was read from the source listed under the article on December 26, 2026. Builders change prices often: recheck a whole article at once and set `up`.
Rechecked on December 27, 2026, from Wix's own pages: Business is $39 a month paid yearly ($468, not $432), and Wix does sell monthly billing ($24, $36, $46). The three articles that said otherwise carry that date; their other prices were read again the same day.
What's Zac's own in these: this site. How it's built, what's on it and what Google did with it are facts from the repo and from Search Console, so keep them true when the site changes.
"""
UP = "2026-12-26"
WIX = ("Wix plan prices for the first year, Gizmodo", "https://gizmodo.com/best-website-builder/wix/pricing")
WIXT = ("Wix pricing and the free plan, Tech.co, updated September 3, 2026", "https://tech.co/website-builders/wix-free")
WIXP = ("Wix Premium plans (Wix, December 2026)", "https://www.wix.com/blog/wix-premium-plans")
WIXF = ("Is Wix free? Yearly and monthly prices (Wix, December 2026)", "https://www.wix.com/blog/is-wix-free")
WIXX = ("Wix: exporting or embedding your Wix site elsewhere", "https://support.wix.com/en/article/exporting-or-embedding-your-wix-site-elsewhere")
SQ = ("Squarespace pricing, Website Builder Expert, updated August 28, 2026", "https://www.websitebuilderexpert.com/website-builders/squarespace/squarespace-pricing/")
SQM = ("Squarespace monthly prices, Style Factory", "https://www.stylefactoryproductions.com/squarespace-pricing")
WF = ("Webflow plan prices, Carly", "https://www.usecarly.com/blog/webflow-pricing/")
WFH = ("Webflow: updated pricing and simplified plans for May 2026", "https://help.webflow.com/hc/en-us/articles/51059955082387")
WPD = ("How much does WordPress cost? DreamHost", "https://dreamhost.com/blog/wordpress-site-cost/")
WPB = ("WordPress pricing and hosting cost, Bluehost", "https://bluehost.com/in/blog/wordpress-hosting-prices")
HOST = ("How much does it cost to build a website in 2026? Hostinger", "https://www.hostinger.com/tutorials/website-cost")
WEBFX = ("Website costs in 2026, WebFX", "https://www.webfx.com/blog/web-design/website-costs/")
FIV = ("Website design costs, Fiverr", "https://www.fiverr.com/resources/guides/graphic-design/website-design-costs")
FRESH = ("How much do web designers charge? FreshBooks, updated August 5, 2026", "https://www.freshbooks.com/hub/estimates/how-much-do-web-designers-charge")
UENI = ("Affordable website design: what it really costs in 2026, UENI", "https://ueni.com/blog/affordable-website-design/")
ELT = ("How long does it take to build a website? Elementor", "https://elementor.com/blog/how-long-does-it-take-to-build-a-website/")
WBET = ("Building a website: how long does it take? Website Builder Expert", "https://www.websitebuilderexpert.com/?p=59138")
GDD = ("How much does a domain name cost? GoDaddy, May 20, 2026", "https://www.godaddy.com/resources/skills/how-much-domain-name-cost")
NSILO = ("Cheapest domain registrars in 2026: five-year cost, NameSilo", "https://www.namesilo.com/blog/en/domain-name-search/cheapest-domain-registrars-in-2026-5-year-total-cost-compared")
GDM = ("Website maintenance cost, GoDaddy", "https://www.godaddy.com/resources/skills/website-maintenance-cost")
NSM = ("How much does website maintenance cost in 2026? Network Solutions", "https://www.networksolutions.com/blog/website-maintenance-cost/")
B12M = ("Website maintenance costs in 2026, B12", "https://www.b12.io/resource-center/website-design/business/the-ultimate-guide-to-website-maintenance-costs-in-2026/")
SHOP = ("Shopify pricing in 2026, Shero Commerce, checked October 1, 2026", "https://sherocommerce.com/shopify-pricing/")
SHOPN = ("Shopify pricing and plans, NerdWallet", "https://www.nerdwallet.com/article/small-business/shopify-pricing")
SHOPW = ("Shopify pricing: plans and fees, Website Builder Expert", "https://www.websitebuilderexpert.com/shopify-pricing")
HUB = ("Which types of form fields lower landing page conversions? HubSpot", "https://blog.hubspot.com/blog/tabid/6307/bid/6746/Which-Types-of-Form-Fields-Lower-Landing-Page-Conversions.aspx")
NPD = ("How form length impacts conversion rate, NP Digital, December 2024", "https://neilpatel.com/marketing-stats/conversion-rate-by-form-fields/")
ADO = ("The dos and don’ts of designing web forms, Adobe", "https://blog.adobe.com/en/publish/2018/07/09/less-dos-donts-designing-web-forms")
CXL = ("Should you really reduce form fields? CXL", "https://cxl.com/blog/reduce-form-fields/")
GOO = ("Ask Google to recrawl your URLs, Google Search Central", "https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl")
SER = ("Google’s data on crawling, indexing and serving timelines, Search Engine Roundtable, October 5, 2026", "https://www.seroundtable.com/google-search-crawling-indexing-serving-timelines-42225.html")
CHR = ("A milestone for Chrome security: marking HTTP as “not secure”, Google, July 24, 2018", "https://blog.google/products/chrome/milestone-chrome-security-marking-http-not-secure/")
CFL = ("HTTPS or bust: Chrome’s plan to label sites as “Not Secure”, Cloudflare", "https://blog.cloudflare.com/https-or-bust-chromes-plan-to-label-sites-as-not-secure/")
B12A = ("Five questions to ask when building a website, B12", "https://www.b12.io/resource-center/website-design/5-questions-to-ask-when-building-a-website.html")
MINE = ("How I build websites that tell a story", "/websites/")

ARTICLES = [
dict(slug="how-much-does-a-website-cost", g="web", up="2026-12-27", tone="t-blue", pic="suit-hand", cap="Me beside the cage, making a point",
     q="How much does a website cost in 2026?", title="How Much Does a Website Cost in 2026? Real Prices",
     desc="What a website costs in 2026 if you build it yourself, hire a freelancer or hire an agency, with the yearly bills nobody mentions and the source for every price.",
     short="Building it yourself on Wix, Squarespace or WordPress costs about $200 to $470 for the first year. A freelancer charges $500 to $5,000 for a small site. An agency starts around $3,000. On top of that come the address, about $10 to $20 a year, and upkeep.",
     body=["It’s like asking what a fight pays: it depends who’s doing the work. So here are the three ways to get a website, with prices read on December 27, 2026.",
           ("h", "Three ways to get a website"),
           ("table", ["", "What you pay", "Who does the work"], [
               ["Build it yourself", "Wix: $204 to $468 for the first year. Squarespace: $19 to $99 a month, billed yearly. WordPress: about $415 for the first year of a typical business site", "You"],
               ["A freelancer", "$500 to $5,000 and up. Most small business projects land between $1,000 and $5,000", "They build. Ask who writes"],
               ["An agency", "$3,000 to $30,000 and up", "A team"]]),
           "The builders look cheap because the price is per month and the work is yours. You pick the template, write every word, find the photos and fix it when it breaks on a phone.",
           ("h", "The bills that come every year"),
           ("ul", ["**The address.** A .com is $10 to $20 a year. Watch the renewal price, not the first year’s.", "**Hosting.** Included with Wix and Squarespace. With WordPress it’s yours to buy.", "**Upkeep.** GoDaddy puts a small business site at $50 to $500 a month if you pay somebody to look after it."]),
           ("h", "The cheapest way"),
           "Wix, Webflow and WordPress.com have free plans. You get their address in place of your own, and on Wix their ads. With your own address, Webflow Basic is $15 a month, Wix Light is $17 and Squarespace Basic is $19, all billed yearly.",
           ("h", "Wix or Squarespace"),
           ("table", ["", "Wix", "Squarespace"], [
               ["Cheapest paid plan", "Light, $17 a month", "Basic, $19 a month"],
               ["Billed", "The year up front: $204", "The year up front: $228"],
               ["Top self-serve plan", "Business Elite, $159 a month", "Advanced, $99 a month"],
               ["If you pay monthly", "Light is $24", "Basic is $25"],
               ["Free plan", "Yes, with Wix ads and a wixsite.com address", "No, a 14-day trial"]]),
           "Neither price includes the writing, the photos or your time.",
           ("h", "WordPress"),
           "The software is free. A working site on it isn’t. This is a typical first year, by DreamHost’s estimate.",
           ("table", ["", "Cost"], [
               ["WordPress itself", "Free"],
               ["Managed hosting", "About $240 a year"],
               ["The address", "About $15 a year"],
               ["A premium theme", "$20 to $100, once"],
               ["Plugins", "$0 to $200"],
               ["Total", "About $415"]]),
           ("h", "Shopify"),
           ("table", ["Plan", "Paid monthly", "Paid yearly, per month"], [
               ["Basic", "$39", "$29"],
               ["Grow", "$105", "$79"],
               ["Advanced", "$399", "$299"],
               ["Plus", "From $2,300", ""]]),
           "Card fees on each sale come on top. For a handful of products, a page with prices and a payment link is enough.",
           ("h", "The address"),
           ("table", ["Registrar", "First year", "Renewal"], [
               ["GoDaddy", "$0.01, if you buy three years", "$22.99"],
               ["IONOS", "$1", "$20"],
               ["Domain.com", "$5", "$32.99"],
               ["Namecheap", "$10.98", "$18.48"],
               ["NameSilo", "$11.05", "$11.05"]]),
           "The first three rows are from GoDaddy’s own comparison, dated May 20, 2026. The last two are from NameSilo’s. Register the address yourself, in your own name, and turn on auto-renew.",
           ("h", "Hosting"),
           ("table", ["Kind", "Price", "Good for"], [
               ["Included in a builder", "Nothing extra", "Wix, Squarespace, Webflow sites"],
               ["Shared hosting", "$3 to $10 a month", "A blog or a small WordPress site"],
               ["Managed WordPress hosting", "About $240 a year", "A business site you don’t want to babysit"],
               ["A small personal site, all in", "$0 to $30 a month", "A few pages"]]),
           ("h", "Upkeep"),
           ("table", ["Kind of site", "A month", "A year"], [
               ["Personal site or blog", "$5 to $75", "$60 to $900"],
               ["Small to medium business", "$50 to $500", "$600 to $6,000"],
               ["Online store", "$300 to $1,000", "$3,600 to $12,000"]]),
           "Those are GoDaddy’s figures. Ask how many changes a month are included, and what happens to your site if you stop paying.",
           ("h", "What a web designer charges"),
           "A freelancer charges about $75 an hour, or $500 to $5,000 for a small site. Before you pay anybody, ask who writes the words, whose name the address is in, what you pay each month after it’s live, and whether you get the files if you leave.",
           ("h", "What mine costs"),
           "This site is plain files. There’s no builder under it and no builder’s monthly plan keeping it alive. It has more than a hundred pages. I said what I wanted, sent my photos and videos, and checked every page.",
           "I now build them for other people the same way. [The prices are here](/websites/): $490 if you send me everything, $990 if I interview you first.",
           "Want the three-year bill for each way, with your own hours counted? [Run the numbers](/website-cost-calculator/).",
           ("pic", "site-home", "The front page of this site, December 2026")],
     qa=[("How much does a small business website cost?", "Hiring it out, most small business sites cost $1,000 to $5,000 from a freelancer and $3,000 and up from an agency. Building it yourself on a website builder is about $200 to $470 for the first year, plus your time."),
         ("How much does a website cost per month?", "On a builder, $17 to $39 a month covers most personal and small business plans at Wix, billed yearly. A site somebody built for you has no monthly builder fee, only hosting and whatever care you pay for."),
         ("Why are websites so expensive?", "Because the price is mostly somebody’s time: planning, writing, design, building and testing on phones. An agency puts a team on it, which is why agency sites start in the thousands."),
         ("Is $500 a fair price for a website?", "It’s the bottom of what freelancers charge. Fiverr’s own guide puts freelance web design at $500 to $5,000 and up per project, so at $500 expect a few pages built on a template."),
         ("Is Wix free?", "Wix has a free plan, but it shows Wix ads and uses a Wix address instead of your own. To use your own address you need a paid plan, which starts at $17 a month billed yearly."),
         ("Why is my domain renewal more expensive than the first year?", "Registrars sell the first year cheap to win you, then charge the normal price. GoDaddy’s own table shows a .com at one cent for the first year and $22.99 on renewal."),
         ("Do I have to pay monthly for a website?", "Only if it’s on a builder or you want somebody to look after it. A site made of plain files that you host yourself has no monthly builder fee. You still renew the address every year."),
         ("Is an SSL certificate free?", "It can be. Let’s Encrypt gives them out free and automatically, and many hosts include one. Paid standard certificates run $10 to $70 a year."),
         ("What is the difference between a domain and hosting?", "The domain is your address, rented by the year. Hosting is the computer the site lives on. You point one at the other."),
         ("Is WordPress better than Wix?", "They’re different deals. WordPress gives you more control and a site you can move, but you look after it. Wix looks after hosting and updates for you, but the site has to stay on Wix.")],
     src=[WIXP, WIXF, WIXT, SQ, SQM, WF, WPD, WPB, HOST, B12M, SHOP, SHOPN, GDD, NSILO, GDM, FIV, FRESH, UENI, WEBFX, NSM, MINE], rel=["website-builder-vs-custom-website", "does-a-fighter-need-a-website", "wix-alternatives"]),

dict(slug="does-a-fighter-need-a-website", g="web", up=UP, tone="t-red", pic="mcring", cap="On the microphone at Saigon Superfights",
     q="Does a fighter need a website?", title="Does a Fighter Need a Website? A Promoter’s View",
     desc="A fighter’s website does one job: it lets a promoter or a sponsor understand you in two minutes. What to put on it, from somebody who books fights.",
     short="If you want sponsors or want to be booked, yes. A promoter or a sponsor gives you about two minutes. A website puts your record, your best video, your story and your contact on one page they can send to their boss. A social profile makes them scroll for it.",
     body=["I’ve matched fights across borders, and I’ve asked companies to back my events. Here’s what the people on the other side of the table need from you.",
           ("h", "What a matchmaker needs to see"),
           "Your record, a fight on video, where you train and who answers for you. In [how to become an MMA fighter](/articles/how-to-become-an-mma-fighter/) I listed what a matchmaker looks for. One line on it is “people will watch because of you”. A page shows that faster than two years of posts.",
           ("h", "What a sponsor is buying"),
           "Your story and your audience. A bigger company wants your story, told well, with their name on it. A link to a clean page is easy to pass on to whoever signs. A profile they have to scroll through isn’t.",
           ("h", "What goes on a fighter’s site"),
           ("ul", ["**Your record,** with dates, opponents and events.", "**One video.** Your best minute.", "**Your story.** Why you fight. This is what sponsors buy.", "**Your numbers.** Followers and views, with the date you counted.", "**Who to contact.**"]),
           ("pic", "ssf2-banners", "Sponsors’ banners at Saigon Superfights II"),
           ("h", "If you already have Instagram"),
           "If people only need your latest post, Instagram is enough. You need a website when somebody has to find one thing fast: your prices, your record, your next event, how to book you.",
           "In December 2026, TikTok stopped letting its videos play inside other websites. I had to change every card on a page of TikToks about my gym, so they open on TikTok instead. Your own address stays the way you left it.",
           ("h", "The five pages"),
           ("ul", ["**The front page.** Your name, what you do in one line, your face, one button.", "**Your story.** The long version, with photos. People read it more than you’d think.", "**Your work.** Fights, projects, clients, results. Dates and names.", "**Book or contact.** What you offer, what it costs, a short form.", "**Answers.** Whatever lands in your messages every week."]),
           ("h", "The contact form"),
           "Ask only for what you need to send the first reply: a name, one way to reach them and what they need. In NP Digital’s 2024 study of 404 landing pages, forms with one field converted at 18.2 percent and forms with four at 9.9 percent.",
           ("h", "Getting it on Google"),
           "Add the site to Search Console and send a sitemap. Google says crawling takes a few days to a few weeks. On December 26, 2026, this site had 100 pages and Google had 5 of them in its index. Nobody can promise where you’ll rank.",
           ("h", "It works for gyms and events too"),
           "My sponsor page has three packages with prices and the names of everybody who has backed my events. Nobody has to ask what it costs.",
           "I wrote more about the sponsor side in [how fighters get sponsored](/articles/how-to-get-sponsored-as-a-fighter/). If you want the page built, [that’s here](/websites/)."],
     qa=[("What should a fighter put on a website?", "Your record with dates and opponents, your best video, why you fight, your follower and view numbers with a date, and who to contact."),
         ("Do MMA promoters look at fighters’ social media?", "Yes. It’s usually the first place they look. What they need from it is your record, a fight video and a contact, which is why having those on one page helps."),
         ("Does a martial arts gym need a website?", "A gym gets the same questions every day: where, when, how much, who teaches. A website answers them before anybody has to message you."),
         ("How do I make a sponsorship page?", "Say what a sponsor gets, what it costs and who has backed you before. Use real numbers with the date you counted them. Mine has three packages with prices."),
         ("Is a Facebook page enough for a small business?", "It’s enough to be found by people who already use Facebook. It doesn’t give you your own address, it can’t be laid out your way, and Facebook decides who sees each post."),
         ("Can I use a Linktree instead of a website?", "For a handful of links, yes. It’s a list, though. It can’t hold your story, your prices or a page Google will show for your name."),
         ("Why is my website not showing up on Google?", "Usually because Google hasn’t found it or hasn’t chosen to keep it yet. Check Search Console: it shows which pages are in and why the others aren’t."),
         ("Do I need a blog on my website?", "Only if you’ll keep writing it. An empty blog looks worse than none. A page of answers to real questions does the same job and doesn’t go stale as fast.")],
     src=[("My sponsor page", "/sponsor/"), ("Fight matchmaking", "/book/#events"), ("How fighters get sponsored", "/articles/how-to-get-sponsored-as-a-fighter/"), ("BAM Media’s videos, which now open on TikTok", "/the-jungle-grind/bam/"), NPD, GOO, MINE],
     rel=["how-to-get-sponsored-as-a-fighter", "how-much-does-a-website-cost", "website-builder-vs-custom-website"]),

dict(slug="website-builder-vs-custom-website", g="web", up=UP, tone="t-blue", pic="suit-smile", cap="On set, in a suit and tie",
     q="Website builder or custom website: what’s the difference?", title="Website Builder vs Custom Website: The Difference",
     desc="A builder rents you a template you fill in yourself. A custom site is made for you and belongs to you. How to tell which one you need.",
     short="A builder like Wix or Squarespace rents you a template and the tools to fill it in yourself, for a monthly fee. A custom website is made for you, around what you have to say, and you own the result. Builders cost less money. Custom costs less of your time.",
     body=["One is a hired suit. The other is made for you. Both get you into the wedding.",
           ("h", "Side by side"),
           ("table", ["", "A builder", "A custom site"], [
               ["Who builds it", "You", "Somebody else"],
               ["How you pay", "Every month, for as long as it’s up", "Once, plus hosting"],
               ["Where it starts", "A template", "Your story and your photos"],
               ["If you leave", "A Wix site can’t be moved", "You take the files"],
               ["Changing things", "You log in and do it", "You ask, or you learn the files"]]),
           ("h", "A builder is the right call when"),
           ("ul", ["You want to change things yourself, often.", "You like the templates and one fits.", "You need a store. Shopify exists for that."]),
           ("h", "Custom is the right call when"),
           ("ul", ["You don’t fit a template. Most people with a real story don’t.", "You’d rather talk for an hour than write for a month.", "You want to own it outright."]),
           ("h", "Build it yourself or hire someone"),
           "Build it yourself if you have free evenings, like this kind of work and the site is a few pages. Hire somebody if the site has a job to do, like bookings or sponsors, or if it’s been half built for six months.",
           ("table", ["", "Money", "Your time"], [
               ["Do it yourself", "About $200 to $470 for the first year", "All of it"],
               ["A freelancer", "$500 to $5,000 and up", "The writing, the photos and the feedback"],
               ["An agency", "$3,000 to $30,000 and up", "Meetings and feedback"]]),
           "Ask who writes the words. Often it’s still you.",
           ("h", "How long it takes"),
           ("table", ["", "Doing it yourself", "A professional"], [
               ["A simple site, 1 to 5 pages", "1 to 3 days", "1 to 2 weeks"],
               ["A small business site, 5 to 15 pages", "1 to 2 weeks", "4 to 8 weeks"],
               ["A small online store", "3 to 6 weeks", "8 to 12 weeks"]]),
           "Those are Elementor’s figures. Most of the time goes on waiting for words and photos. I do one in seven days, because I interview you and write it from what you said.",
           ("h", "Can you move a Wix site?"),
           "No. Wix says its sites run on Wix’s own system and can’t be hosted anywhere else. You can move your address if it’s eligible, export blog posts and copy your words and photos. The pages and the design have to be rebuilt.",
           "Register the address in your own name and keep your original photos in a folder of your own.",
           ("h", "What custom used to cost, and what’s changed"),
           "Custom meant an agency and a bill that starts at $3,000. That’s still true at an agency.",
           "My site is custom. More than a hundred pages, five colours, one typeface, forms made for one job each. [I do the same for other people now](/websites/), from $490."],
     qa=[("Is a custom website better than Wix?", "It depends on the job. Custom fits you exactly and you own it. Wix costs less up front and lets you change things yourself, but the site has to stay on Wix."),
         ("What is a template website?", "A site made by filling a ready-made layout with your words and photos. Builders work this way, and so do many cheap freelance jobs."),
         ("Can I switch from a website builder to a custom site later?", "Yes, but it’s a rebuild. Your words and photos carry over. The layout doesn’t."),
         ("Do custom websites cost more to maintain?", "Not always. A custom WordPress site needs updates. A custom site made of plain files has almost nothing to maintain beyond hosting."),
         ("What do I need to give a web designer?", "Your photos and videos, your logo if you have one, links to your pages and the words, or at least the facts. Ask whether writing is included. Often it isn’t."),
         ("Do I own my website on Wix?", "You own your words and photos. The site itself only runs on Wix, so if you stop paying or leave, the pages don’t come with you."),
         ("Can you build a website in a day?", "A one-page site on a builder, yes. Hostinger says a single page can be made within a day. A site with several pages, your own words and your own photos takes longer because of the writing.")],
     src=[WIXX, WIXT, WIX, SQ, FIV, WEBFX, ELT, WBET, HOST, ("How long it takes to create a website, Hostinger", "https://www.hostinger.com/ph/tutorials/how-long-it-takes-to-create-website/"), SHOPW, MINE], rel=["how-much-does-a-website-cost", "does-a-fighter-need-a-website", "wix-alternatives"]),
]
