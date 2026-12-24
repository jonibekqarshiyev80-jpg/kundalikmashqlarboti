# OpenRouter AI yordamchisi

## Sozlash

1. OpenRouter'dan API kalit oling.
2. Kalitni `.env` fayliga `OPENROUTER_API_KEY=...` qatorida saqlang. `.env.example` namuna sifatida berilgan; haqiqiy kalitni repozitoriyga yubormang.
3. Ixtiyoriy ravishda `.env` faylida `OPENROUTER_MODEL=openrouter/auto` ni boshqa OpenRouter model identifikatoriga almashtiring.
4. Bog‘liqliklarni o‘rnating va botni ishga tushiring:

   ```sh
   pip install -r requirements.txt
   python bot.py
   ```

Botda `/ai` buyrug‘i AI bilan suhbat rejimini yoqadi. Rejim yoqilgan paytda yuborilgan matnlar AI yordamchisiga uzatiladi; `/ai_off` rejimni o‘chirib, suhbat tarixini tozalaydi. Dars yechimlarini yuborish uchun AI rejimidan chiqing.
