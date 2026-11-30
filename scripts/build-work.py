"""Writes the three case-study pages (work/*.html, Georgian in the markup) and js/i18n-work.js (English).
Run from the portfolio folder:  python scripts/build-work.py
Edit the text here, not in the generated files."""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

SHARED = {
    "back": ("ყველა პროექტი", "All projects"),
    "csRole": ("როლი", "Role"),
    "csRoleV": ("დიზაინი და დეველოპმენტი", "Design and development"),
    "csType": ("ტიპი", "Type"),
    "csStack": ("სტეკი", "Stack"),
    "csStatus": ("სტატუსი", "Status"),
    "csStatusV": ("საჩვენებელი პროექტი, ონლაინ", "Demo project, live"),
    "hOverview": ("მიმოხილვა", "Overview"),
    "hProblem": ("პრობლემა", "The problem"),
    "hSolution": ("გადაწყვეტა", "The solution"),
    "hFeatures": ("ძირითადი ფუნქციები", "Main functionality"),
    "hDesign": ("დიზაინის გადაწყვეტილებები", "Design decisions"),
    "hTech": ("ტექნოლოგიები", "Technology stack"),
    "hScreens": ("ეკრანები", "Screens"),
    "demoNote": ("ეს საჩვენებელი პროექტია: პროდუქტები, სასტუმროები, განცხადებები და აგენტები გამოგონილია, ფოტოები კი Unsplash-იდანაა. ფუნქციონალი რეალურია და მისი კოდი ღიაა.",
                 "This is a demonstration project: the products, hotels, listings and agents are fictional and the photographs come from Unsplash. The functionality is real and its code is open."),
    "viewLive": ("საიტის ნახვა", "View live project"),
    "nextLabel": ("შემდეგი პროექტი", "Next project"),
    "ctaT": ("გინდათ მსგავსი თქვენი ბიზნესისთვის?", "Want something like this for your business?"),
    "ctaStart": ("პროექტის დაწყება", "Start a project"),
    "brand": ("ლუკა", "Luka"),
    "skip": ("მთავარ შინაარსზე გადასვლა", "Skip to main content"),
    "nWork": ("პროექტები", "Projects"),
    "nContact": ("კონტაქტი", "Contact"),
    "footRole": ("ვებ-დეველოპერი · თბილისი", "Web developer · Tbilisi"),
    "phoneCap": ("ტელეფონზე", "On a phone"),
}

