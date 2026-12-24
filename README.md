# AI Smart Shopping Assistant (MVP)

Beginner kosam simple ga. **Mock data matrame** — Zepto/Blinkit/BigBasket real prices kaavu, demo prices. Scraping ledu, login bypass ledu. Real integration official/authorized API tho matrame tarvata. Checkout/payment automatic ga eppudu avvadu; meeru confirm chesina tarvata product link open chesi meeru pay cheyyali.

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
backend/app/nlp.py         Telugu/English parser (paalu, gudlu, biyyam...)
backend/app/providers.py   Mock catalog + platform search links
backend/app/models.py      Pydantic models
backend/app/database.py    SQLite
backend/app/ai_service.py  Gemini optional hook (.env key)
backend/tests/             Tests
frontend/App.js            Navigation (8 pages)
frontend/src/screens/      Home, Chat, Search, Comparison, Cart, History, Preferences, Settings
frontend/src/services/api.js
```

## Step 1: Backend run cheyyandi (free)
```bash
cd ai-smart-shopping-assistant/backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example ../.env      # Gemini key unte .env lo veyyandi, code lo vaddu
uvicorn app.main:app --reload --port 8000
```
Browser lo http://localhost:8000/docs open cheyyandi. Try: POST /compare
`{"text": "I need 1 litre milk, 12 eggs, bread, rice and cooking oil under 1000"}`
Telugu: `{"text": "1 litre paalu, 12 gudlu, biyyam 500 lopu"}`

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
Backend munduga run avuthu undali (localhost:8000).

## Safety Rules
- API keys `.env` lone, GitHub lo eppudu veyyoddu (`.gitignore` lo undi).
- Cart add ki user confirmation compulsory (`confirmed=true`).
- Payment details store cheyyamu. Checkout automatic ledu.
- Mock prices ni real prices ga nammoddu; platform lo confirm cheyyandi.

## Next Steps (mee confirmation tarvata)
1. Gemini key tho smart parsing  2. Voice input  3. Official platform API unte okkokka integration

## Update: Lowest price first + official redirect
- Comparison results are sorted lowest price first (price + delivery fee), cheapest marked.
- Each product has an official website search link (Blinkit/Zepto/BigBasket). Open it, set your location there to see real stock/price, then Add to Cart on the official site. Demo prices are mock only.
