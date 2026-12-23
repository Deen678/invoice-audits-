# infoblurb.com combination finder

infoblurb.com lists its products on four pages (/service/corporate, /service/cw,
/service/advertise, /service/sm); each "ADD TO CART" button only opens the order pop-up. Every price comes
from its order pop-up, which asks the site's server (same set-up as
brandnuwords.co). On 23 Dec 2026 the prices were sampled for all 16
products (176 samples) and the formula worked out:

    price = quantity x quality x (starting price
                                  + word rate x (extra words / 25)
                                  + image price x (images - 1)
                                  + $25 if Express)

- quality: Standard x1.00, Premium x1.10, Expert x1.25 (Express is multiplied by quality too)
- words go up from the product's starting count in steps of 25
- each product's starting words, starting price, word rate (per 25 words) and image price are in details.json

Find every way to make an amount (no requests sent):

    python3 solve.py 115.90 60

Check one combination on the live site (sends one price request):

    python3 -c "import ib; print(ib.price(16, wc=1000, img=4, q=1))   # 100.02, as on invoice INV32495814-W"
