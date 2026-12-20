import asyncio
import logging
import json
from datetime import datetime
from pathlib import Path

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import (
    Message, CallbackQuery,
    InlineKeyboardMarkup, InlineKeyboardButton,
    LabeledPrice, PreCheckoutQuery,
    FSInputFile,
)
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN, PRODUCTS, ADMIN_ID, SUPPORT_USERNAME, BANNER_PATH

LOG_FILE = Path("sales.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("bot.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)

bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()


# ---------- ЛОГ ПРОДАЖ ----------
def log_sale(user_id: int, username: str, key: str, title: str, price: int):
    entry = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "user_id": user_id,
        "username": username,
        "product_key": key,
        "title": title,
        "price_stars": price,
    }
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def read_sales():
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def user_info(user) -> str:
    return f"id={user.id} | @{user.username or 'нет'} | {user.full_name}"


# ---------- УВЕДОМЛЕНИЕ АДМИНУ ----------
async def notify_admin(action: str, user, extra: str = ""):
    if not ADMIN_ID:
        return
    now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    username = f"@{user.username}" if user.username else "<i>без username</i>"
    text = (
        f"{action}\n\n"
        f"👤 <b>Кто:</b> {user.full_name}\n"
        f"🔗 <b>Юзер:</b> {username}\n"
        f"🆔 <b>ID:</b> <code>{user.id}</code>\n"
        f"🕒 <b>Время:</b> {now}"
    )
    if extra:
        text += f"\n\n{extra}"
    try:
        await bot.send_message(ADMIN_ID, text, disable_web_page_preview=True)
    except Exception as e:
        logger.error(f"ADMIN_NOTIFY_FAIL | {e}")


# ---------- КЛАВИАТУРЫ ----------
def main_menu() -> InlineKeyboardMarkup:
    kb = []
    for key, p in PRODUCTS.items():
        kb.append([InlineKeyboardButton(
            text=f"{p['title']} — {p['price']} ⭐",
            callback_data=f"buy:{key}"
        )])
    kb.append([InlineKeyboardButton(text="🆘 Поддержка", url=f"https://t.me/{SUPPORT_USERNAME}")])
    return InlineKeyboardMarkup(inline_keyboard=kb)


def product_menu(key: str) -> InlineKeyboardMarkup:
    p = PRODUCTS[key]
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"💳 Купить за {p['price']} ⭐", callback_data=f"pay:{key}")],
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")],
    ])


def after_buy_menu(key: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Купить ещё", callback_data="menu")],
        [InlineKeyboardButton(text="🆘 Поддержка", url=f"https://t.me/{SUPPORT_USERNAME}")],
    ])


# ---------- ОТПРАВКА С БАННЕРОМ ----------
async def send_menu(target, text: str, markup: InlineKeyboardMarkup):
    banner = Path(BANNER_PATH)
    if banner.exists():
        photo = FSInputFile(banner)
        if isinstance(target, CallbackQuery):
            try:
                await target.message.delete()
            except Exception:
                pass
            await target.message.answer_photo(photo, caption=text, reply_markup=markup)
        else:
            await target.answer_photo(photo, caption=text, reply_markup=markup)
    else:
        if isinstance(target, CallbackQuery):
            await target.message.edit_text(text, reply_markup=markup)
        else:
            await target.answer(text, reply_markup=markup)


# ---------- ХЕНДЛЕРЫ ----------
@dp.message(CommandStart())
async def start(msg: Message):
    logger.info(f"START | {user_info(msg.from_user)}")
    await notify_admin("🟢 <b>Новый старт</b>", msg.from_user, "Пользователь нажал /start")

    text = (
        "✨ <b>Добро пожаловать в магазин исходников!</b>\n\n"
        "Здесь ты найдёшь готовые решения для Telegram:\n\n"
        "🤖 <b>Бот ОТС Playerok</b> — для безопасных сделок\n"
        "🎁 <b>Бот офферов</b> — inline-режим, RU/EN\n"
        "💼 <b>Business Offers Bot</b> — офферы для Telegram Business\n"
        "💳 <b>OTC FunPay Bot</b> — сделки на FunPay\n\n"
        "⚡ Оплата проходит прямо в Telegram\n"
        "📦 Файл приходит сразу после оплаты\n\n"
        "Выбери товар 👇"
    )
    await send_menu(msg, text, main_menu())


@dp.callback_query(F.data == "menu")
async def back_menu(cb: CallbackQuery):
    logger.info(f"MENU | {user_info(cb.from_user)}")
    text = "🛒 <b>Магазин исходников</b>\n\nВыбери товар, чтобы посмотреть описание и купить:"
    await send_menu(cb, text, main_menu())
    await cb.answer()


@dp.callback_query(F.data.startswith("buy:"))
async def buy(cb: CallbackQuery):
    key = cb.data.split(":")[1]
    p = PRODUCTS[key]
    logger.info(f"OPEN_PRODUCT | {user_info(cb.from_user)} | product={key}")
    await notify_admin(
        "📂 <b>Открыл товар</b>",
        cb.from_user,
        f"📦 <b>Товар:</b> {p['title']}\n💰 <b>Цена:</b> {p['price']} ⭐"
    )

    text = (
        f"{p['title']}\n\n"
        f"<i>{p['short']}</i>\n\n"
        f"{p['desc']}\n\n"
        f"💰 Цена: <b>{p['price']} ⭐</b>"
    )
    await send_menu(cb, text, product_menu(key))
    await cb.answer()


