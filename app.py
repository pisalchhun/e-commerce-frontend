from flask import Flask, render_template, session

app = Flask(__name__)

products = [
    {"id": 1, "title": "Face Cream", "image": "/static/image/p1.jpg", "price": 9.99, "category": "Face Care", "description": "Moisturizes and nourishes skin for a healthy glow. Enriched with vitamins and natural extracts, it helps improve skin texture, reduce dryness, and leave your face feeling soft, smooth, and rejuvenated."},
    {"id": 2, "title": "Rounlab Sunscreen", "image": "/static/image/p2.jpg", "price": 11.11, "category": "Face Care", "description": "Protects your skin from harmful UV rays with a lightweight formula. It absorbs quickly without leaving a greasy residue, prevents sunburn, premature aging, and helps maintain an even skin tone."},
    {"id": 3, "title": "Dr Althea 345 Cream", "image": "/static/image/p3.webp", "price": 14.44, "category": "Face Care", "description": "Hydrating cream that restores moisture and smooths skin texture. Formulated with soothing ingredients to reduce irritation, it supports skin elasticity and gives your face a radiant, youthful appearance."},
    {"id": 4, "title": "Seoul 1988 Serum", "image": "/static/image/-4.webp", "price": 12.22, "category": "Face Care", "description": "Brightening serum to improve skin radiance and clarity. It targets dullness, uneven skin tone, and dark spots, leaving your skin luminous, refreshed, and naturally glowing."},
    {"id": 5, "title": "APLB Cream", "image": "/static/image/p5.webp", "price": 9.99, "category": "Face Care", "description": "Gentle cream that keeps skin soft and hydrated all day. Its lightweight texture absorbs easily while soothing irritation and providing long-lasting moisture for sensitive skin."},
    {"id": 6, "title": "Torriden Acid Serum", "image": "/static/image/p6.webp", "price": 8.55, "category": "Face Care", "description": "Exfoliating serum to refine pores and smooth skin. Contains mild acids to remove dead skin cells, reduce blackheads, and promote a clearer, healthier complexion."},
    {"id": 7, "title": "Axis-Y Cream", "image": "/static/image/p7.webp", "price": 11.22, "category": "Face Care", "description": "Soothes irritated skin and balances moisture levels. Perfect for sensitive skin types, it calms redness, strengthens the skin barrier, and provides lasting hydration."},
    {"id": 8, "title": "Numbuzin Serum", "image": "/static/image/p8.webp", "price": 13.33, "category": "Face Care", "description": "Calms sensitive skin while providing hydration. Enriched with botanical extracts, it reduces inflammation, smooths texture, and leaves skin soft, supple, and comfortable."},

    {"id": 9, "title": "Fino Hair Mask", "image": "/static/image/h2.webp", "price": 15.55, "category": "Hair Care", "description": "Deep conditioning mask that strengthens and repairs hair. Infused with proteins and natural oils, it restores shine, reduces breakage, and leaves hair smooth, soft, and manageable."},
    {"id": 10, "title": "&Honey Hair Serum", "image": "/static/image/h1.jpg", "price": 11.11, "category": "Hair Care", "description": "Adds shine and smoothness to frizzy or dry hair. Lightweight formula tames flyaways, nourishes strands, and protects against environmental damage for silky, healthy-looking hair."},
    {"id": 11, "title": "Aromatica Hair Tonic", "image": "/static/image/h3.webp", "price": 14.44, "category": "Hair Care", "description": "Revitalizes scalp and promotes healthier hair growth. Enriched with botanical extracts, it strengthens roots, improves scalp circulation, and supports thicker, fuller hair."},
    {"id": 12, "title": "KAO Hair Spray", "image": "/static/image/h4.webp", "price": 12.22, "category": "Hair Care", "description": "Strong hold spray that keeps hair styled all day. Provides flexible hold without stiffness, adds shine, and resists humidity for a flawless finish."},
    {"id": 13, "title": "Anukatin Hair Tonic", "image": "/static/image/h5.jpg", "price": 9.99, "category": "Hair Care", "description": "Nourishes scalp and prevents hair breakage. Supports hair strength, improves elasticity, and leaves hair feeling revitalized and healthy."},
    {"id": 14, "title": "UNOVE Treatment", "image": "/static/image/h6.webp", "price": 8.55, "category": "Hair Care", "description": "Repairs damaged hair and restores softness. Deeply penetrates the hair shaft to strengthen and repair split ends, leaving hair smooth, manageable, and shiny."},
    {"id": 15, "title": "&Honey Hair Oil", "image": "/static/image/h7.webp", "price": 11.22, "category": "Hair Care", "description": "Smooths frizz and strengthens hair from roots to tips. Enriched with natural oils, it nourishes, protects, and adds a radiant shine to all hair types."},
    {"id": 16, "title": "CartaLyar Serum", "image": "/static/image/h8.webp", "price": 13.33, "category": "Hair Care", "description": "Soothes irritated scalp while hydrating hair. Lightweight formula balances moisture, reduces itchiness, and supports healthier, stronger hair growth."},

    {"id": 17, "title": "Amuse Jel-Fit Tint", "image": "/static/image/m1.webp", "price": 15.55, "category": "Make Up", "description": "Vibrant lip tint with smooth and long-lasting color. Its gel formula provides a bright, even, and natural finish that keeps lips hydrated and comfortable all day."},
    {"id": 18, "title": "Hince Cushion", "image": "/static/image/m2.webp", "price": 11.11, "category": "Make Up", "description": "Lightweight cushion foundation for flawless skin coverage. Blends seamlessly to cover imperfections, even out skin tone, and provide a radiant, natural finish."},
    {"id": 19, "title": "Lilybyred Cheek Balm", "image": "/static/image/m3.webp", "price": 14.44, "category": "Make Up", "description": "Creamy cheek balm for a natural rosy glow. Moisturizes while giving a soft, blendable color that enhances your complexion effortlessly."},
    {"id": 20, "title": "Hince Glow Get Tint", "image": "/static/image/m4.jpeg", "price": 12.22, "category": "Make Up", "description": "Adds a glossy tint for bright and dewy lips. Smooth application ensures long-lasting hydration and a fresh, luminous look throughout the day."},
    {"id": 21, "title": "Dasique Lip Gloss", "image": "/static/image/m5.webp", "price": 9.99, "category": "Make Up", "description": "Shiny lip gloss that enhances lip volume and shine. Non-sticky formula keeps lips comfortable while adding a luscious, reflective finish."},
    {"id": 22, "title": "Romand Eye Palettes", "image": "/static/image/m6.webp", "price": 8.55, "category": "Make Up", "description": "Multiple eye shades for versatile makeup looks. Smooth, blendable pigments allow endless creativity, from everyday natural to dramatic evening looks."},
    {"id": 23, "title": "Aou Tint Balm", "image": "/static/image/m7.jpeg", "price": 11.22, "category": "Make Up", "description": "Hydrating lip balm with soft tint for natural color. Provides moisture, a subtle flush, and protects lips from dryness, perfect for daily use."},
    {"id": 24, "title": "Judydoll Palettes", "image": "/static/image/m8.webp", "price": 13.33, "category": "Make Up", "description": "Contour palette to define and sculpt facial features. Offers a range of shades to create depth, enhance bone structure, and achieve a professional finish."},

    {"id": 25, "title": "WATERCOME Lotion", "image": "/static/image/w1.webp", "price": 15.55, "category": "Body Care", "description": "Moisturizes and softens skin with refreshing scents. Lightweight formula absorbs quickly, leaving skin silky smooth, hydrated, and delicately fragranced."},
    {"id": 26, "title": "Black Bamboo Oil", "image": "/static/image/w2.png", "price": 11.11, "category": "Body Care", "description": "Nourishing body oil for silky smooth skin. Rich in antioxidants, it hydrates, protects against dryness, and improves skin elasticity for a healthier look."},
    {"id": 27, "title": "Dove Body Scrub", "image": "/static/image/w3.jpg", "price": 14.44, "category": "Body Care", "description": "Exfoliating scrub that leaves skin soft and glowing. Gently removes dead skin cells, unclogs pores, and enhances skin texture for a radiant, smooth feel."},
    {"id": 28, "title": "ILLIYOON Body Wash", "image": "/static/image/w4.jpg", "price": 12.22, "category": "Body Care", "description": "Gentle body wash for clean and hydrated skin. Soothing ingredients cleanse without stripping, leaving skin refreshed, soft, and delicately scented."},
    {"id": 29, "title": "Red Acne Body Wash", "image": "/static/image/w5.jpg", "price": 9.99, "category": "Body Care", "description": "Cleanses acne-prone skin and reduces breakouts. Formulated with anti-bacterial and soothing ingredients, it helps clear blemishes and prevent future irritation."},
    {"id": 30, "title": "LITTLE Body Lotion", "image": "/static/image/w6.webp", "price": 8.55, "category": "Body Care", "description": "Lightweight lotion to keep skin soft all day. Easily absorbed, it hydrates without greasiness, leaving skin smooth, supple, and comfortable."},
    {"id": 31, "title": "ETUDE Body Lotion", "image": "/static/image/w7.webp", "price": 11.22, "category": "Body Care", "description": "Hydrating lotion with smooth and gentle finish. Enriched with natural moisturizers, it restores softness, soothes dry areas, and provides a lasting glow."},
    {"id": 32, "title": "Tree Hut Scrub", "image": "/static/image/w8.jpg", "price": 13.33, "category": "Body Care", "description": "Exfoliates dead skin for soft, glowing body. Infused with shea butter and natural extracts, it leaves skin polished, nourished, and refreshed."}
]




@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/home')
def home():
    return render_template('home.html' , products=products)

@app.route('/shop')
def shop():
    return render_template('shop.html', products=products)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/cart')
def cart():
    return render_template('cart.html')


@app.route('/checkout')
def checkout():
    cart = session.get('cart', [])  # Cart stored in session
    return render_template('checkout.html', cart=cart)


@app.route('/productDetail')
def productDetail():
    return render_template('productDetail.html')

@app.route('/category/<category_name>')
def category_page(category_name):
    # Filter products by category
    filtered_products = [p for p in products if p['category'].lower() == category_name.lower()]
    return render_template('category.html', category=category_name, products=filtered_products)


@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return "Product not found", 404
    return render_template('product-detail.html', product=product)

if __name__ == '__main__':
    app.run()