PROJECTS = [
    {
        "slug": "kera", "name": "Kera", "url": "https://kera-shop.vercel.app", "repo": "https://github.com/lukazurash/kera-shop",
        "kind": ("ონლაინ მაღაზია", "E-commerce"),
        "stack": "Next.js · Supabase",
        "title_ka": "Kera — ონლაინ მაღაზიის პროექტის აღწერა | ლუკა",
        "desc_ka": "როგორ აიწყო Kera, ავეჯის ონლაინ მაღაზია საქართველოსთვის: კატალოგი, კალათა, შეკვეთა, ანგარიშები და ადმინ პანელი.",
        "lead": ("ავეჯისა და სახლის ნივთების ონლაინ მაღაზია, აწყობილი ისე, როგორც რეალური ბიზნესი იმუშავებდა: კატალოგიდან შეკვეთამდე და ადმინ პანელამდე.",
                 "An online store for furniture and home goods, built the way a real business would run one: from the catalogue to checkout to the admin panel."),
        "overview": ("Kera არის საჩვენებელი ონლაინ მაღაზია ქართული ბაზრისთვის. ფასები ლარშია, ტექსტები მარტივია, ხოლო ყველა ნაბიჯი, რომელსაც მყიდველი ან მფლობელი გადის, ბოლომდეა აწყობილი.",
                     "Kera is a demonstration online store for the Georgian market. Prices are in lari, the copy is plain, and every step a shopper or an owner goes through is built all the way."),
        "problem": ("ბევრი მცირე მაღაზია Instagram-სა და პირად შეტყობინებებში ყიდის: ფასს ყოველ ჯერზე ეკითხებიან, შეკვეთები ჩატში იკარგება, მარაგის კონტროლი კი ხელით ხდება.",
                    "Many small shops sell through Instagram and direct messages: every customer asks for the price, orders get lost in chats and stock is tracked by hand."),
        "solution": ("მაღაზია, სადაც მყიდველი თავად პოულობს ნივთს, ხედავს ფასს და მარაგს და აფორმებს შეკვეთას, მფლობელი კი ერთ პანელში ხედავს შეკვეთებს და ცვლის პროდუქტებს, ფასებს და ფასდაკლებებს.",
                     "A store where shoppers find the product themselves, see the price and stock and place the order, while the owner sees every order in one panel and changes products, prices and discounts."),
        "features": [
            (("კატალოგი და ფილტრები", "Catalogue and filters"), ("კატეგორიები, ძებნა, ფასისა და ფერის ფილტრები, დალაგება.", "Categories, search, price and colour filters, sorting.")),
            (("პროდუქტის გვერდი", "Product pages"), ("ფოტოები, ფერის არჩევა, მარაგის სტატუსი და მსგავსი ნივთები.", "Photos, colour options, stock status and related products.")),
            (("კალათა და სურვილები", "Cart and wishlist"), ("ინახება ვიზიტებს შორის, რომ მყიდველი ნივთს არ კარგავდეს.", "Kept between visits so shoppers never lose what they picked.")),
            (("შეკვეთის გაფორმება", "Checkout"), ("მიწოდების მისამართი, გადახდის მეთოდის არჩევა და შეკვეთის შეჯამება.", "Delivery address, choice of payment method and an order summary.")),
            (("მომხმარებლის ანგარიში", "Customer accounts"), ("შეკვეთების ისტორია და შენახული მისამართები.", "Order history and saved addresses.")),
            (("ადმინ პანელი", "Admin panel"), ("პროდუქტები, კატეგორიები, შეკვეთები, მომხმარებლები და ფასდაკლებები.", "Products, categories, orders, customers and discounts.")),
        ],
        "design": [
            ("ღია, თბილი ფერები და დიდი ფოტოები: მთავარი გმირი პროდუქტია, ინტერფეისი კი უკანა პლანზე რჩება.", "Light, warm colours and large photographs: the product is the hero and the interface stays in the background."),
            ("ტელეფონზე ყველაფერი ერთი ხელით კეთდება: ფილტრები, კალათა და შეკვეთის ღილაკი ყოველთვის ხელმისაწვდომია.", "On a phone everything works with one hand: filters, the cart and the order button are always within reach."),
            ("ფასები და მიწოდების პირობები ყოველთვის წინასწარ ჩანს, რომ მყიდველს კითხვა არ დარჩეს.", "Prices and delivery terms are always shown up front, so shoppers are never left with a question."),
        ],
        "tech": ["Next.js (App Router)", "React", "TypeScript", "Supabase (Postgres, Auth)", "Tailwind CSS", "Vercel"],
        "shots": [("kera-shop", ("კატალოგი ფილტრებით", "The catalogue with filters")), ("kera-product", ("პროდუქტის გვერდი", "A product page"))],
        "cover": "kera-home",
        "mobile": "kera-mobile",
    },
    {
        "slug": "solenne", "name": "Solenne", "url": "https://solenne-hotels.vercel.app", "repo": "https://github.com/lukazurash/solenne",
        "kind": ("სასტუმროების დაჯავშნის პლატფორმა", "Hotel booking platform"),
        "stack": "Next.js · Supabase",
        "title_ka": "Solenne — სასტუმროს დაჯავშნის პროექტის აღწერა | ლუკა",
        "desc_ka": "როგორ აიწყო Solenne, პრემიუმ სასტუმროების დაჯავშნის პლატფორმა: ძებნა თარიღებით, რუკა, ოთახის არჩევა, დაჯავშნა და ადმინ პანელი.",
        "lead": ("პრემიუმ სასტუმროების კოლექცია სრული დაჯავშნის პროცესით: თარიღების არჩევიდან ფასის გაანგარიშებამდე და დადასტურებამდე.",
                 "A collection of premium hotels with a complete booking flow: from choosing dates to the price breakdown and confirmation."),
        "overview": ("Solenne არის საჩვენებელი პლატფორმა, რომელიც ცხრა გამოგონილ სასტუმროს ექვს რეალურ მიმართულებაზე აერთიანებს. მიზანი იყო, რომ სტუმარს ძვირადღირებული სასტუმროს ჯავშნისას იგივე სიმშვიდე ჰქონოდა, რაც თავად სასტუმროშია.",
                     "Solenne is a demonstration platform bringing together nine fictional hotels in six real destinations. The goal was for booking a luxury stay to feel as calm as the stay itself."),
        "problem": ("ბევრ სასტუმროს ჯავშანი ჯერ კიდევ ზარით ან ელფოსტით მიაქვს: სტუმარი ფასს და თავისუფალ ოთახებს დაუყოვნებლივ ვერ ხედავს და ხშირად სხვა საიტზე მიდის.",
                    "Many hotels still take bookings by phone or email: guests cannot see prices and free rooms straight away, and often book elsewhere."),
        "solution": ("ძებნა თარიღებით და სტუმრებით, მხოლოდ თავისუფალი ოთახები, ფასი ღამეების მიხედვით (შაბათ-კვირის ფასით) და დაჯავშნა რამდენიმე ნაბიჯში. ადმინ პანელიდან კი ოთახები, ფასები, ხელმისაწვდომობა და ჯავშნები იმართება.",
                     "Search by dates and guests, only rooms that are actually free, a night-by-night price (weekend rates included) and booking in a few steps. The admin panel manages rooms, prices, availability and reservations."),
        "features": [
            (("ძებნა თარიღებით", "Date search"), ("კალენდარი, სტუმრების და ოთახების რაოდენობა, ფასისა და ტიპის ფილტრები.", "A calendar, guest and room counts, price and type filters.")),
            (("რუკა", "Map"), ("სასტუმროები რუკაზე, სიასთან სინქრონიზებული.", "Hotels on a map, in sync with the list.")),
            (("სასტუმროს გვერდი", "Hotel pages"), ("გალერეა, კეთილმოწყობა, ახლომდებარე ადგილები და ოთახები ფოტოებით.", "A gallery, amenities, nearby places and rooms with photos.")),
            (("დაჯავშნის პროცესი", "Booking flow"), ("ოთახის არჩევა, სტუმრის მონაცემები და ფასის დეტალური გაანგარიშება.", "Room choice, guest details and a detailed price breakdown.")),
            (("სტუმრის ანგარიში", "Guest accounts"), ("ჯავშნები, შენახული სასტუმროები და პროფილი.", "Trips, saved hotels and a profile.")),
            (("ადმინ პანელი", "Admin panel"), ("სასტუმროები, ოთახები, ხელმისაწვდომობა, ჯავშნები და სტუმრები.", "Hotels, rooms, availability, reservations and guests.")),
        ],
        "design": [
            ("სპილოს ძვლის ფერი, ნახშირისფერი და ზეთისხილისფერი, დახვეწილი სერიფული შრიფტით: ფუფუნება ხმამაღალი ფერების გარეშე.", "Ivory, charcoal and olive with a refined serif: luxury without loud colours."),
            ("რეიტინგი ჩანს მხოლოდ რეალური შეფასებებისას, ნიმუში შეფასებები კი ასეთად არის მონიშნული: არანაირი გამოგონილი ციფრები.", "Ratings appear only when there are real reviews, and sample reviews are labelled as samples: no invented numbers."),
            ("ფასი ყოველთვის ღამეების მიხედვით ჩანს, რომ სტუმარმა ზუსტად იცოდეს, რას იხდის.", "The price is always shown night by night, so guests know exactly what they are paying for."),
        ],
        "tech": ["Next.js (App Router)", "TypeScript", "Supabase (Postgres, Auth, RLS)", "Leaflet", "Motion", "Tailwind CSS", "Vercel"],
        "shots": [("solenne-stays", ("სასტუმროების ძებნა", "Searching the hotels")), ("solenne-hotel", ("სასტუმროს გვერდი", "A hotel page"))],
        "cover": "solenne-home",
        "mobile": "solenne-mobile",
    },
    {
        "slug": "aldera", "name": "Aldera", "url": "https://aldera-delta.vercel.app", "repo": "https://github.com/lukazurash/aldera",
        "kind": ("უძრავი ქონების მარკეტპლეისი", "Real estate marketplace"),
        "stack": "Next.js · Supabase · MapLibre",
        "title_ka": "Aldera — უძრავი ქონების პლატფორმის აღწერა | ლუკა",
        "desc_ka": "როგორ აიწყო Aldera, უძრავი ქონების მარკეტპლეისი საქართველოსთვის: ძებნა რუკაზე, განცხადების გვერდები, აგენტის კაბინეტი და მოდერაცია.",
        "lead": ("უძრავი ქონების მარკეტპლეისი საქართველოსთვის: რუკაზე ძებნა, აგენტების კაბინეტი სტატისტიკით და ადმინისტრატორის მოდერაცია, ორ ენაზე.",
                 "A real estate marketplace for Georgia: map search, an agent workspace with analytics and administrator moderation, in two languages."),
        "overview": ("Aldera არის საჩვენებელი პლატფორმა 26 გამოგონილი განცხადებით თბილისში, ბათუმში, ქუთაისში, გუდაურსა და მცხეთაში. აქ შედის ყველაფერი, რაც რეალურ საიტს სჭირდება: მყიდველის, აგენტის და ადმინისტრატორის მხარე.",
                     "Aldera is a demonstration platform with 26 fictional listings in Tbilisi, Batumi, Kutaisi, Gudauri and Mtskheta. It covers everything a real marketplace needs: the buyer's side, the agent's side and the administrator's."),
        "problem": ("ბინის ძებნა ხშირად ნიშნავს ასობით მსგავს განცხადებას, ფასებს სხვადასხვა ვალუტაში და აგენტს, რომელსაც ვერ უკავშირდები. აგენტები კი ვერ ხედავენ, რომელი განცხადება მუშაობს.",
                    "Looking for a flat often means hundreds of similar listings, prices in different currencies and agents who are hard to reach. Agents, in turn, cannot see which listings are working."),
        "solution": ("ძებნა რეალური ფილტრებით და რუკაზე, ფასები ნებისმიერ ვალუტაში ეროვნული ბანკის დღევანდელი კურსით, განცხადების გვერდი პირდაპირი კონტაქტით და აგენტის კაბინეტი, სადაც ჩანს ნახვები და მოთხოვნები.",
                     "Search with real filters and on a map, prices in any currency at the National Bank of Georgia's daily rate, listing pages with direct contact, and an agent workspace that shows views and leads."),
        "features": [
            (("რუკაზე ძებნა", "Map search"), ("ფასები ყოველ ნიშნულზე, კლასტერები და ძებნა რუკის გადაადგილებისას.", "Prices on every pin, clustering and search as you move the map.")),
            (("ფილტრები და შედარება", "Filters and comparison"), ("ფასი, ფართი, ოთახები, კეთილმოწყობა; ოთხამდე ბინის შედარება.", "Price, area, rooms, amenities; side-by-side comparison of up to four.")),
            (("განცხადების გვერდი", "Listing pages"), ("გალერეა, რუკა, მახასიათებლები და აგენტთან კონტაქტი ან ნახვის დაჯავშნა.", "A gallery, map, specifications and contact or viewing requests.")),
            (("აგენტის კაბინეტი", "Agent workspace"), ("ნახვებისა და მოთხოვნების გრაფიკები და განცხადების 7-ნაბიჯიანი ოსტატი.", "Charts of views and leads and a seven-step listing wizard.")),
            (("მოდერაცია", "Moderation"), ("ადმინისტრატორი ამოწმებს განცხადებებს, აგენტებს და საჩივრებს.", "An administrator reviews listings, agents and reports.")),
            (("ორი ენა და სამი ვალუტა", "Two languages, three currencies"), ("ქართული და ინგლისური; ლარი, დოლარი და ევრო.", "Georgian and English; lari, dollars and euros.")),
        ],
        "design": [
            ("მუქი ფონი და ერთი თბილი ოქროსფერი აქცენტი: ფოტოები და ფასები ყველაზე კარგად ჩანს.", "A dark background with a single warm gold accent, so photographs and prices stand out."),
            ("„დადასტურებული“ ნიშანი ჩანს მხოლოდ მაშინ, როცა ადმინისტრატორმა დოკუმენტები შეამოწმა. ნიმუში განცხადებები ასეთად არის მონიშნული.", "A listing is marked verified only after an administrator has checked documents. Sample listings say so."),
            ("ტელეფონზე ფასი და აგენტთან კონტაქტის ღილაკი ყოველთვის ეკრანის ქვედა ნაწილშია.", "On a phone, the price and the contact button always stay at the bottom of the screen."),
        ],
        "tech": ["Next.js (App Router)", "TypeScript", "Supabase (Postgres, Auth, Storage, Realtime)", "MapLibre GL", "Recharts", "Tailwind CSS", "Vercel"],
        "shots": [("aldera-map", ("ძებნა რუკაზე", "Searching on the map")), ("aldera-property", ("განცხადების გვერდი", "A listing page"))],
        "cover": "aldera-home",
        "mobile": "aldera-mobile",
    },
]

