
from rest_framework.response import Response
from rest_framework.decorators import api_view

data =[
    
  {
    "id": 1,
    "title": "Non Stick Fry Pan",
    "price": 399,
    "mrp": 799,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.ykz4ldbZnCng9-QVo1l_cQHaGC?w=244&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "High quality non-stick fry pan. Even heat distribution, easy to clean and long lasting.",
    "category": "Cookware"
  },
  {
    "id": 2,
    "title": "Aluminium Pressure Cooker 3L",
    "price": 899,
    "mrp": 1499,
    "discount": "40% OFF",
    "poster": "https://www.bing.com/th/id/OIP.ZEtxpdRBOc8qBN5Gsu69-wHaHa?w=177&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Strong aluminium pressure cooker with safety valve. Ideal for daily cooking.",
    "category": "Cookware"
  },
  {
    "id": 3,
    "title": "Plastic Spice Box (12 Containers)",
    "price": 299,
    "mrp": 599,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.F0d9egUSYx4MtI0Vujt2sgHaEw?w=276&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Durable plastic masala box with 12 compartments and spoon.",
    "category": "Storage"
  },
  {
    "id": 4,
    "title": "Steel Dinner Set (24 Pieces)",
    "price": 1299,
    "mrp": 2499,
    "discount": "48% OFF",
    "poster": "https://www.bing.com/th/id/OIP.khIWDxknmJZIs_oUPNdLDQHaHa?w=203&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Premium stainless steel dinner set for family use. Rust free and strong.",
    "category": "Dinnerware"
  },
  {
    "id": 5,
    "title": "Electric Kettle 1.5L",
    "price": 749,
    "mrp": 1299,
    "discount": "42% OFF",
    "poster": "https://www.bing.com/th/id/OIP.Q8FZkrd-zJp4UOU0IZJkMQHaGV?w=221&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Fast boiling electric kettle with auto cut-off and stainless steel body.",
    "category": "Appliances"
  },
  {
    "id": 6,
    "title": "Vegetable Chopper (900ml)",
    "price": 249,
    "mrp": 499,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.A2BTlnTA56ioGu3VCPb3HAHaHa?w=201&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Manual vegetable chopper with sharp blades. Saves time in kitchen.",
    "category": "Tools"
  },
  {
    "id": 7,
    "title": "Kitchen Storage Container Set (6 pcs)",
    "price": 499,
    "mrp": 999,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.1mYNVCT198wSgWPwLd3CkQHaEl?w=266&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Airtight plastic containers for grains, pulses and snacks.",
    "category": "Storage"
  },
  {
    "id": 8,
    "title": "Silicone Cooking Spoon Set (6 pcs)",
    "price": 349,
    "mrp": 699,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.fjvVxUEDoa86Oibam_1FdwHaGv?w=212&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Heat resistant silicone cooking spoons. Safe for non-stick utensils.",
    "category": "Utensils"
  },
  {
    "id": 9,
    "title": "Steel Water Bottle 1L",
    "price": 299,
    "mrp": 599,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.bO8Iaw0rAm_RPLNHSYVp-AHaHa?w=197&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Leak proof stainless steel water bottle for daily use.",
    "category": "Bottles"
  },
  {
    "id": 10,
    "title": "Kitchen Apron (Cotton)",
    "price": 199,
    "mrp": 399,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.4XBfH3q4a0wTchWrquCTjAHaIn?w=181&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "description": "Comfortable cotton kitchen apron. Protects clothes while cooking.",
    "category": "Accessories"
  }
]

    

@api_view(['GET'])
def home_and_kitchen_view(request):
    return Response(data)
  
  
