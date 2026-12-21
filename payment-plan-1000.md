# Playpost Daily — Payment Plan (1,000 games ke baad)

Taiyaar: 2026-12-18. Dharmesh ka rule: catalogue 1,000 games hote hi payout/payment system jodna hai.
Boost prices: $5 / 20 plays, $15 / 75 plays, $39 / 250 plays.
Website: GitHub Pages static (server nahi). Domain playpostdaily.com abhi nahi liya.

**Note:** Ye research/plan hai, tax advice nahi. Paisa aana shuru ho to CA se ek baar salah lena.
Fees badal sakti hain — account kholte time provider ki apni fee page dobara check karna.

## Recommendation (seedha jawab)

**Pehle PayPal Business (Individual/Freelancer type) se shuru karo.**

Kyon:
- India me available hai, sirf international payment ke liye — hamare makers zyadatar bahar ke hain, yehi chahiye.
- Account kholne me company/GST/domain nahi chahiye: PAN + Aadhaar/ID + apna bank account + purpose code. Individual/freelancer ko business proof nahi lagta.
- Payment Link / button bina website ke bhi banta hai, to github.io par button lag jayega — **domain pehle lene ki zarurat nahi.**
- Maker ko PayPal account hona zaruri nahi, card se bhi de sakta hai. USA makers ke liye sabse pehchana naam hai.
- Paisa roz apne aap INR me bank me aa jata hai (balance rok nahi sakte), aam taur par 5 business din ke andar dikhta hai.
- FIRA (bahar se paisa aane ka saboot) hafte me ek baar free milta hai — tax/GST kagaz ke liye kaam ka.

Kamzori: fees sabse zyada hai (neeche hisaab). Aur India ke andar ke maker se PayPal par paisa nahi le sakte (domestic band hai) — Indian maker aaye to uske liye Razorpay/UPI baad me jodna hoga.

**Doosra rasta baad me:** Razorpay — fees kam hai, lekin international activation alag se mangna padta hai, compliance documents + website policy pages check hote hain, aur individual ke liye international card ki suvidha seemit batayi jati hai. Jab mahine ke kuch sau dollar aane lagein, tab Razorpay try karna sahi rahega. Stripe India abhi invite-only hai, plan uspar mat banao. Lemon Squeezy/Paddle/Dodo (merchant of record) chhoti $5 payment par payout fees/minimum ki wajah se abhi faydemand nahi.

## Fees ka asal hisaab ($5 / $15 / $39)

Rate mana hai 1 USD ≈ ₹92.4 (2026-12-18). Asli rakam us din ke rate par hogi.

| Rasta | Fee structure | $5 par milega | $15 par | $39 par |
|---|---|---|---|---|
| **PayPal Business** | 4.4% + $0.30, fir INR conversion par ~3% | ~$4.35 ≈ ₹402 | ~$13.62 ≈ ₹1,258 | ~$35.87 ≈ ₹3,315 |
| Razorpay international card | 3% + fee par 18% GST (=3.54%); FX markup alag ho sakta hai | ~$4.82 ≈ ₹446* | ~$14.47 ≈ ₹1,337* | ~$37.62 ≈ ₹3,476* |
| Lemon Squeezy (US buyer) | 5% + $0.50, payout PayPal par 3% | ~$4.12 ≈ ₹381† | ~$13.34 ≈ ₹1,232† | ~$35.45 ≈ ₹3,276† |
| Paddle | 5% + $0.50; payout mahine me ek baar, min $100, SWIFT $15 | ~$4.25 ≈ ₹393‡ | ~$13.75 ≈ ₹1,270‡ | ~$36.55 ≈ ₹3,377‡ |
| Dodo Payments | 4% + $0.40 (US card); payout min $50, $1,000 se kam payout par $5 fee | ~$4.40 ≈ ₹407‡ | ~$14.00 ≈ ₹1,294‡ | ~$37.04 ≈ ₹3,422‡ |
| Stripe India | Invite-only — naya account website se nahi khulta | — | — | — |

\* Razorpay: FX conversion ka markup isme nahi joda, asli INR thoda kam ho sakta hai. International activation approval ke baad hi.
† Lemon Squeezy: non-US buyer par +1.5% aur lagega; PayPal payout ke baad PayPal ki apni conversion fee bhi lag sakti hai. Indian bank payout ke liye invite-only Stripe account chahiye, isliye asal rasta PayPal hi hai.
‡ Paddle/Dodo: payout fee aur minimum threshold isme nahi ghata — $5 wali ek sale ka paisa mahino atka reh sakta hai jab tak minimum pura na ho. Yahi inki sabse badi kamzori hai hamare liye.