e = html.escape
EN = {k: v[1] for k, v in SHARED.items()}
ICON_ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
ICON_BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'


def tx(key, pair, tag="span", attrs=""):
    """Georgian in the markup, English into the dictionary."""
    EN[key] = pair[1]
    return f'<{tag} data-i18n="{key}"{attrs}>{e(pair[0])}</{tag}>'


def page(p, nxt):
    s = p["slug"]
    feats = "".join(
        f'<li class="reveal">{tx(f"{s}F{i}t", t, "h3")}{tx(f"{s}F{i}", d, "p")}</li>' for i, (t, d) in enumerate(p["features"], 1)
    )
    design = "".join(tx(f"{s}D{i}", d, "p") for i, d in enumerate(p["design"], 1))
    tech = "".join(f"<li>{e(x)}</li>" for x in p["tech"])
    shots = "".join(
        f'<figure class="reveal"><div class="frame"><img src="../img/work/{img}-800.webp" srcset="../img/work/{img}-800.webp 800w, ../img/work/{img}.webp 1440w" '
        f'sizes="(min-width: 600px) 46vw, 92vw" width="1440" height="900" loading="lazy" alt="{e(p["name"])}: {e(cap[1])}"></div>'
        f'<figcaption>{tx(f"{s}C{i}", cap, "span")}</figcaption></figure>'
        for i, (img, cap) in enumerate(p["shots"], 1)
    )
    mobile = (
        f'<figure class="reveal"><div class="frame mobile"><div class="phone"><img src="../img/work/{p["mobile"]}.webp" width="390" height="844" loading="lazy" alt="{e(p["name"])} on a phone"></div></div>'
        f'<figcaption>{tx("phoneCap", SHARED["phoneCap"], "span")}</figcaption></figure>'
    )
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "CreativeWork", "name": p["name"], "url": f"https://lukazurash.github.io/work/{s}.html",
        "about": p["kind"][1], "author": {"@type": "Person", "name": "Luka", "url": "https://lukazurash.github.io/"},
        "image": f"https://lukazurash.github.io/img/work/{p['cover']}.webp", "isBasedOn": p["url"],
    }, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="ka">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p["title_ka"])}</title>
