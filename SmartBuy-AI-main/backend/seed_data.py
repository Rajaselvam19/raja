import json
from models.database import SessionLocal, Base, engine
from models.product import Category, Product, Review
from models.user import User
from core.security import get_password_hash

def seed_database():
    db = SessionLocal()
    
    # 1. Clear existing data to prevent duplicates
    db.query(Review).delete()
    db.query(Product).delete()
    db.query(Category).delete()
    db.query(User).delete()
    db.commit()

    print("Cleared existing database tables.")

    # Create a default test user
    test_user = User(
        name="Test User",
        email="test@example.com",
        hashed_password=get_password_hash("password123")
    )
    db.add(test_user)
    db.commit()
    print("Created test user (test@example.com / password123)")

    # 2. Seed 23 categories
    categories_data = [
        {"name": "Mobiles", "slug": "mobiles", "icon_name": "📱"},
        {"name": "Laptops", "slug": "laptops", "icon_name": "💻"},
        {"name": "Tablets", "slug": "tablets", "icon_name": "📟"},
        {"name": "Smart Watches", "slug": "smart-watches", "icon_name": "⌚"},
        {"name": "Headphones", "slug": "headphones", "icon_name": "🎧"},
        {"name": "Cameras", "slug": "cameras", "icon_name": "📷"},
        {"name": "TVs", "slug": "tvs", "icon_name": "📺"},
        {"name": "Home Appliances", "slug": "home-appliances", "icon_name": "🏠"},
        {"name": "Kitchen Appliances", "slug": "kitchen-appliances", "icon_name": "🍳"},
        {"name": "Furniture", "slug": "furniture", "icon_name": "🛋️"},
        {"name": "Clothing", "slug": "clothing", "icon_name": "👕"},
        {"name": "Shoes", "slug": "shoes", "icon_name": "👟"},
        {"name": "Beauty Products", "slug": "beauty-products", "icon_name": "💄"},
        {"name": "Grocery", "slug": "grocery", "icon_name": "🍎"},
        {"name": "Books", "slug": "books", "icon_name": "📚"},
        {"name": "Gaming", "slug": "gaming", "icon_name": "🎮"},
        {"name": "Car Accessories", "slug": "car-accessories", "icon_name": "🚗"},
        {"name": "Bike Accessories", "slug": "bike-accessories", "icon_name": "🏍️"},
        {"name": "Fitness Equipment", "slug": "fitness-equipment", "icon_name": "🏋️"},
        {"name": "Office Products", "slug": "office-products", "icon_name": "💼"},
        {"name": "Baby Products", "slug": "baby-products", "icon_name": "👶"},
        {"name": "Pet Products", "slug": "pet-products", "icon_name": "🐶"},
        {"name": "Medical Devices", "slug": "medical-devices", "icon_name": "🩺"}
    ]

    category_objects = {}
    for cat in categories_data:
        c = Category(name=cat["name"], slug=cat["slug"], icon_name=cat["icon_name"])
        db.add(c)
        category_objects[cat["slug"]] = c

    db.commit()
    print(f"Seeded {len(categories_data)} categories.")

    # Get the laptops category ID
    
    laptops_cat = category_objects["laptops"]

    # 3. Seed laptop products
    
    laptops_data = [
        {
            "name": "Dell Inspiron 15 3530",
            "brand": "Dell",
            "price": 499.0,
            "original_price": 599.0,
            "discount_percent": 16.7,
            "specs": {
                "CPU": "Intel Core i3-1315U (13th Gen)",
                "RAM": "8GB DDR4",
                "Storage": "512GB M.2 NVMe SSD",
                "Display": "15.6\" FHD (1920x1080) 120Hz",
                "OS": "Windows 11 Home",
                "Weight": "1.65 kg"
            },
            "image_url": "assets/budget_laptop.png",
            "rating": 4.1,
            "review_count": 45,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0C8V3N772",
            "stock": 12,
            "reviews": [
                {
                    "rating": 4.5,
                    "positive_percent": 85.0,
                    "negative_percent": 15.0,
                    "pros": ["Lightweight", "Smooth 120Hz display", "Good keyboard travel"],
                    "cons": ["Plastic chassis feels basic", "Battery life is average (4-5 hours)"]
                },
                {
                    "rating": 3.7,
                    "positive_percent": 70.0,
                    "negative_percent": 30.0,
                    "pros": ["Value for money", "Quick boot up time"],
                    "cons": ["Webcam quality is poor", "Speakers are a bit quiet"]
                }
            ]
        },
        {
            "name": "HP Pavilion 15-eh3047nr",
            "brand": "HP",
            "price": 649.0,
            "original_price": 749.0,
            "discount_percent": 13.3,
            "specs": {
                "CPU": "AMD Ryzen 5 7530U",
                "RAM": "16GB DDR4",
                "Storage": "512GB PCIe NVMe SSD",
                "Display": "15.6\" FHD IPS Touchscreen",
                "OS": "Windows 11 Home",
                "Weight": "1.75 kg"
            },
            "image_url": "assets/business_laptop.png",
            "rating": 4.3,
            "review_count": 68,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0BWMYF67P",
            "stock": 25,
            "reviews": [
                {
                    "rating": 4.8,
                    "positive_percent": 90.0,
                    "negative_percent": 10.0,
                    "pros": ["Responsive touchscreen", "Fast multitasking", "Premium metal palm rest"],
                    "cons": ["Reflective screen", "Bloatware installed"]
                },
                {
                    "rating": 3.8,
                    "positive_percent": 75.0,
                    "negative_percent": 25.0,
                    "pros": ["Great battery (7 hours)", "Fingperprint reader works fast"],
                    "cons": ["Keyboard backlight turns off quickly", "Slight fan noise under load"]
                }
            ]
        },
        {
            "name": "Lenovo IdeaPad Slim 3 15AMN8",
            "brand": "Lenovo",
            "price": 399.0,
            "original_price": 479.0,
            "discount_percent": 16.7,
            "specs": {
                "CPU": "AMD Ryzen 3 7320U",
                "RAM": "8GB LPDDR5",
                "Storage": "256GB NVMe SSD",
                "Display": "15.0\" FHD TN Anti-glare",
                "OS": "Windows 11 Home",
                "Weight": "1.55 kg"
            },
            "image_url": "assets/budget_laptop.png",
            "rating": 3.9,
            "review_count": 32,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0C3M1N4N6",
            "stock": 8,
            "reviews": [
                {
                    "rating": 4.0,
                    "positive_percent": 80.0,
                    "negative_percent": 20.0,
                    "pros": ["Affordable price", "Quiet operation", "Decent battery life"],
                    "cons": ["TN screen has poor viewing angles", "RAM is soldered and not upgradable"]
                }
            ]
        },
        {
            "name": "ASUS VivoBook 15 M1502YA",
            "brand": "ASUS",
            "price": 429.0,
            "original_price": 499.0,
            "discount_percent": 14.0,
            "specs": {
                "CPU": "AMD Ryzen 5 5625U",
                "RAM": "8GB DDR4 (Upgradable)",
                "Storage": "512GB PCIe 3.0 SSD",
                "Display": "15.6\" FHD NanoEdge IPS",
                "OS": "Windows 11 Home",
                "Weight": "1.70 kg"
            },
            "image_url": "assets/budget_laptop.png",
            "rating": 4.2,
            "review_count": 54,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0B52B7WXP",
            "stock": 15,
            "reviews": [
                {
                    "rating": 4.5,
                    "positive_percent": 85.0,
                    "negative_percent": 15.0,
                    "pros": ["Excellent IPS screen with thin bezels", "Strong performance", "Sturdy design"],
                    "cons": ["USB-C does not support display/charging", "Plasticy lid"]
                }
            ]
        },
        {
            "name": "Acer Aspire 5 A515-58P",
            "brand": "Acer",
            "price": 459.0,
            "original_price": 529.0,
            "discount_percent": 13.2,
            "specs": {
                "CPU": "Intel Core i5-1335U (13th Gen)",
                "RAM": "8GB LPDDR5",
                "Storage": "512GB PCIe Gen4 SSD",
                "Display": "15.6\" FHD IPS widescreen",
                "OS": "Windows 11 Home",
                "Weight": "1.78 kg"
            },
            "image_url": "assets/budget_laptop.png",
            "rating": 4.0,
            "review_count": 48,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0BY3N4Q2V",
            "stock": 10,
            "reviews": [
                {
                    "rating": 4.2,
                    "positive_percent": 80.0,
                    "negative_percent": 20.0,
                    "pros": ["Powerful Core i5 processor", "Gen 4 SSD is extremely fast", "HDMI 2.1 port"],
                    "cons": ["No keyboard backlight", "RAM cannot be upgraded"]
                }
            ]
        },
        {
            "name": "Apple MacBook Air M2",
            "brand": "Apple",
            "price": 999.0,
            "original_price": 1099.0,
            "discount_percent": 9.1,
            "specs": {
                "CPU": "Apple M2 8-core CPU",
                "RAM": "8GB Unified Memory",
                "Storage": "256GB Superfast SSD",
                "Display": "13.6\" Liquid Retina with True Tone",
                "OS": "macOS Sonoma",
                "Weight": "1.24 kg"
            },
            "image_url": "assets/ultraportable_laptop.png",
            "rating": 4.8,
            "review_count": 184,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0B3C5DFD6",
            "stock": 20,
            "reviews": [
                {
                    "rating": 5.0,
                    "positive_percent": 98.0,
                    "negative_percent": 2.0,
                    "pros": ["Incredible battery (15+ hours)", "Silent fanless design", "Stunning screen, thin body", "MagSafe 3 charging"],
                    "cons": ["Supports only 1 external display", "Base storage is 256GB (a bit slow)"]
                },
                {
                    "rating": 4.6,
                    "positive_percent": 92.0,
                    "negative_percent": 8.0,
                    "pros": ["Excellent keyboard and trackpad", "Speaker quality is amazing for size"],
                    "cons": ["Prone to fingerprints (Midnight color)", "Limited ports (2x USB-C)"]
                }
            ]
        },
        {
            "name": "Apple MacBook Pro 14 M3",
            "brand": "Apple",
            "price": 1499.0,
            "original_price": 1599.0,
            "discount_percent": 6.2,
            "specs": {
                "CPU": "Apple M3 8-core CPU / 10-core GPU",
                "RAM": "16GB Unified Memory",
                "Storage": "512GB Superfast SSD",
                "Display": "14.2\" Liquid Retina XDR (120Hz ProMotion)",
                "OS": "macOS Sonoma",
                "Weight": "1.55 kg"
            },
            "image_url": "assets/ultraportable_laptop.png",
            "rating": 4.9,
            "review_count": 92,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0CM5LHWX3",
            "stock": 14,
            "reviews": [
                {
                    "rating": 5.0,
                    "positive_percent": 99.0,
                    "negative_percent": 1.0,
                    "pros": ["XDR Display is absolutely gorgeous", "120Hz ProMotion screen", "SD Card slot and HDMI port built-in", "Extremely powerful M3 chip"],
                    "cons": ["Expensive", "A bit heavier than MacBook Air"]
                }
            ]
        },
        {
            "name": "Lenovo ThinkPad L14 Gen 4",
            "brand": "Lenovo",
            "price": 799.0,
            "original_price": 929.0,
            "discount_percent": 14.0,
            "specs": {
                "CPU": "Intel Core i5-1335U vPro",
                "RAM": "16GB DDR4 (Dual Slot)",
                "Storage": "512GB PCIe Gen4 SSD",
                "Display": "14\" FHD (1920x1080) IPS Anti-glare",
                "OS": "Windows 11 Pro",
                "Weight": "1.40 kg"
            },
            "image_url": "assets/business_laptop.png",
            "rating": 4.4,
            "review_count": 39,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0C5S2M13K",
            "stock": 9,
            "reviews": [
                {
                    "rating": 4.6,
                    "positive_percent": 88.0,
                    "negative_percent": 12.0,
                    "pros": ["Legendary ThinkPad keyboard", "Fully upgradable RAM & storage", "Highly durable military-grade chassis", "Windows 11 Pro standard"],
                    "cons": ["Screen brightness is average (250 nits)", "Design is utilitarian/boring"]
                }
            ]
        },
        {
            "name": "Dell XPS 13 9315",
            "brand": "Dell",
            "price": 1199.0,
            "original_price": 1399.0,
            "discount_percent": 14.3,
            "specs": {
                "CPU": "Intel Core i7-1250U (12th Gen)",
                "RAM": "16GB LPDDR5 Dual Channel",
                "Storage": "512GB PCIe NVMe SSD",
                "Display": "13.4\" FHD+ (1920x1200) InfinityEdge",
                "OS": "Windows 11 Home",
                "Weight": "1.17 kg"
            },
            "image_url": "assets/ultraportable_laptop.png",
            "rating": 4.5,
            "review_count": 112,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0B5JZW6H5",
            "stock": 16,
            "reviews": [
                {
                    "rating": 4.7,
                    "positive_percent": 92.0,
                    "negative_percent": 8.0,
                    "pros": ["Thinnest & lightest XPS ever", "Beautiful InfinityEdge thin-bezel screen", "Solid aluminum chassis"],
                    "cons": ["No headphone jack (requires adapter)", "Only 2 Thunderbolt 4 ports"]
                }
            ]
        },
        {
            "name": "HP Victus 16-r0073cl",
            "brand": "HP",
            "price": 849.0,
            "original_price": 999.0,
            "discount_percent": 15.0,
            "specs": {
                "CPU": "Intel Core i5-13500HX (13th Gen)",
                "RAM": "16GB DDR5 4800MHz",
                "Storage": "512GB PCIe Gen4 SSD",
                "GPU": "NVIDIA GeForce RTX 4050 6GB GDDR6",
                "Display": "16.1\" FHD 144Hz IPS micro-edge",
                "OS": "Windows 11 Home",
                "Weight": "2.30 kg"
            },
            "image_url": "assets/gaming_laptop.png",
            "rating": 4.3,
            "review_count": 82,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0C3M1N4N7",
            "stock": 14,
            "reviews": [
                {
                    "rating": 4.5,
                    "positive_percent": 85.0,
                    "negative_percent": 15.0,
                    "pros": ["Excellent gaming performance", "144Hz screen is buttery smooth", "Good thermals with dual fans"],
                    "cons": ["Heavy and bulky", "Chassis is mostly plastic", "Short battery life under gaming (1.5 hours)"]
                }
            ]
        },
        {
            "name": "Acer Nitro V 15 ANV15-51",
            "brand": "Acer",
            "price": 699.0,
            "original_price": 799.0,
            "discount_percent": 12.5,
            "specs": {
                "CPU": "Intel Core i5-13420H (13th Gen)",
                "RAM": "8GB DDR5 (Upgradable)",
                "Storage": "512GB Gen4 SSD",
                "GPU": "NVIDIA GeForce RTX 3050 6GB GDDR6",
                "Display": "15.6\" FHD 144Hz IPS display",
                "OS": "Windows 11 Home",
                "Weight": "2.10 kg"
            },
            "image_url": "assets/gaming_laptop.png",
            "rating": 4.1,
            "review_count": 46,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0CJGLBWP5",
            "stock": 11,
            "reviews": [
                {
                    "rating": 4.3,
                    "positive_percent": 82.0,
                    "negative_percent": 18.0,
                    "pros": ["Cheapest RTX gaming laptop", "DDR5 RAM is fast", "Good gaming frame rates"],
                    "cons": ["8GB RAM is low (needs upgrade)", "Screen colors look slightly washed out"]
                }
            ]
        },
        {
            "name": "ASUS TUF Gaming F15 FX507VU",
            "brand": "ASUS",
            "price": 899.0,
            "original_price": 1049.0,
            "discount_percent": 14.3,
            "specs": {
                "CPU": "Intel Core i7-13620H (13th Gen)",
                "RAM": "16GB DDR5 4800MHz",
                "Storage": "1TB PCIe 4.0 NVMe SSD",
                "GPU": "NVIDIA GeForce RTX 4060 8GB GDDR6",
                "Display": "15.6\" FHD 144Hz G-Sync IPS",
                "OS": "Windows 11 Home",
                "Weight": "2.20 kg"
            },
            "image_url": "assets/gaming_laptop.png",
            "rating": 4.5,
            "review_count": 107,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0C3M1N4N8",
            "stock": 18,
            "reviews": [
                {
                    "rating": 4.8,
                    "positive_percent": 93.0,
                    "negative_percent": 7.0,
                    "pros": ["RTX 4060 runs any modern game", "Generous 1TB SSD", "MIL-STD durability rating", "G-Sync screen"],
                    "cons": ["Fan gets very loud in Turbo Mode", "Power brick is heavy"]
                }
            ]
        },
        {
            "name": "Lenovo Legion Slim 5 16APH8",
            "brand": "Lenovo",
            "price": 1099.0,
            "original_price": 1299.0,
            "discount_percent": 15.4,
            "specs": {
                "CPU": "AMD Ryzen 7 7840HS",
                "RAM": "16GB DDR5 5600MHz",
                "Storage": "512GB M.2 PCIe Gen4 SSD",
                "GPU": "NVIDIA GeForce RTX 4060 8GB GDDR6 (140W)",
                "Display": "16\" WQXGA (2560x1600) IPS 165Hz",
                "OS": "Windows 11 Home",
                "Weight": "2.40 kg"
            },
            "image_url": "assets/gaming_laptop.png",
            "rating": 4.6,
            "review_count": 64,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0C3M1N4N9",
            "stock": 15,
            "reviews": [
                {
                    "rating": 4.8,
                    "positive_percent": 92.0,
                    "negative_percent": 8.0,
                    "pros": ["Gorgeous 2560x1600 display", "Top tier Ryzen 7 HS processor", "Premium cooling system", "Clean aesthetic"],
                    "cons": ["Battery life is mediocre", "Power adapter is massive"]
                }
            ]
        },
        {
            "name": "Acer Predator Helios 16 PH16-71",
            "brand": "Acer",
            "price": 1399.0,
            "original_price": 1649.0,
            "discount_percent": 15.2,
            "specs": {
                "CPU": "Intel Core i7-13700HX (13th Gen)",
                "RAM": "16GB DDR5 4800MHz",
                "Storage": "1TB PCIe Gen4 SSD",
                "GPU": "NVIDIA GeForce RTX 4070 8GB GDDR6",
                "Display": "16\" WQXGA (2560x1600) 240Hz IPS",
                "OS": "Windows 11 Home",
                "Weight": "2.60 kg"
            },
            "image_url": "assets/gaming_laptop.png",
            "rating": 4.7,
            "review_count": 51,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0B5JZW6H6",
            "stock": 7,
            "reviews": [
                {
                    "rating": 4.9,
                    "positive_percent": 96.0,
                    "negative_percent": 4.0,
                    "pros": ["Blazing fast 240Hz screen", "Flagship HX processor", "Incredible gaming scores", "RGB customization is detailed"],
                    "cons": ["Extremely heavy (2.6 kg)", "Poor battery runtime (2 hours)"]
                }
            ]
        },
        {
            "name": "HP Spectre x360 14-eu0097nr",
            "brand": "HP",
            "price": 1249.0,
            "original_price": 1449.0,
            "discount_percent": 13.8,
            "specs": {
                "CPU": "Intel Core Ultra 7 155H",
                "RAM": "16GB LPDDR5x 7467MHz",
                "Storage": "1TB PCIe Gen4 NVMe SSD",
                "Display": "14\" 2.8K (2880x1800) OLED Touch 120Hz",
                "OS": "Windows 11 Home",
                "Weight": "1.44 kg"
            },
            "image_url": "assets/ultraportable_laptop.png",
            "rating": 4.7,
            "review_count": 89,
            "availability": True,
            "amazon_link": "https://www.amazon.com/dp/B0CM5LHWX4",
            "stock": 13,
            "reviews": [
                {
                    "rating": 4.9,
                    "positive_percent": 95.0,
                    "negative_percent": 5.0,
                    "pros": ["Gorgeous 2.8K OLED display", "Intel Ultra AI-boost chip", "Flexible 360-degree hinge", "Superb stylus included"],
                    "cons": ["Expensive", "Soldered RAM (no upgrades)"]
                }
            ]
        }
    ]
    

    for lap in laptops_data:
        reviews_data = lap.pop("reviews", [])
        p = Product(
            name=lap["name"],
            brand=lap["brand"],
            price=lap["price"],
            original_price=lap["original_price"],
            discount_percent=lap["discount_percent"],
            specs=lap["specs"],
            image_url=lap["image_url"],
            rating=lap["rating"],
            review_count=lap["review_count"],
            availability=lap["availability"],
            amazon_link=lap["amazon_link"],
            stock=lap["stock"],
            category_id=laptops_cat.id
        )
        db.add(p)
        db.flush()  # Flushes to DB so product gets an ID for foreign keys

        # Seed reviews for product
        for rev in reviews_data:
            r = Review(
                product_id=p.id,
                rating=rev["rating"],
                positive_percent=rev["positive_percent"],
                negative_percent=rev["negative_percent"],
                pros=rev["pros"],
                cons=rev["cons"]
            )
            db.add(r)

    db.commit()
    db.close()
    print("Database seeding completed successfully.")

if __name__ == "__main__":
    # Ensure database tables exist first
    Base.metadata.create_all(bind=engine)
    seed_database()