Matlab saaf hai: $5 wali sale par PayPal se lagbhag ₹400 haath me aayega. Fees zyada hai, lekin paisa turant aur bina jhanjhat bank me aata hai. Chhoti shuruaat ke liye yahi sahi hai.

## Har rasta detail me

### 1. PayPal Business (recommended pehla)
- **India me hai?** Haan, lekin sirf cross-border: bahar ke customer se le sakte ho, India ke andar ke bande se nahi. Balance PayPal me rok nahi sakte — roz apne aap INR bank me bhejta hai.
- **Account me kya lagega:** Business account, type Individual/Freelancer (business proof nahi chahiye). PAN (naam bank se match), Aadhaar/ID verification (video KYC ho sakta hai, original PAN card haath me rakhna), apna Indian bank account + IFSC, ek purpose code chunna hoga (service export wala, jo screen par sabse sahi lage). GST/company/domain nahi chahiye.
- **Fees:** 4.4% + $0.30 har international payment par, INR conversion par ~3%. Bank withdrawal free. Dispute aaye to alag fee lag sakti hai.
- **Paisa kab:** Roz automatic transfer, bank me dikhne me 5 business din tak.
- **Kagaz:** Weekly digital FIRA free (Reports → Tax). Har hafte download karke save kar lena, sirf 12 mahine purana milta hai.
- **Static site par:** Payment Link banao ($5/$15/$39 ke teen link), button/link website par laga do. Server/webhook nahi chahiye. Payment ke baad maker ko thank-you page par wapas bhejne ka option bhi hai.

### 2. Razorpay (baad me, volume badhe tab)
- **India me hai?** Haan, RBI PA-CB licence wala hai. International payment default band hota hai — alag se activation mangna padta hai, compliance documents lagte hain, 2–3 business din lag sakte hain.
- **Account me kya lagega:** Individual/Unregistered type par personal PAN, Aadhaar/CKYC, bank account. Lekin live checkout ke liye website check hota hai: About, Contact, Pricing, Terms, Privacy, Refund pages + sample invoice. Hamari site par zyadatar pages hain; refund/pricing saaf karna hoga. github.io chalega ya nahi, ye activation check par nirbhar hai — apna domain ho to approval asaan hota hai.
- **Fees:** International card 3% + fee par 18% GST. FX markup alag. Settlement 1–2 din. Har payment par eFIRC apne aap banta hai.
- **Dhyan do:** Kuch sources kehte hain individual ko international ke liye PayPal hi use karna padta hai — Razorpay international asal me registered business ke liye zyada smooth hai. Isliye pehle din ispar bharosa mat karo.
- **Static site par:** Payment Links/Pages bina code ke chalte hain; button embed bhi hai. Webhook ke liye server chahiye hoga, jo abhi nahi hai — manual flow chalega.

### 3. Stripe India
- Invite-only hai. Naya Indian business website se signup nahi kar sakta, sales team se invite mangna padta hai, aur wo select bade businesses ko hi lete hain. **Plan ispar mat banao.**

### 4. Lemon Squeezy / Paddle / Dodo (Merchant of Record)
- Ye khud seller bante hain, duniya bhar ka sales tax/VAT ye sambhalte hain — ye inka fayda hai.
- Lekin: fees 4–5% + $0.40–0.50, upar se payout ki shartein — Paddle mahine me ek payout, min $100, SWIFT $15; Dodo min $50, chhote payout par $5; Lemon Squeezy ka Indian bank payout invite-only Stripe mangta hai, warna PayPal payout par 3% aur.
- $5–$39 ki chhoti sale aur shuruaati volume par paisa atka rahega. Jab mahine ka $500+ aane lage aur tax ka jhanjhat badhe, tab dobara sochna.
- Static site par inke hosted checkout link lag jate hain, server nahi chahiye.

## Domain zaruri hai ya github.io chalega?

**PayPal ke liye domain zaruri nahi.** Payment Link bina website ke banta hai; button github.io wale page par lag jayega. Domain (playpostdaily.com) pehli kamai se lene ka plan waisa hi rakho — payment uske bina shuru ho jayega.
Razorpay ke website check me apna domain madad karta hai, lekin wo doosra phase hai.

