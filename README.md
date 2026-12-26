# AI Smart Shopping Assistant (MVP)

Simple and beginner-friendly. **Mock data only** — these are not real Zepto/Blinkit/BigBasket prices; they are demo prices. There is no scraping and no login bypass. Real integration will be done later, only through an official/authorized API. Checkout/payment never happens automatically; after you confirm, you open the product link and pay yourself.

## Architecture
```
Expo App (Web/Mobile) -> FastAPI Backend -> NLP Parser (Telugu/English, Gemini optional)
                                          -> Provider Adapters (Zepto/Blinkit/BigBasket MOCK)
                                          -> Price Comparison (same quantity only)
                                          -> SQLite (cart, history, preferences)
```

## Folder Structure
```
backend/app/main.py        API endpoints
backend/app/nlp.py         Telugu/English parser (supports Telugu words for milk, eggs, rice, etc.)
backend/app/providers.py   Mock catalog + platform search links
backend/app/models.py      Pydantic models
backend/app/database.py    SQLite
backend/app/ai_service.py  Gemini optional hook (.env key)
backend/tests/             Tests
frontend/App.js            Navigation (8 pages)
frontend/src/screens/      Home, Chat, Search, Comparison, Cart, History, Preferences, Settings
frontend/src/services/api.js
```

## Step 1: Run the Backend (free)
```bash
cd ai-smart-shopping-assistant/backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example ../.env      # If you have a Gemini key, put it in .env, never in code
uvicorn app.main:app --reload --port 8000
```
Open http://localhost:8000/docs in your browser. Try: POST /compare
`{"text": "I need 1 litre milk, 12 eggs, bread, rice and cooking oil under 1000"}`
Telugu input example: `{"text": "1 litre paalu, 12 gudlu, biyyam 500 lopu"}`

## Step 2: Tests
```bash
cd backend && python -m pytest tests -q
```

## Step 3: Frontend (Expo, web + mobile)
```bash
cd frontend
npm install
npx expo start --web     # web
npx expo start           # mobile QR scan (Expo Go app)
```
The backend must already be running (localhost:8000).

## Safety Rules
- API keys go in `.env` only, never on GitHub (`.env` is in `.gitignore`).
- User confirmation is compulsory to add to cart (`confirmed=true`).
- Payment details are never stored. There is no automatic checkout.
- Do not treat mock prices as real prices; confirm on the platform.

## Next Steps (after your confirmation)
1. Smart parsing with a Gemini key  2. Voice input  3. One-by-one integration if an official platform API is available

## Update: Lowest price first + official redirect
- Comparison results are sorted lowest price first (price + delivery fee), cheapest marked.
- Each product has an official website search link (Blinkit/Zepto/BigBasket). Open it, set your location there to see real stock/price, then Add to Cart on the official site. Demo prices are mock only.
