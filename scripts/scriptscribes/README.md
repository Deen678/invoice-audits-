# scriptscribes.co combination finder

scriptscribes.co shows only "Starting at" prices on its pages. Every price comes
from its order pop-up, which asks the site's server (same set-up as
skyrocketcontent.co). On 23 Dec 2026 the prices were sampled for all 15
products (165 samples) and the formula worked out:

    price = quantity x quality x (starting price
                                  + word rate x (extra words / 25)
                                  + image price x (images - 1)
                                  + $25 if Express)

- quality: Standard x1.00, Premium x1.10, Expert x1.25 (Express is multiplied by quality too)
- every image after the first is $4.73 on all products
- Marketing Content and Emails & Newsletter are each listed twice at different starting prices ($86.64 and $51.85); the solver keeps both
- words go up from the product's starting count in steps of 25
- each product's starting words, starting price, word rate (per 25 words) and image price are in details.json

Find every way to make an amount (no requests sent):

    python3 solve.py 68.84

Check one combination on the live site (sends one price request):

    python3 -c "import ss; print(ss.price(7, wc=7550, img=2))"