<meta name="description" content="{e(p["desc_ka"])}">
<link rel="canonical" href="https://lukazurash.github.io/work/{s}.html">
<meta name="theme-color" content="#0b0b0c">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Luka — Web development">
<meta property="og:title" content="{e(p["name"])} — {e(p["kind"][0])}">
<meta property="og:description" content="{e(p["desc_ka"])}">
<meta property="og:url" content="https://lukazurash.github.io/work/{s}.html">
<meta property="og:image" content="https://lukazurash.github.io/img/work/{p["cover"]}.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Noto+Sans+Georgian:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/site.css?v=3">
<script>document.documentElement.classList.add("js");try{{var l=new URLSearchParams(location.search).get("lang")||localStorage.getItem("lk-lang");if(l==="en"||l==="ka")document.documentElement.lang=l}}catch(e){{}}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body data-page="{s}">
{tx("skip", SHARED["skip"], "a", ' class="skip" href="#main"')}
<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="../" aria-label="Luka, home"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9"/><path d="M11 8v16h10"/></svg>{tx("brand", SHARED["brand"])}</a>
    <div class="nav-end">
      <div class="lang" role="group" aria-label="Language / ენა"><button type="button" data-lang="ka" aria-pressed="true">ქარ</button><button type="button" data-lang="en" aria-pressed="false">EN</button></div>
      <a class="btn btn-primary btn-sm" href="../#contact">{tx("ctaStart", SHARED["ctaStart"])}</a>
    </div>
  </div>
