# inktoink.com combination finder

inktoink.com shows no prices on its pages. Its Order Content page (/order-content)
lists 15 services; each "Add To cart" button submits the service to the basket,
so it was NOT pressed. The page calls the same price service as brandnuwords.co,
which was asked directly (no basket, no forms). On 23 Dec 2026, 165 prices were
sampled and the formula worked out (all 165 match):

    price = quantity x quality x (starting price
                                  + word rate x (extra words / 25)
                                  + $0.27 if Express)
                     x 1.15 for each image after the first

- quality: Standard x1.00, Premium x1.10, Expert x1.25
- words go up from the product's starting count in steps of 25
- different from the sister sites: Express adds only $0.27 (not $25), and images compound (x1.15 each)

Things to know (not confirmed, see the owner's notes):
- The server's product data is identical to scriptscribes.co, and some names differ from
  the buttons: button 3 "Affiliate Marketing" = server "Website Policies", button 5
  "Website Policies" = server "Marketing Content", button 15 "Resume/Cover Letter" = server "Cover Letter".
- Currency: the menu shows "USD" but the page sets AED; no price is shown on screen
  before the basket, so the currency of these figures couldn't be confirmed.

    python3 solve.py 195 80
    python3 -c "import ik; print(ik.price(7, wc=575, qty=4, q=2))"