## Boost kharidne ke baad ka flow (manual, bina server)

1. Maker Advertise page par plan chunta hai ($5/$15/$39) aur PayPal button se payment karta hai.
2. Payment ke baad maker ek chhota form/issue bharta hai: game ka naam, game link, payment ka email/transaction ID. (Abhi wala submit form isi kaam aayega, bas "Boost payment ID" wala khana jodna hoga.)
3. Muse/Dharmesh PayPal me payment check karke sponsored jagah par game lagata hai aur maker ko confirm karta hai.
4. Plays ginna abhi wala counter hi karega; plan ke plays pure hone par sponsored jagah hat jayegi.
5. Refund policy page par saaf likho: plays pure na hon to bacha paisa wapas ya samay badha diya jayega — dispute se bachne ke liye ye zaruri hai.

Webhook/automatic activation ke liye server chahiye hoga — abhi manual hi sahi hai, volume badhe tab sochna.

## Tax/GST ki seedhi baat

- Saal ki kul kamai (turnover) ₹20 lakh se kam hai to GST registration zaruri nahi, bahar se aaya paisa bhi is limit me ginta hai.
- ₹20 lakh paar ho to GST registration + har saal LUT file karke export par 0% GST.
- Har payment ka FIRA/invoice save rakho. Income tax me ye kamai dikhani hogi.
- Paisa aana shuru hote hi CA se ek baar salah lena — ye plan tax advice nahi hai.

## Kal ke steps (1,000 games hote hi)

**Dharmesh khud karega (password/KYC usi ke haath me):**
1. PayPal India par Business account kholna, type Individual/Freelancer.
2. PAN + Aadhaar verification (video KYC aaye to original PAN card paas rakhna).
3. Apna bank account link karna (naam PAN se match hona chahiye).
4. Purpose code chunna (screen par service/advertising se milta-julta jo sahi lage).
5. Teen Payment Links banana: Boost $5, Boost Plus $15, Launch $39 — ya ye step Muse browser me saath baith kar karwayega, login Dharmesh khud karega.

**Muse karega:**
1. Advertise page par teen PayPal buttons/links lagana, "payments opening soon" hata kar asli copy likhna.
2. Submit form me Boost payment ID wala khana jodna, thank-you page banana.
3. Refund/pricing policy saaf shabdon me likhna.
4. Link test karna (payment page khulta hai, rakam sahi hai) — asli paisa lagakar test nahi, maker ki pehli payment hi asli test hogi; chaaho to $1 ka alag test link bana kar khud ke doosre card se check ho sakta hai, lekin India ke andar se PayPal payment nahi jayegi, isliye ye test bahar ke bande se hi hoga.
5. Pehli payment aate hi sponsored jagah lagana aur FIRA save karne ka reminder system banana.

**Dhyan rahe:** KYC me 2–3 din lag sakte hain, isliye account kal hi kholna shuru kar do — button tabhi lagega jab account verified ho. Tab tak website par "payments opening soon" waisa hi rahega, koi jhootha vaada nahi.

## Sources (2026-12-18 ko check kiye)

- PayPal fees India: https://www.serviceexportguide.com/blog/paypal-fees-india
- PayPal India rules/FIRA: https://zilligo.com/available/paypal/india/
- PayPal account documents: https://www.skydo.com/people-ask/how-to-create-paypal-account-in-india-to-receive-money
- PayPal Payment Links India: https://www.paypal.com/in/business/accept-payments/payment-links
- Razorpay international: https://razorpay.com/blog/accept-international-payments-payment-links/
- Razorpay KYC documents: https://razorpay.com/docs/payments/business-types-kyc-documents
- Stripe India invite-only: https://support.stripe.com/questions/stripe-accounts-are-invite-only-in-india
- Lemon Squeezy/Paddle/Dodo fees: https://www.exportservicesindia.com/blog/merchant-of-record-india
- Dodo fees: https://www.inwardremittance.com/blog/dodo-payments-fees-india
- GST threshold/LUT: https://bemyca.co.in/guides/gst-for-freelancers-creators-exporters/
- USD/INR rate 2026-12-18: https://www.thehindu.com/business/markets/rupee-rises-12-paise-to-9215-against-us-dollar-in-early-trade/article71829862.ece