</header>

<main id="main">
  <section class="cs-hero">
    <div class="wrap">
      <a class="back enter" href="../#work">{ICON_BACK}{tx("back", SHARED["back"])}</a>
      <h1 class="enter d1">{e(p["name"])}</h1>
      {tx(f"{s}Lead", p["lead"], "p", ' class="lead enter d2"')}
      <div class="cta enter d3">
        <a class="btn btn-primary" href="{p["url"]}" target="_blank" rel="noopener">{tx("viewLive", SHARED["viewLive"])}{ICON_ARROW}</a>
        <a class="btn" href="{p["repo"]}" target="_blank" rel="noopener">GitHub{ICON_ARROW}</a>
      </div>
      <dl class="cs-meta enter d4">
        <div><dt>{tx("csType", SHARED["csType"])}</dt><dd>{tx(f"{s}Kind", p["kind"])}</dd></div>
        <div><dt>{tx("csRole", SHARED["csRole"])}</dt><dd>{tx("csRoleV", SHARED["csRoleV"])}</dd></div>
        <div><dt>{tx("csStack", SHARED["csStack"])}</dt><dd>{e(p["stack"])}</dd></div>
        <div><dt>{tx("csStatus", SHARED["csStatus"])}</dt><dd>{tx("csStatusV", SHARED["csStatusV"])}</dd></div>
      </dl>
      <div class="cs-cover enter d5">
        <a class="frame" href="{p["url"]}" target="_blank" rel="noopener"><img src="../img/work/{p["cover"]}-800.webp" srcset="../img/work/{p["cover"]}-800.webp 800w, ../img/work/{p["cover"]}.webp 1440w" sizes="92vw" width="1440" height="900" alt="{e(p["name"])}: {e(p["kind"][1])}, home page" fetchpriority="high"></a>
      </div>
    </div>
  </section>

  <div class="wrap">
    <section class="cs-block reveal"><h2>{tx("hOverview", SHARED["hOverview"], "span")}</h2><div class="body">{tx(f"{s}Overview", p["overview"], "p")}<p class="note">{tx("demoNote", SHARED["demoNote"], "span")}</p></div></section>
    <section class="cs-block reveal"><h2>{tx("hProblem", SHARED["hProblem"], "span")}</h2><div class="body">{tx(f"{s}Problem", p["problem"], "p")}</div></section>
    <section class="cs-block reveal"><h2>{tx("hSolution", SHARED["hSolution"], "span")}</h2><div class="body">{tx(f"{s}Solution", p["solution"], "p")}</div></section>
    <section class="cs-block"><h2 class="reveal">{tx("hFeatures", SHARED["hFeatures"], "span")}</h2><ul class="fgrid">{feats}</ul></section>
    <section class="cs-block"><h2 class="reveal">{tx("hScreens", SHARED["hScreens"], "span")}</h2><div class="gallery">{shots}{mobile}</div></section>
    <section class="cs-block reveal"><h2>{tx("hDesign", SHARED["hDesign"], "span")}</h2><div class="body">{design}</div></section>
    <section class="cs-block reveal"><h2>{tx("hTech", SHARED["hTech"], "span")}</h2><div class="body"><ul class="chips">{tech}</ul></div></section>
    <nav class="next" aria-label="More">
      <a class="np" href="{nxt["slug"]}.html"><small>{tx("nextLabel", SHARED["nextLabel"], "span")}</small><b>{e(nxt["name"])} →</b></a>
      <div><p class="note" style="margin:0 0 .8rem">{tx("ctaT", SHARED["ctaT"], "span")}</p><a class="btn btn-primary" href="../#contact">{tx("ctaStart", SHARED["ctaStart"])}{ICON_ARROW}</a></div>
    </nav>
  </div>