kurti_data = [
  {
    "id": 1,
    "title": "Women Floral Printed Kurti",
    "description": "Beautiful cotton floral printed kurti for daily wear",
    "price": 699,
    "mrp": 1299,
    "discount": "46% OFF",
    "size": ["S", "M", "L", "XL"],
    "fabric": "Cotton",
    "color": "Pink",
    "poster": "https://www.bing.com/th/id/OIP.xbeeBXbeuZQwku9FWS1hVwHaKl?w=144&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Kurti"
  },
  {
    "id": 2,
    "title": "Straight Rayon Kurti",
    "description": "Rayon straight kurti perfect for office wear",
    "price": 849,
    "mrp": 1599,
    "discount": "47% OFF",
    "size": ["M", "L", "XL", "XXL"],
    "fabric": "Rayon",
    "color": "Blue",
    "poster": "https://www.bing.com/th/id/OIP.fJG8Kh8rmeN3XfkABIaIKQHaNY?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Kurti"
  },
  {
    "id": 3,
    "title": "Anarkali Style Kurti",
    "description": "Ethnic Anarkali kurti for festive occasions",
    "price": 1199,
    "mrp": 2499,
    "discount": "52% OFF",
    "size": ["S", "M", "L", "XL"],
    "fabric": "Georgette",
    "color": "Maroon",
    "poster": "https://www.bing.com/th/id/OIP.lEcXPtqnUUwpfv1MUix7JgHaJ4?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Kurti"
  },
  {
    "id": 4,
    "title": "Kurta with Palazzo Set",
    "description": "Stylish kurti with palazzo combo set",
    "price": 1499,
    "mrp": 2999,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "fabric": "Cotton Blend",
    "color": "Green",
    "poster": "https://www.bing.com/th/id/OIP.vlrRNLhM_HOPGtxq4WxyCQHaJg?w=166&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Kurti"
  },
  {
    "id": 5,
    "title": "Printed A-Line Kurti",
    "description": "Comfortable A-line kurti with modern print",
    "price": 599,
    "mrp": 1099,
    "discount": "45% OFF",
    "size": ["S", "M", "L"],
    "fabric": "Cotton",
    "color": "Yellow",
    "poster": "https://www.bing.com/th/id/OIP.ORcFDeeJIHlLrLO3VFiT3gHaJ4?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Kurti"
  }
]

@api_view(['GET'])
def kurti_view(request):
  
    return Response(kurti_data)
  
  
  
