# brandnuwords.co combination finder

brandnuwords.co shows only "Starting at" prices on its pages. Every price comes
from its order pop-up, which asks the site's server (same set-up as
skyrocketcontent.co). On 23 Dec 2026 the prices were sampled for all 15
products (165 samples) and the formula worked out:

    price = quantity x quality x (starting price
                                  + word rate x (extra words / 25)
                                  + image price x (images - 1)
                                  + $25 if Express)

- quality: Standard x1.00, Premium x1.10, Expert x1.25 (Express is multiplied by quality too)
- words go up from the product's starting count in steps of 25
- each product's starting words, starting price, word rate (per 25 words) and image price are in details.json

Find every way to make an amount (no requests sent):

    python3 solve.py 100

Check one combination on the live site (sends one price request):

    python3 -c "import bnw; print(bnw.price(19, wc=2100, img=7, ta=1, q=0))"