@dp.callback_query(F.data.startswith("pay:"))
async def pay(cb: CallbackQuery):
    key = cb.data.split(":")[1]
    p = PRODUCTS[key]
    logger.info(f"PAY_INIT | {user_info(cb.from_user)} | product={key} | price={p['price']}")
    await notify_admin(
        "💳 <b>Нажал «Купить»</b>",
        cb.from_user,
        f"📦 <b>Товар:</b> {p['title']}\n💰 <b>Сумма:</b> {p['price']} ⭐\n⏳ Открыл окно оплаты"
    )

    await bot.send_invoice(
        chat_id=cb.from_user.id,
        title=p["title"],
        description=p["short"],
        payload=f"product:{key}",
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label=p["title"], amount=p["price"])],
    )
    await cb.answer("💳 Открываю окно оплаты…", show_alert=False)


@dp.pre_checkout_query()
async def pre_checkout(q: PreCheckoutQuery):
    logger.info(f"PRE_CHECKOUT | {user_info(q.from_user)} | payload={q.invoice_payload}")
    await notify_admin(
        "🧾 <b>Подтверждает оплату</b>",
        q.from_user,
        f"📦 <b>Товар:</b> {q.invoice_payload}\n💰 <b>Сумма:</b> {q.total_amount} ⭐"
    )
    await q.answer(ok=True)


@dp.message(F.successful_payment)
async def paid(msg: Message):
    payload = msg.successful_payment.invoice_payload
    key = payload.split(":")[1]
    p = PRODUCTS[key]
    price = msg.successful_payment.total_amount

    logger.info(
        f"PAID | {user_info(msg.from_user)} | product={key} | sum={price} XTR "
        f"| charge_id={msg.successful_payment.telegram_payment_charge_id}"
    )
    log_sale(msg.from_user.id, msg.from_user.username or "", key, p["title"], price)

    await notify_admin(
        "💰 <b>ОПЛАТА ПОЛУЧЕНА!</b>",
        msg.from_user,
        (
            f"📦 <b>Товар:</b> {p['title']}\n"
            f"💵 <b>Сумма:</b> {price} ⭐\n"
            f"🧾 <b>Charge ID:</b> <code>{msg.successful_payment.telegram_payment_charge_id}</code>"
        )
    )

    file_path = Path(p["file"])
    if not file_path.exists():
        await msg.answer("⚠️ Файл не найден. Напиши в поддержку.")
        logger.error(f"FILE_NOT_FOUND | {file_path}")
        return

    await msg.answer("✅ <b>Оплата получена!</b>\n\n📦 Отправляю файл и инструкцию…")

    await msg.answer_document(
        FSInputFile(file_path),
        caption=(
            f"📦 <b>{p['title']}</b>\n\n"
            "Спасибо за покупку! 💙"
        ),
    )

    await msg.answer(
        p["howto"],
        reply_markup=after_buy_menu(key),
        disable_web_page_preview=True,
    )


# ---------- АДМИН-КОМАНДЫ ----------
@dp.message(Command("stars"))
async def cmd_stars(msg: Message):
    if msg.from_user.id != ADMIN_ID:
        await msg.answer("⛔ Нет доступа.")
        return

    logger.info(f"ADMIN_CMD /stars | {user_info(msg.from_user)}")
    await notify_admin("⚙️ <b>Админ-команда</b>", msg.from_user, "Команда: /stars")

    sales = read_sales()
    total_stars = sum(s["price_stars"] for s in sales)
    text = (
        "⭐ <b>Информация по Stars</b>\n\n"
        f"🆔 Твой ADMIN_ID: <code>{ADMIN_ID}</code>\n"
        f"👤 Твой username: @{msg.from_user.username or 'нет'}\n"
        f"📊 Продаж всего: <b>{len(sales)}</b>\n"
        f"💎 Звёзд с продаж (по логу): <b>{total_stars} ⭐</b>\n\n"
        "⚠️ <i>Баланс Stars бота через Bot API посмотреть нельзя — "
        "Telegram не даёт такого метода. Смотри его в @TelegramStars "
        "или через вывод в TON.</i>"
    )
    await msg.answer(text)


@dp.message(Command("stats"))
async def cmd_stats(msg: Message):
    if msg.from_user.id != ADMIN_ID:
        return

    logger.info(f"ADMIN_CMD /stats | {user_info(msg.from_user)}")
    sales = read_sales()
    if not sales:
        await msg.answer("📭 Продаж пока нет.")
        return

    total = sum(s["price_stars"] for s in sales)
    last = sales[-10:][::-1]
    lines = [f"📊 <b>Статистика</b>\nВсего продаж: {len(sales)}\nСумма: {total} ⭐\n\nПоследние 10:"]
    for s in last:
        lines.append(
            f"• {s['time']} — {s['title']} — {s['price_stars']} ⭐ — "
            f"@{s['username'] or s['user_id']}"
        )
    await msg.answer("\n".join(lines))


@dp.message(Command("admin"))
async def cmd_admin(msg: Message):
    if msg.from_user.id != ADMIN_ID:
        await msg.answer("⛔ Нет доступа.")
        return
    logger.info(f"ADMIN_CMD /admin | {user_info(msg.from_user)}")
    await msg.answer(
        "🔐 <b>Админ-команды</b>\n\n"
        "/stars — статус Stars и лог\n"
        "/stats — статистика продаж\n"
        "/admin — это меню"
    )


async def main():
    logger.info("✅ Бот-магазин запущен")
    logger.info(f"ADMIN_ID = {ADMIN_ID}")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())