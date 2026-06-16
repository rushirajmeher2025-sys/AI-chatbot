# How to Get Your API Keys

## WeatherAPI.com (Recommended - Easy & Reliable)

### Step 1: Sign Up
1. Go to: https://www.weatherapi.com/signup.aspx
2. Fill in your details:
   - Name
   - Email
   - Password
3. Click "Sign Up"

### Step 2: Verify Email
1. Check your email inbox
2. Click the verification link

### Step 3: Get Your API Key
1. Login to: https://www.weatherapi.com/login.aspx
2. Your API key will be displayed on the dashboard
3. Copy the key (it looks like: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`)

### Step 4: Update .env
```env
WEATHER_API_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
```

**Free Tier:**
- ✅ 1,000,000 calls per month
- ✅ Current weather
- ✅ No credit card required

---

## NewsAPI.org (Already Have This)

You already have a valid News API key that's working!

Your current key: `pub_3306f7157835492d85a02c9566231ce3`

**If you need a new one:**

### Step 1: Sign Up
1. Go to: https://newsapi.org/register
2. Fill in your details
3. Click "Submit"

### Step 2: Get Your API Key
1. Your API key will be shown immediately
2. Also sent to your email
3. Copy the key

### Step 3: Update .env
```env
NEWS_API_KEY=your_new_key_here
```

**Free Tier:**
- ✅ 100 requests per day
- ✅ Top headlines
- ✅ Category-based news
- ⚠️ Developer accounts get yesterday's news only

---

## Quick Setup Checklist

- [ ] Sign up for WeatherAPI.com
- [ ] Verify your email
- [ ] Copy your WeatherAPI key
- [ ] Update `.env` file with the new key
- [ ] Save the `.env` file
- [ ] Close all terminals
- [ ] Run `python main.py` again
- [ ] Test with "weather in Mumbai"

---

## Testing Your Setup

After updating your `.env`, test with:

```
python main.py
```

Then try:
- `weather in Mumbai`
- `is it raining in Delhi`
- `cricket news`
- `technology news`

If you see actual weather data and news, you're all set! 🎉
