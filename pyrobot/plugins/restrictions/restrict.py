from pyrogram import Client, filters
from pyrogram.types import ChatPermissions
from pyrobot import COMMAND_HAND_LER
from pyrobot.helper_functions.extract_user import extract_user
from pyrobot.helper_functions.string_handling import extract_time
from pyrobot.helper_functions.cust_p_filters import admin_fliter


@Client.on_message(filters.command("mute", COMMAND_HAND_LER) & admin_fliter)
async def mute_user(_, message):
    user_id, user_first_name, _ = extract_user(message)

    try:
        await message.chat.restrict_member(
            user_id=user_id, permissions=ChatPermissions()
        )
    except Exception as error:
        await message.reply_text(str(error))
    else:
        if str(user_id).lower().startswith("@"):
            await message.reply_text(
                "👍🏻 " f"{user_first_name}" " ലവന്റെ വായടച്ചിട്ടുണ്ട്! 🤐"
            )
        else:
            await message.reply_text(
                "👍🏻 "
                f"<a href='tg://user?id={user_id}'>"
                "ലവന്റെ"
                "</a>"
                " വായടച്ചിട്ടുണ്ട്! 🤐"
            )


@Client.on_message(filters.command("tmute", COMMAND_HAND_LER) & admin_fliter)
async def temp_mute_user(_, message):
    if not len(message.command) > 1:
        return

    # the time string is the last argument:
    # ".tban 2h" (in reply) or ".tban @user 2h"
    time_string = message.command[-1]
    until_date_val = extract_time(time_string)
    if until_date_val is None:
        await message.reply_text(
            (
                "അസാധുവായ സമയ തരം വ്യക്തമാക്കി. "
                "പ്രതീക്ഷിച്ചതു m, h, or d, കിട്ടിയത്: {}"
            ).format(time_string[-1])
        )
        return

    user_id, user_first_name, _ = extract_user(
        message, skip_args=(time_string,)
    )

    try:
        await message.chat.restrict_member(
            user_id=user_id, permissions=ChatPermissions(), until_date=until_date_val
        )
    except Exception as error:
        await message.reply_text(str(error))
    else:
        if str(user_id).lower().startswith("@"):
            await message.reply_text(
                "കുറച്ചുനേരം മിണ്ടാതിരിക്ക്! 😠"
                f"{user_first_name}"
                f" muted for {message.command[1]}!"
            )
        else:
            await message.reply_text(
                "കുറച്ചുനേരം മിണ്ടാതിരിക്ക്! 😠"
                f"<a href='tg://user?id={user_id}'>"
                "ലവന്റെ"
                "</a>"
                " വായ "
                f" muted for {message.command[1]}!"
            )