saree_lehenga_data = [
  {
    "id": 1,
    "title": "Banarasi Silk Saree",
    "description": "Traditional Banarasi silk saree for weddings",
    "price": 2599,
    "mrp": 4999,
    "discount": "48% OFF",
    "fabric": "Silk",
    "color": "Red",
    "poster": "https://www.bing.com/th/id/OIP.13mIOavkXzCPdcG-rrX_oAHaKL?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  {
    "id": 2,
    "title": "Chiffon Printed Saree",
    "description": "Lightweight chiffon saree for daily wear",
    "price": 899,
    "mrp": 1799,
    "discount": "50% OFF",
    "fabric": "Chiffon",
    "color": "Blue",
    "poster": "https://www.bing.com/th/id/OIP.ZxqQ4UKPof3M_L5pRr9k4AHaLH?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  {
    "id": 3,
    "title": "Cotton Handloom Saree",
    "description": "Soft cotton saree for office and casual wear",
    "price": 1199,
    "mrp": 2199,
    "discount": "45% OFF",
    "fabric": "Cotton",
    "color": "Green",
    "poster": "https://www.bing.com/th/id/OIP.SJ1L2AdeXr79AAT6lkNAngHaKL?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  {
    "id": 4,
    "title": "Georgette Party Wear Saree",
    "description": "Stylish georgette saree with fancy border",
    "price": 1599,
    "mrp": 2999,
    "discount": "47% OFF",
    "fabric": "Georgette",
    "color": "Black",
    "poster": "https://www.bing.com/th/id/OIP.3F3BxMYG8E2eKYYPi51J-AHaLH?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  {
    "id": 5,
    "title": "Kanjivaram Silk Saree",
    "description": "Premium Kanjivaram silk saree for festivals",
    "price": 3499,
    "mrp": 6999,
    "discount": "50% OFF",
    "fabric": "Silk",
    "color": "Purple",
    "poster": "https://www.bing.com/th/id/OIP.exIac_dIqx_dqCl4rKc3rQHaHa?w=167&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  {
    "id": 6,
    "title": "Organza Floral Saree",
    "description": "Trendy organza saree with floral print",
    "price": 1899,
    "mrp": 3699,
    "discount": "49% OFF",
    "fabric": "Organza",
    "color": "Peach",
    "poster": "https://www.bing.com/th/id/OIP.xNgN7Y4sNTIW0IJpO2n0awHaEK?w=174&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  {
    "id": 7,
    "title": "Linen Saree",
    "description": "Elegant linen saree for modern women",
    "price": 1699,
    "mrp": 3199,
    "discount": "47% OFF",
    "fabric": "Linen",
    "color": "Grey",
    "poster": "https://www.bing.com/th/id/OIP.x9diBdLiAMoQsLkKFVjY6gHaJ4?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Saree"
  },
  
  {
    "id": 8,
    "title": "Bridal Embroidered Lehenga",
    "description": "Heavy bridal lehenga with embroidery work",
    "price": 6999,
    "mrp": 13999,
    "discount": "50% OFF",
    "fabric": "Net & Silk",
    "color": "Maroon",
    "poster": "https://www.bing.com/th/id/OIP.bSlIU3Vl57A4dtpwwVGwvgHaKL?w=144&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  },
  {
    "id": 9,
    "title": "Designer Party Wear Lehenga",
    "description": "Stylish lehenga for party & wedding functions",
    "price": 3799,
    "mrp": 7599,
    "discount": "50% OFF",
    "fabric": "Georgette",
    "color": "Navy Blue",
    "poster": "https://www.bing.com/th/id/OIP.bocS2jXar6aShPa1MnpbNwHaKt?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  },
  {
    "id": 10,
    "title": "Floral Printed Lehenga Set",
    "description": "Trendy floral lehenga for festive wear",
    "price": 2499,
    "mrp": 4999,
    "discount": "50% OFF",
    "fabric": "Rayon",
    "color": "Pink",
    "poster": "https://www.bing.com/th/id/OIP.epJk7E603WvyH6R_KSFB7gHaKh?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  },
  {
    "id": 11,
    "title": "Silk Wedding Lehenga",
    "description": "Traditional silk lehenga for weddings",
    "price": 5499,
    "mrp": 10999,
    "discount": "50% OFF",
    "fabric": "Silk",
    "color": "Red",
    "poster": "https://www.bing.com/th/id/OIP.S9z4AWpMp7_dY-VFlq_reQHaLH?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  },
  {
    "id": 12,
    "title": "Mirror Work Lehenga Choli",
    "description": "Rajasthani mirror work lehenga",
    "price": 3299,
    "mrp": 6599,
    "discount": "50% OFF",
    "fabric": "Cotton Blend",
    "color": "Yellow",
    "poster": "https://www.bing.com/th/id/OIP.rNXz3RurtqVQFy1_HNKvFAHaLH?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  },
  {
    "id": 13,
    "title": "Pastel Shade Lehenga",
    "description": "Soft pastel lehenga for engagement & parties",
    "price": 2899,
    "mrp": 5799,
    "discount": "50% OFF",
    "fabric": "Net",
    "color": "Mint Green",
    "poster": "https://www.bing.com/th/id/OIP.wEeKXv5V2Dt7vXP5kGvGNwHaKt?w=162&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  },
  {
    "id": 14,
    "title": "Velvet Designer Lehenga",
    "description": "Premium velvet lehenga for winter weddings",
    "price": 4599,
    "mrp": 9199,
    "discount": "50% OFF",
    "fabric": "Velvet",
    "color": "Wine",
    "poster": "https://www.bing.com/th/id/OIP.IOmz6agaKShH5dYLm3Nr4AHaLH?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Lehenga"
  }


]

@api_view(['GET'])
def saree_lehenga_view(request):
    return Response(saree_lehenga_data)


women_western_data=[
  {
    "id": 1,
    "title": "Women Solid Crop Top",
    "description": "Stylish solid crop top for casual and party wear",
    "price": 499,
    "mrp": 999,
    "discount": "50% OFF",
    "size": ["S", "M", "L"],
    "fabric": "Cotton",
    "color": "Black",
    "poster": "https://www.bing.com/th/id/OIP.7Txid0YoUHSorLEDerdtGQHaJ4?w=165&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  },
  {
    "id": 2,
    "title": "Women Denim Jacket",
    "description": "Classic blue denim jacket for western outfits",
    "price": 1499,
    "mrp": 2999,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "fabric": "Denim",
    "color": "Blue",
    "poster": "https://www.bing.com/th/id/OIP.xzeiVGKS-EazLWnpNxUyPQHaJ4?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  },
  {
    "id": 3,
    "title": "Women Bodycon Dress",
    "description": "Slim fit bodycon dress for party wear",
    "price": 1299,
    "mrp": 2499,
    "discount": "48% OFF",
    "size": ["S", "M", "L"],
    "fabric": "Polyester",
    "color": "Red",
    "poster": "https://www.bing.com/th/id/OIP.IJJDt4G9IKZN3W85LaxbSQAAAA?w=138&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  },
  {
    "id": 4,
    "title": "Women High Waist Jeans",
    "description": "Trendy high waist stretchable jeans",
    "price": 1699,
    "mrp": 3299,
    "discount": "48% OFF",
    "size": ["28", "30", "32", "34"],
    "fabric": "Denim",
    "color": "Dark Blue",
    "poster": "https://www.bing.com/th/id/OIP.-OdlDRU5rx1VsVZhTDQdIgHaKA?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  },
  {
    "id": 5,
    "title": "Women Off Shoulder Top",
    "description": "Trendy off shoulder top for summer wear",
    "price": 699,
    "mrp": 1399,
    "discount": "50% OFF",
    "size": ["S", "M", "L"],
    "fabric": "Crepe",
    "color": "White",
    "poster": "https://www.bing.com/th/id/OIP.8Wkzxb2WGlX5nfDjrbehRAHaLW?w=144&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  },
  {
    "id": 6,
    "title": "Women Skater Skirt",
    "description": "Flared skater skirt for casual outings",
    "price": 799,
    "mrp": 1599,
    "discount": "50% OFF",
    "size": ["S", "M", "L"],
    "fabric": "Poly Crepe",
    "color": "Pink",
    "poster": "https://www.bing.com/th/id/OIP.FSqsS1-NW41zp6X6umOdWgHaKu?w=175&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  },
  {
    "id": 7,
    "title": "Women Blazer",
    "description": "Formal slim-fit blazer for office and meetings",
    "price": 2299,
    "mrp": 4599,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "fabric": "Poly Viscose",
    "color": "Grey",
    "poster": "https://www.bing.com/th/id/OIP.PtVnJNsyEriBOsiK7gORYwHaHa?w=220&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2",
    "category": "Women Western"
  }
]
@api_view(['GET'])
def women_western_view(request):
    return Response(women_western_data)
  
  
  

mens_item_view_data =[
  {
    "id": 1,
    "title": "Men Cotton T-Shirt",
    "category": "T-Shirt",
    "price": 499,
    "mrp": 999,
    "discount": "50% OFF",
    "size": ["S", "M", "L", "XL"],
    "color": "Black",
    "fabric": "Cotton",
    "poster": "https://www.bing.com/th/id/OIP.7p7-ZMjnOIA0bKhidq-fjwHaJ4?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 2,
    "title": "Men Casual Shirt",
    "category": "Shirt",
    "price": 799,
    "mrp": 1499,
    "discount": "47% OFF",
    "size": ["M", "L", "XL"],
    "color": "Blue",
    "fabric": "Cotton",
    "poster": "https://www.bing.com/th/id/OIP.EBFTFVxB9c29tQgT56bhQgHaJ4?w=167&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 3,
    "title": "Men Slim Fit Jeans",
    "category": "Jeans",
    "price": 1199,
    "mrp": 2499,
    "discount": "52% OFF",
    "size": ["30", "32", "34", "36"],
    "color": "Dark Blue",
    "fabric": "Denim",
    "poster": "https://www.bing.com/th/id/OIP.Di-DtkEG1COfyTKocjTPBgHaJ4?w=157&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 4,
    "title": "Men Track Pants",
    "category": "Track Pant",
    "price": 699,
    "mrp": 1299,
    "discount": "46% OFF",
    "size": ["M", "L", "XL"],
    "color": "Grey",
    "fabric": "Polyester",
    "poster": "https://www.bing.com/th/id/OIP.IT4k0CmXCu34YDYnNBcEogHaHa?w=228&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 5,
    "title": "Men Hoodie",
    "category": "Hoodie",
    "price": 1099,
    "mrp": 2199,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "color": "Maroon",
    "fabric": "Fleece",
    "poster": "https://www.bing.com/th/id/OIP.Fsg3FlaW9i0ATBXWGWfitAHaLD?w=159&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 6,
    "title": "Men Formal Shirt",
    "category": "Formal Shirt",
    "price": 899,
    "mrp": 1799,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "color": "White",
    "fabric": "Cotton",
    "poster": "https://www.bing.com/th/id/OIP.kOUviAH5gFt2CEVzorioeAHaJ4?w=160&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 7,
    "title": "Men Kurta",
    "category": "Ethnic Wear",
    "price": 999,
    "mrp": 1999,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "color": "Cream",
    "fabric": "Cotton",
    "poster": "https://www.bing.com/th/id/OIP.qTMO_KQpUnW7JhqbHCiZEgAAAA?w=138&h=211&c=8&rs=1&qlt=90&o=6&dpr=1.5&pid=3.1&rm=2&retry=2"
  },
  {
    "id": 8,
    "title": "Men Shorts",
    "category": "Shorts",
    "price": 399,
    "mrp": 799,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "color": "Navy Blue",
    "fabric": "Cotton",
    "poster": "https://www.bing.com/th/id/OIP.NkoFWd3Ltasbmj1IuoWjWQHaHa?w=206&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 9,
    "title": "Men Jacket",
    "category": "Jacket",
    "price": 1499,
    "mrp": 2999,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "color": "Olive Green",
    "fabric": "Polyester",
    "poster": "https://www.bing.com/th/id/OIP.Tsxbat-3NWYc3m2ne-kNhgHaHa?w=219&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 10,
    "title": "Men Sleeveless Vest",
    "category": "Vest",
    "price": 299,
    "mrp": 599,
    "discount": "50% OFF",
    "size": ["M", "L", "XL"],
    "color": "White",
    "fabric": "Cotton",
    "poster": "https://www.bing.com/th/id/OIP.XlcVZ9zrWXXZnbHWqxfN8QHaHa?w=204&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  }
]

@api_view(['GET'])
def mens_item_view(request):
  return Response(mens_item_view_data)




kids_and_toy_view_data =[
  {
    "id": 1,
    "title": "Kids Cartoon T-Shirt",
    "description": "Soft cotton cartoon printed t-shirt",
    "price": 399,
    "mrp": 799,
    "discount": "50% OFF",
    "size": ["2-3Y", "4-5Y", "6-7Y"],
    "poster": "https://www.bing.com/th/id/OIP.LqF1lUMX8IqlueEcKWRsxQHaHa?w=185&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 2,
    "title": "Kids Denim Jeans",
    "description": "Comfortable stretch denim jeans",
    "price": 699,
    "mrp": 1299,
    "discount": "46% OFF",
    "size": ["2-3Y", "4-5Y", "6-7Y"],
    "poster": "https://www.bing.com/th/id/OIP.Ieo-DRuWnijQ4qxw-ZkLewHaHa?w=212&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 3,
    "title": "Kids Hoodie",
    "description": "Warm winter hoodie for kids",
    "price": 899,
    "mrp": 1799,
    "discount": "50% OFF",
    "size": ["4-5Y", "6-7Y", "8-9Y"],
    "poster": "https://www.bing.com/th/id/OIP.eQwQY3ezq7HbD-V7M6HuPwHaHa?w=204&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 4,
    "title": "Baby Frock",
    "description": "Cute printed baby frock",
    "price": 499,
    "mrp": 999,
    "discount": "50% OFF",
    "size": ["0-1Y", "1-2Y"],
    "poster": "https://www.bing.com/th/id/OIP.uXKC3PL-h6BDUe-6y7eksQHaGj?w=216&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 5,
    "title": "Toy Car Set",
    "description": "Pack of colorful toy cars",
    "price": 299,
    "mrp": 599,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.XNxKUZ3QfqZK1rWpGMB7rQHaIG?w=180&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 6,
    "title": "Remote Control Car",
    "description": "Battery operated RC car",
    "price": 1199,
    "mrp": 2399,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.oCeyMGuiOOJCHkFKY88OJgHaHa?w=189&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 7,
    "title": "Soft Teddy Bear",
    "description": "Cute soft plush teddy bear",
    "price": 499,
    "mrp": 999,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.tY8mv_Xbhlm7V5H6mHQiewHaHa?w=210&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 8,
    "title": "Kids Building Blocks",
    "description": "Creative learning building blocks",
    "price": 599,
    "mrp": 1199,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.EQ_ZC1T6BUyPzy5GApRKUQHaG7?w=179&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 9,
    "title": "Toy Train Set",
    "description": "Plastic toy train with tracks",
    "price": 899,
    "mrp": 1799,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.ftsOA5EAp5oTKetP7ei2zwHaFe?w=245&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 10,
    "title": "Kids School Bag",
    "description": "Lightweight cartoon school bag",
    "price": 699,
    "mrp": 1399,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.GZnj6GQ3pXwK2w0BlyxDTgHaHa?w=204&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 11,
    "title": "Kids Sports Shoes",
    "description": "Comfortable running shoes for kids",
    "price": 999,
    "mrp": 1999,
    "discount": "50% OFF",
    "size": ["1", "2", "3", "4"],
    "poster": "https://www.bing.com/th/id/OIP.l1DMIUf_o9uWD3OjokPaGwHaHa?w=204&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 12,
    "title": "Kids Puzzle Game",
    "description": "Educational puzzle game for kids",
    "price": 349,
    "mrp": 699,
    "discount": "50% OFF",
    "size": [],
    "poster": "https://www.bing.com/th/id/OIP.2yYJPi3QPcRp_aa3NhluRAHaEK?w=263&h=211&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  }
]

@api_view(['GET'])
def kids_and_toy_view(request):
  return Response(kids_and_toy_view_data)



beauty_health_data= [
  {
    "id": 1,
    "title": "Face Wash Gel",
    "description": "Gentle face wash for all skin types",
    "price": 299,
    "mrp": 599,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th?id=OPAC.VfZPaMQSP4IVSg474C474&o=5&pid=21.1&w=140&h=200&rs=1&qlt=100&dpr=1.5&o=2&pcl=f5f5f5"
  },
  {
    "id": 2,
    "title": "Herbal Shampoo",
    "description": "Ayurvedic shampoo for strong hair",
    "price": 399,
    "mrp": 799,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP._QTg0LY9D83VFY1qY_GsowHaHa?w=193&h=193&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 3,
    "title": "Hair Conditioner",
    "description": "Smooth & shiny hair conditioner",
    "price": 349,
    "mrp": 699,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th/id/OIP.5u71RymZDkeFUSQtrBWFrAHaHa?w=193&h=193&c=8&rs=1&qlt=90&r=0&o=6&dpr=1.5&pid=3.1&rm=2"
  },
  {
    "id": 4,
    "title": "Hair Oil",
    "description": "Natural oil for hair growth",
    "price": 249,
    "mrp": 499,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th?id=OPAC.jJkfw1NQf7uFqA474C474&o=5&pid=21.1&w=140&h=163&rs=1&qlt=100&dpr=1.5&o=2&pcl=f5f5f5"
  },
  {
    "id": 5,
    "title": "Face Cream SPF",
    "description": "Daily face cream with sun protection",
    "price": 449,
    "mrp": 899,
    "discount": "50% OFF",
    "poster": "https://www.bing.com/th?id=OPAC.3YcW28xcS3FVUA474C474&o=5&pid=21.1&w=140&h=163&rs=1&qlt=100&dpr=1.5&o=2&pcl=f5f5f5"
  },
  {
    "id": 6,
    "title": "Body Lotion",
    "description": "Deep moisturizing body lotion",
    "price": 349,
    "mrp": 699,
    "discount": "50% OFF",
    "poster": "https://example.com/beauty/lotion1.jpg"
  },
  {
    "id": 7,
    "title": "Face Serum",
    "description": "Vitamin C serum for glowing skin",
    "price": 599,
    "mrp": 1199,
    "discount": "50% OFF",
    "poster": "https://example.com/beauty/serum1.jpg"
  },
  {
    "id": 8,
    "title": "Lip Balm",
    "description": "Soft & smooth lips care",
    "price": 149,
    "mrp": 299,
    "discount": "50% OFF",
    "poster": "https://example.com/beauty/lipbalm1.jpg"
  },
  {
    "id": 9,
    "title": "Face Scrub",
    "description": "Removes dead skin cells gently",
    "price": 299,
    "mrp": 599,
    "discount": "50% OFF",
    "poster": "https://example.com/beauty/scrub1.jpg"
  },
  {
    "id": 10,
    "title": "Hand Sanitizer",
    "description": "Kills 99.9% of germs",
    "price": 99,
    "mrp": 199,
    "discount": "50% OFF",
    "poster": "https://example.com/health/sanitizer1.jpg"
  },
  {
    "id": 11,
    "title": "Health Supplement Tablets",
    "description": "Daily vitamins & minerals supplement",
    "price": 599,
    "mrp": 1199,
    "discount": "50% OFF",
    "poster": "https://example.com/health/supplement1.jpg"
  },
  {
    "id": 12,
    "title": "Protein Powder",
    "description": "High protein for muscle strength",
    "price": 1299,
    "mrp": 2599,
    "discount": "50% OFF",
    "poster": "https://example.com/health/protein1.jpg"
  },
  {
    "id": 13,
    "title": "Herbal Immunity Booster",
    "description": "Boosts immunity naturally",
    "price": 499,
    "mrp": 999,
    "discount": "50% OFF",
    "poster": "https://example.com/health/immunity1.jpg"
  },
  {
    "id": 14,
    "title": "Pain Relief Balm",
    "description": "Fast relief from muscle pain",
    "price": 199,
    "mrp": 399,
    "discount": "50% OFF",
    "poster": "https://example.com/health/painbalm1.jpg"
  },
  {
    "id": 15,
    "title": "Digital Thermometer",
    "description": "Accurate body temperature reading",
    "price": 249,
    "mrp": 499,
    "discount": "50% OFF",
    "poster": "https://example.com/health/thermometer1.jpg"
  }
]

@api_view(['GET'])
def beauty_health(request):
    return Response(beauty_health_data)
  
  
