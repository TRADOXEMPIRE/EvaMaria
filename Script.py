
class script(object):
    START_TXT = """<b>Hello {}, 👋

Welcome to Royal Knight Traders (@royalknighttrader) Official Resource Bot! 📚
⚔️ LEARN | EXECUTE | CONQUER

Type any trading topic, strategy, or guide name in our group to get instant PDFs, journals, and learning resources.

⚠️ More Help Check Help Button Below

⚔️ Powered by @royalknighttrader</b>"""

    HELP_TXT = """<b>How to Use the Royal Knight Traders Bot:</b>

1️⃣ Join our official channel: @royalknighttrader
2️⃣ Type any trading keyword directly in the group (e.g., "Journal", "Gold", "SMC", "Risk").
3️⃣ Tap the file's button to receive it instantly in your private DM!

💬 For support or VIP access, contact: @royalknighttrader"""

    ABOUT_TXT = """<b>✯ My Name: Royal Knight Traders Bot
✯ Brand: @royalknighttrader
✯ Tagline: LEARN | EXECUTE | CONQUER
✯ Library: Pyrogram
✯ Language: Python 3
✯ Database: MongoDB
✯ Build Status: v2.0 [Stable]</b>"""

    SOURCE_TXT = """<b>Royal Knight Traders Official Resource Bot</b>
Join our community: https://t.me"""

    MANUELFILTER_TXT = """Help: <b>Filters</b>
- Filter is the feature where users can set automated replies for a particular keyword and the bot will respond whenever a keyword is found in the message.

<b>Commands and Usage:</b>
• /filter - add a filter in chat
• /filters - list all the filters of a chat
• /del - delete a specific filter in chat
• /delall - delete the whole filters in a chat (chat owner only)"""

    BUTTON_TXT = """Help: <b>Buttons</b>
- Supports both url and alert inline buttons.
- URL buttons must be properly formatted with https://"""

    AUTOFILTER_TXT = """Help: <b>Auto Filter</b>
1. Make me the admin of your channel if it's private.
2. Make sure that your channel does not contain unwanted spam files.
3. Forward the last message to me with quotes. I'll add all the files in that channel to my database."""

    CONNECTION_TXT = """Help: <b>Connections</b>
- Used to connect bot to PM for managing filters.
• /connect - connect a particular chat to your PM
• /disconnect - disconnect from a chat
• /connections - list all your connections"""

    EXTRAMOD_TXT = """Help: <b>Extra Modules</b>
• /id - get id of a specified user
• /info - get information about a user"""

    ADMIN_TXT = """Help: <b>Admin Mods</b>
• /logs - to get the recent errors
• /stats - to get status of files in db
• /delete - to delete a specific file from db
• /users - to get list of my users and ids
• /chats - to get list of the my chats and ids
• /index - to index files from your storage channel"""

    STATUS_TXT = """★ Total Files: <code>{}</code>
★ Total Users: <code>{}</code>
★ Total Chats: <code>{}</code>
★ Used Storage: <code>{}</code>
★ Free Storage: <code>{}</code>"""

    LOG_TEXT_G = """#NewGroup
Group = {}(<code>{}</code>)
Total Members = <code>{}</code>
Added By - {}"""

    LOG_TEXT_P = """#NewUser
ID - <code>{}</code>
Name - {}"""