</main>

<footer class="foot">
  <div class="wrap foot-in">
    <a class="brand" href="../"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9"/><path d="M11 8v16h10"/></svg>{tx("brand", SHARED["brand"])} <small data-i18n="footRole">{e(SHARED["footRole"][0])}</small></a>
    <nav aria-label="Footer"><a href="../#work">{tx("nWork", SHARED["nWork"])}</a><a href="../#contact">{tx("nContact", SHARED["nContact"])}</a><a href="https://github.com/lukazurash" target="_blank" rel="noopener">GitHub</a></nav>
    <p>© 2026 {tx("brand", SHARED["brand"])}</p>
  </div>
</footer>
<script src="../js/i18n.js?v=1"></script>
<script src="../js/i18n-work.js?v=1"></script>
<script src="../js/site.js?v=1"></script>
</body>
</html>
'''


(ROOT / "work").mkdir(exist_ok=True)
for i, p in enumerate(PROJECTS):
    (ROOT / "work" / f"{p['slug']}.html").write_text(page(p, PROJECTS[(i + 1) % len(PROJECTS)]), encoding="utf-8")
(ROOT / "js" / "i18n-work.js").write_text(
    "/* Generated by scripts/build-work.py: English text for the case-study pages. */\nObject.assign(window.EN, "
    + json.dumps(EN, ensure_ascii=False, indent=1) + ");\n", encoding="utf-8")
print("wrote", ", ".join(f"work/{p['slug']}.html" for p in PROJECTS), "and js/i18n-work.js with", len(EN), "keys")
