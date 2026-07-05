from models.database import SessionLocal
from models.product import Category, Product, Review, SearchQuery, AIResult
from models.user import User
import random

db = SessionLocal()

# ---------- CATEGORY MAP ----------
categories = {
    c.slug: c.id
    for c in db.query(Category).all()
}

# ---------- FUNCTION ----------
def add_products(category_slug, brand_products):

    if category_slug not in categories:
        print(f"Category {category_slug} not found")
        return

    category_id = categories[category_slug]

    for brand, products in brand_products.items():

        for name in products:

            price = random.randint(300, 2000)

            product = Product(
                name=name,
                brand=brand,
                category_id=category_id,

                price=price,
                original_price=price+random.randint(50,250),
                discount_percent=random.randint(5,25),

                specs={
                    "RAM":random.choice(["6GB","8GB","12GB","16GB"]),
                    "Storage":random.choice(["128GB","256GB","512GB","1TB"]),
                    "Display":random.choice([
                        "6.1 inch",
                        "6.5 inch",
                        "6.7 inch",
                        "15.6 inch",
                        "14 inch"
                    ])
                },

                image_url="assets/default.png",

                rating=round(random.uniform(4.0,5.0),1),

                review_count=random.randint(50,500),

                availability=True,

                amazon_link="https://amazon.com",

                stock=random.randint(5,40)
            )

            db.add(product)

    db.commit()

    print(category_slug,"completed")
mobile_products = {

    "Apple":[
        "iPhone 15",
        "iPhone 15 Plus",
        "iPhone 15 Pro",
        "iPhone 15 Pro Max",
        "iPhone 16",
        "iPhone 16 Plus",
        "iPhone 16 Pro",
        "iPhone 16 Pro Max"
    ],

    "Samsung":[
        "Galaxy S24",
        "Galaxy S24+",
        "Galaxy S24 Ultra",
        "Galaxy A55",
        "Galaxy A35",
        "Galaxy M55",
        "Galaxy M35",
        "Galaxy F55"
    ],

    "OnePlus":[
        "OnePlus 12",
        "OnePlus 12R",
        "Nord 4",
        "Nord CE4",
        "Nord CE4 Lite"
    ],

    "Google":[
        "Pixel 9",
        "Pixel 9 Pro",
        "Pixel Fold",
        "Pixel 8a"
    ],

    "Xiaomi":[
        "Xiaomi 14",
        "Redmi Note 13",
        "Redmi Note 13 Pro",
        "Poco X6",
        "Poco F6"
    ]
}

add_products("mobiles",mobile_products)
laptop_products={

"Dell":[
"Inspiron 15",
"Vostro 15",
"Latitude 5540",
"XPS 13",
"Alienware M16"
],

"HP":[
"Pavilion 15",
"Victus 16",
"EliteBook 840",
"ProBook 450",
"Spectre x360"
],

"Lenovo":[
"IdeaPad Slim 3",
"ThinkPad L14",
"Legion 5",
"Yoga Slim 7",
"LOQ 15"
],

"ASUS":[
"Vivobook 15",
"Zenbook 14",
"TUF Gaming F15",
"ROG Strix G16",
"ExpertBook"
],

"Acer":[
"Aspire 5",
"Nitro V15",
"Predator Helios",
"Swift Go",
"TravelMate"
],

"Apple":[
"MacBook Air M2",
"MacBook Air M3",
"MacBook Pro 14",
"MacBook Pro 16"
]

}

add_products("laptops",laptop_products)
print("DONE")
db.close()