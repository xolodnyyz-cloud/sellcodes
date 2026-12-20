BOT_TOKEN = "9166578638:AAFsL-e_EiaM4V-3pH6jQFMp_JCAvdqD1ow"

SUPPORT_USERNAME = "menyzovytmarkov"
BANNER_PATH = "banner.jpg"

ADMIN_ID = 955456156

PRODUCTS = {
    "otc": {
        "title": "🤖 Фулл код бота ОТС Playerok",
        "short": "Готовый бот для ОТС-сделок на Playerok",
        "desc": (
            "Полноценный исходник Telegram-бота для безопасных сделок "
            "на Playerok:\n\n"
            "• Создание сделок\n"
            "• Кошельки: TON, USDT, карта РФ, иностранная карта, СБП, звёзды\n"
            "• Подтверждение оплаты и передачи подарка\n"
            "• Админ-панель\n"
            "• База данных SQLite\n\n"
            "📦 В архиве: все .py файлы, requirements.txt, README с инструкцией."
        ),
        "file": "products/otc_playerok.zip",
        "price": 100,
        "howto": (
            "📘 <b>Инструкция по запуску бота ОТС Playerok</b>\n\n"
            "1️⃣ <b>Распакуй архив</b> в отдельную папку.\n"
            "2️⃣ <b>Установи Python 3.10+</b> с сайта python.org "
            "(обязательно галочка «Add Python to PATH»).\n"
            "3️⃣ Открой папку с кодом, в адресной строке Проводника введи "
            "<code>cmd</code> и нажми Enter.\n"
            "4️⃣ Установи зависимости:\n"
            "<code>pip install -r requirements.txt</code>\n"
            "5️⃣ Создай бота в @BotFather (<code>/newbot</code>) и скопируй токен.\n"
            "6️⃣ Создай файл <code>.env</code> рядом с кодом и впиши:\n"
            "<code>BOT_TOKEN=твой_токен</code>\n"
            "<code>ADMIN_IDS=твой_числовой_id</code>\n"
            "(свой ID узнай в @userinfobot)\n"
            "7️⃣ Открой <code>handlers.py</code> и замени:\n"
            "• <code>pIayerokofcbot</code> → username своего бота\n"
            "• <code>playerok_supportz</code> → свой саппорт\n"
            "8️⃣ Запусти бота:\n"
            "<code>python main.py</code>\n"
            "9️⃣ Проверь: напиши боту <code>/start</code> в Telegram.\n\n"
            "⚠️ <b>Важно:</b> файл <code>bot_photo.jpg</code> должен лежать "
            "рядом с <code>main.py</code>. База <code>bot_database.db</code> "
            "создастся автоматически при первом запуске.\n\n"
            "🆘 Если что-то не работает — пиши в поддержку."
        ),
    },

    "offers": {
        "title": "🎁 Фулл код офферов",
        "short": "Бот для офферов через inline-режим",
        "desc": (
            "Исходник бота-офферов с inline-режимом:\n\n"
            "• Создание офферов прямо в чате\n"
            "• Кнопки «Принять / Отклонить»\n"
            "• Инструкция по передаче подарка\n"
            "• Поддержка RU / EN\n"
            "• Автоподстановка ссылки на NFT\n\n"
            "📦 В архиве: main.py, database.py, requirements.txt."
        ),
        "file": "products/offers_full.zip",
        "price": 200,
        "howto": (
            "📘 <b>Инструкция по запуску бота офферов</b>\n\n"
            "1️⃣ <b>Распакуй архив</b> в отдельную папку.\n"
            "2️⃣ <b>Установи Python 3.10+</b> (python.org, галочка «Add to PATH»).\n"
            "3️⃣ Открой папку с кодом, введи в адресную строку <code>cmd</code> + Enter.\n"
            "4️⃣ Установи зависимости:\n"
            "<code>pip install -r requirements.txt</code>\n"
            "5️⃣ Создай бота в @BotFather (<code>/newbot</code>) и скопируй токен.\n"
            "6️⃣ Открой <code>main.py</code> и впиши в самом верху:\n"
            "<code>BOT_TOKEN = \"твой_токен\"</code>\n"
            "<code>GUARANTOR_USERNAME = \"твой_username\"</code>\n"
            "(username без @ — это аккаунт, куда будут приходить подарки)\n"
            "7️⃣ Запусти бота:\n"
            "<code>python main.py</code>\n"
            "8️⃣ <b>Как пользоваться:</b> в любом чате Telegram напиши\n"
            "<code>@username_твоего_бота t.me/nft/Ice-1 2000</code>\n"
            "(или <code>... 2000 en</code> для англ., <code>... 2000 gram</code> "
            "для GRAM) — появится карточка оффера.\n"
            "9️⃣ Проверь, что бот работает в inline-режиме: "
            "@BotFather → твой бот → <b>Bot Settings → Inline Mode → Turn on</b>.\n\n"
            "⚠️ <b>Важно:</b> база <code>deals.db</code> создастся сама. "
            "Бот работает только в inline-режиме (команды /start у него нет).\n\n"
            "🆘 Если что-то не работает — пиши в поддержку."
        ),
    },

    "biznesoffer": {
        "title": "💼 Business Offers Bot",
        "short": "Офферы для Telegram Business — без плашки via",
        "desc": (
            "Исходник бота для офферов с поддержкой Telegram Business:\n\n"
            "• Inline-офферы\n"
            "• Бизнес-офферы прямо в чате бизнес-аккаунта\n"
            "• 🔥 БЕЗ плашки «via @бот» под сообщениями — выглядит как обычное "
            "сообщение от бизнес-аккаунта (в бизнес-чатах)\n"
            "• Кнопки Принять / Отклонить / Передать / Подтвердить\n"
            "• Уведомления владельцу бизнес-аккаунта\n"
            "• Команды /business, /business_deals, /business_offer, /business_confirm\n"
            "• База SQLite\n\n"
            "📦 В архиве: main.py, database.py, requirements.txt, README."
        ),
        "file": "products/biznesoffer_full.zip",
        "price": 300,
        "howto": (
            "📘 <b>Инструкция по запуску Business Offers Bot</b>\n\n"
            "1️⃣ <b>Распакуй архив</b> в отдельную папку.\n"
            "2️⃣ <b>Установи Python 3.10+</b> (python.org, галочка «Add to PATH»).\n"
            "3️⃣ Открой папку с кодом, введи в адресную строку <code>cmd</code> + Enter.\n"
            "4️⃣ Установи зависимости:\n"
            "<code>pip install -r requirements.txt</code>\n"
            "5️⃣ Создай бота в @BotFather (<code>/newbot</code>) и скопируй токен.\n"
            "6️⃣ Открой <code>main.py</code> и впиши:\n"
            "<code>BOT_TOKEN = \"твой_токен\"</code>\n"
            "<code>GUARANTOR_USERNAME = \"твой_username\"</code>\n"
            "(username без @ — аккаунт, куда идут подарки)\n"
            "7️⃣ Запусти: <code>python main.py</code>\n"
            "8️⃣ <b>Подключи Telegram Business:</b>\n"
            "Настройки → Telegram Business → Чат-боты → выбери своего бота.\n"
            "9️⃣ <b>Команды в бизнес-чате:</b>\n"
            "<code>/business</code> — список Business-подключений\n"
            "<code>/business_deals</code> — активные бизнес-офферы\n"
            "<code>/business_offer t.me/nft/Ice-1 2000</code> — создать оффер\n"
            "<code>/business_confirm 123</code> — подтвердить сделку\n\n"
            "🔥 <b>Почему это выгодно:</b>\n"
            "Сообщения через Business-подключение выглядят как обычные "
            "сообщения бизнес-аккаунта — <b>без плашки «via @бот»</b>. "
            "Это повышает доверие и увеличивает шансы на успешную сделку.\n\n"
            "⚠️ <b>Важно:</b> база <code>deals.db</code> создастся сама. "
            "Для inline-офферов включи Inline Mode в @BotFather.\n\n"
            "🆘 Если что-то не работает — пиши в поддержку."
        ),
    },

    "funpay": {
        "title": "💳 OTC FunPay Bot",
        "short": "Готовый бот для сделок на FunPay",
        "desc": (
            "Исходник Telegram-бота для безопасных сделок OTC на FunPay:\n\n"
            "• Создание сделок\n"
            "• Поддержка кошельков: TON, USDT, карта РФ, СБП, звёзды\n"
            "• Подтверждение оплаты и передачи товара\n"
            "• Админ-панель\n"
            "• База SQLite\n\n"
            "📦 В архиве: main.py, database.py, requirements.txt, README."
        ),
        "file": "products/funpay_full.zip",
        "price": 100,
        "howto": (
            "📘 <b>Инструкция по запуску OTC FunPay Bot</b>\n\n"
            "1️⃣ <b>Распакуй архив</b> в отдельную папку.\n"
            "2️⃣ <b>Установи Python 3.10+</b> с сайта python.org "
            "(обязательно галочка «Add Python to PATH»).\n"
            "3️⃣ Открой папку с кодом, в адресной строке Проводника введи "
            "<code>cmd</code> и нажми Enter.\n"
            "4️⃣ Установи зависимости:\n"
            "<code>pip install -r requirements.txt</code>\n"
            "5️⃣ Создай бота в @BotFather (<code>/newbot</code>) и скопируй токен.\n"
            "6️⃣ Создай файл <code>.env</code> рядом с кодом и впиши:\n"
            "<code>BOT_TOKEN=твой_токен</code>\n"
            "<code>ADMIN_IDS=твой_числовой_id</code>\n"
            "(свой ID узнай в @userinfobot)\n"
            "7️⃣ Открой <code>handlers.py</code> и замени:\n"
            "• username бота → на своего\n"
            "• поддержку → на свой аккаунт\n"
            "8️⃣ Запусти бота:\n"
            "<code>python main.py</code>\n"
            "9️⃣ Проверь: напиши боту <code>/start</code> в Telegram.\n\n"
            "⚠️ <b>Важно:</b> база <code>bot_database.db</code> создастся "
            "автоматически при первом запуске. Файлы изображений должны лежать "
            "рядом с <code>main.py</code>.\n\n"
            "🆘 Если что-то не работает — пиши в поддержку."
        ),
    },
    }
