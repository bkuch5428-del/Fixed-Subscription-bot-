from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def regenerate_payment_qr_keyboard(order_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text="🔄 Generate New QR",
                callback_data=f"regenerate_payment_qr:{order_id}",
            )],
        ]
    )


def payment_retry_keyboard(plan_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔄 Try Again", callback_data=f"buy:{plan_id}")],
        ]
    )

# ── Admin panel ───────────────────────────────────────────────────────────────

def admin_panel_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="➕ Add Plan",    callback_data="admin_add"),
                InlineKeyboardButton(text="✏️ Edit Plan",   callback_data="admin_edit"),
                InlineKeyboardButton(text="🗑 Delete Plan", callback_data="admin_delete"),
            ],
            [
                InlineKeyboardButton(text="🎥 Change Demo Videos", callback_data="admin_demo"),
                InlineKeyboardButton(text="🔗 Change Access Link", callback_data="admin_link"),
            ],
            [
                InlineKeyboardButton(text="📝 Edit Plan Buy Message", callback_data="admin_buymsg"),
                InlineKeyboardButton(text="💳 Edit Plan QR",          callback_data="admin_planqr"),
            ],
            [
                InlineKeyboardButton(text="📹 Start Demo Settings", callback_data="admin_startdemo"),
            ],
            [
                InlineKeyboardButton(text="🔔 Payment Reminder Settings", callback_data="admin_reminders"),
            ],
            [
                InlineKeyboardButton(text="👥 Referral Settings", callback_data="admin_referral"),
            ],
            [
                InlineKeyboardButton(text="💳 Payment Settings", callback_data="admin_payment_settings"),
            ],
            [
                InlineKeyboardButton(text="⭐ Payment with Stars", callback_data="stars:admin:open"),
            ],
            [
                InlineKeyboardButton(text="📊 Statistics", callback_data="admin_stats"),
                InlineKeyboardButton(text="� Payment Stats — Last 24H", callback_data="admin_payment_stats_24h"),
            ],
            [
                InlineKeyboardButton(text="�📢 Broadcast",  callback_data="admin_broadcast"),
            ],
            [
                InlineKeyboardButton(text="👥 Users Info", callback_data="admin_users"),
            ],
            [
                InlineKeyboardButton(text="📢 Premium Subscribers", callback_data="admin_premium_subscribers"),
            ],
            [
                InlineKeyboardButton(text="📋 Pending Payments", callback_data="admin_pending"),
                InlineKeyboardButton(text="📦 Plans",            callback_data="admin_plans"),
            ],
            [
                InlineKeyboardButton(text="⚙️ Settings", callback_data="admin_settings"),
            ],
            [
                InlineKeyboardButton(text="🔧 Maintenance Mode", callback_data="admin_maintenance"),
            ],
        ]
    )


def maintenance_keyboard(enabled: bool) -> InlineKeyboardMarkup:
    action = "Disable Maintenance" if enabled else "Enable Maintenance"
    callback = "maintenance_disable" if enabled else "maintenance_enable"
    status = "🔴 Maintenance ON" if enabled else "🟢 Maintenance OFF"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=status, callback_data="maintenance_status")],
            [InlineKeyboardButton(text=action, callback_data=callback)],
            [InlineKeyboardButton(text="⬅️ Back", callback_data="maintenance_back")],
        ]
    )


def admin_settings_keyboard() -> InlineKeyboardMarkup:
    """Settings sub-panel."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📝 Welcome Message", callback_data="settings_welcome")],
            [InlineKeyboardButton(text="💳 Payment Message",  callback_data="settings_payment")],
            [InlineKeyboardButton(text="🖼 QR Image",         callback_data="settings_qr")],
            [InlineKeyboardButton(text="👥 Support Group",    callback_data="settings_support")],
            [InlineKeyboardButton(text="⬅️ Back",             callback_data="settings_back")],
        ]
    )


def settings_cancel_keyboard() -> InlineKeyboardMarkup:
    """Shown while awaiting new setting value — lets admin bail out."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="❌ Cancel", callback_data="settings_cancel")],
        ]
    )


def admin_plan_list_keyboard(plans: list[dict], cb_prefix: str) -> InlineKeyboardMarkup:
    """Render a list of plans as inline buttons. cb_prefix:plan_id is the callback_data."""
    rows = [
        [InlineKeyboardButton(
            text=f"📦 {p['name']} — ₹{p['price']}",
            callback_data=f"{cb_prefix}:{p['id']}",
        )]
        for p in plans
    ]
    rows.append([InlineKeyboardButton(text="❌ Cancel", callback_data="admin_cancel")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def stars_admin_plan_list_keyboard(plans: list[dict]) -> InlineKeyboardMarkup:
    rows = []
    for plan in plans:
        settings = plan.get("stars_settings", {})
        enabled = settings.get("enabled", False)
        message_set = bool((settings.get("custom_message") or "").strip())
        url_set = bool((settings.get("channel_url") or "").strip())
        rows.append([
            InlineKeyboardButton(
                text=(
                    f"{'✅ ON' if enabled else '🚫 OFF'} 📦 {str(plan['name'])[:24]} "
                    f"| Msg: {'✅' if message_set else '❌'} "
                    f"URL: {'✅' if url_set else '❌'}"
                ),
                callback_data=f"stars:admin:plan:{plan['id']}",
            )
        ])
    rows.append([InlineKeyboardButton(text="⬅️ Back", callback_data="admin_cancel")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def stars_admin_plan_keyboard(plan_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Enable Stars", callback_data=f"stars:admin:enable:{plan_id}")],
            [InlineKeyboardButton(text="🚫 Disable Stars", callback_data=f"stars:admin:disable:{plan_id}")],
            [InlineKeyboardButton(text="📝 Set/Edit Custom Message", callback_data=f"stars:admin:message:{plan_id}")],
            [InlineKeyboardButton(text="🔗 Set/Edit Channel URL", callback_data=f"stars:admin:url:{plan_id}")],
            [InlineKeyboardButton(text="✏️ Change Button Label", callback_data=f"stars:admin:label:{plan_id}")],
            [InlineKeyboardButton(text="⬅️ Back", callback_data="stars:admin:list")],
        ]
    )


def stars_admin_input_keyboard(plan_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Back", callback_data=f"stars:admin:plan:{plan_id}")],
        ]
    )


def stars_user_keyboard(
    button_label: str,
    channel_url: str,
    plan_id: int,
) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=button_label, url=channel_url)],
            [InlineKeyboardButton(text="⬅️ Back", callback_data=f"stars:back:{plan_id}")],
        ]
    )


def premium_subscribers_preview_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Send", callback_data="admin_ps_send"),
                InlineKeyboardButton(text="❌ Cancel", callback_data="admin_ps_cancel"),
            ],
        ]
    )


def admin_users_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔎 Search User", callback_data="admin_users_search")],
            [InlineKeyboardButton(text="⬅️ Back", callback_data="admin_cancel")],
        ]
    )


def admin_user_details_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔎 Search Another User", callback_data="admin_users_search")],
            [InlineKeyboardButton(text="⬅️ Back to Users", callback_data="admin_users")],
            [InlineKeyboardButton(text="❌ Close", callback_data="admin_cancel")],
        ]
    )


def admin_edit_fields_keyboard(plan_id: int, is_hidden: bool = False) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📝 Name",         callback_data=f"admin_ef:{plan_id}:name")],
            [InlineKeyboardButton(text="💰 Price",        callback_data=f"admin_ef:{plan_id}:price")],
            [InlineKeyboardButton(text="⏳ Validity",     callback_data=f"admin_ef:{plan_id}:validity")],
            [InlineKeyboardButton(text="🔗 Access Link",  callback_data=f"admin_ef:{plan_id}:access_link")],
            [InlineKeyboardButton(
                text="👁️ Show Plan" if is_hidden else "👁️ Hide Plan",
                callback_data=f"admin_toggle_plan_visibility:{plan_id}",
            )],
            [
                InlineKeyboardButton(text="⬆ Move Up",   callback_data=f"admin_mv:up:{plan_id}"),
                InlineKeyboardButton(text="⬇ Move Down", callback_data=f"admin_mv:down:{plan_id}"),
            ],
            [
                InlineKeyboardButton(text="⏫ Move to Top",    callback_data=f"admin_mv:top:{plan_id}"),
                InlineKeyboardButton(text="⏬ Move to Bottom", callback_data=f"admin_mv:bottom:{plan_id}"),
            ],
            [InlineKeyboardButton(text="❌ Cancel",       callback_data="admin_cancel")],
        ]
    )


def admin_delete_confirm_keyboard(plan_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Yes, Delete", callback_data=f"admin_dc:{plan_id}"),
                InlineKeyboardButton(text="❌ No, Cancel",  callback_data="admin_cancel"),
            ]
        ]
    )


def admin_demo_done_keyboard(count: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=f"✅ Done ({count} video{'s' if count != 1 else ''} collected)",
                callback_data="admin_demo_done",
            )],
            [InlineKeyboardButton(text="❌ Cancel", callback_data="admin_cancel")],
        ]
    )


def start_demo_settings_keyboard(enabled: bool) -> InlineKeyboardMarkup:
    """Sub-menu for Start Demo Settings."""
    status = "✅ Enabled" if enabled else "🚫 Disabled"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"Status: {status}", callback_data="admin_sd_noop")],
            [InlineKeyboardButton(text="✅ Enable",  callback_data="admin_sd_enable")],
            [InlineKeyboardButton(text="🚫 Disable", callback_data="admin_sd_disable")],
            [InlineKeyboardButton(text="🔄 Change Start Demo Videos", callback_data="admin_sd_change")],
            [InlineKeyboardButton(text="⬅️ Back", callback_data="admin_cancel")],
        ]
    )


def reminder_settings_keyboard(enabled: bool) -> InlineKeyboardMarkup:
    """Sub-menu for Payment Reminder Settings."""
    status = "✅ Enabled" if enabled else "🚫 Disabled"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"Status: {status}", callback_data="admin_rm_noop")],
            [InlineKeyboardButton(text="✅ Enable",  callback_data="admin_rm_enable")],
            [InlineKeyboardButton(text="🚫 Disable", callback_data="admin_rm_disable")],
            [InlineKeyboardButton(text="⏱ Edit First Reminder Delay",   callback_data="admin_rm_first")],
            [InlineKeyboardButton(text="🕒 Edit Second Reminder Delay", callback_data="admin_rm_second")],
            [InlineKeyboardButton(text="✏ Edit 15 Minute Reminder Message", callback_data="admin_rm_msg15")],
            [InlineKeyboardButton(text="✏ Edit 24 Hour Reminder Message",   callback_data="admin_rm_msg24")],
            [InlineKeyboardButton(text="⬅️ Back", callback_data="admin_cancel")],
        ]
    )


def reminder_buy_now_keyboard(plan_id: int) -> InlineKeyboardMarkup:
    """
    Fixed, non-editable button attached to every reminder message. Reuses the
    same buy:{plan_id} callback as the normal Buy Now flow, so tapping it
    resumes payment for the exact plan the reminder was scheduled for.
    """
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💳 Buy Now", callback_data=f"buy:{plan_id}")],
        ]
    )


def start_demo_done_keyboard(count: int) -> InlineKeyboardMarkup:
    """Shown while admin is forwarding start demo videos."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text=f"✅ Done ({count} video{'s' if count != 1 else ''} collected)",
                callback_data="admin_sd_done",
            )],
            [InlineKeyboardButton(text="❌ Cancel", callback_data="admin_cancel")],
        ]
    )


def admin_confirm_save_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Save",   callback_data="admin_save"),
                InlineKeyboardButton(text="❌ Cancel", callback_data="admin_cancel"),
            ]
        ]
    )


# ── User-facing plan list (dynamic) ───────────────────────────────────────────

_SUPPORT_URL = "http://t.me/Sblous"


def unicode_bold(text: str) -> str:
    """Convert ASCII letters and digits to their Unicode bold-style forms."""
    bold_letters = (
        "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙"
        "𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳"
        "𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗"
    )
    plain_letters = (
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "abcdefghijklmnopqrstuvwxyz"
        "0123456789"
    )
    return text.translate(str.maketrans(plain_letters, bold_letters))


def plans_list_keyboard(plans: list[dict]) -> InlineKeyboardMarkup:
    """Show all plans as selectable buttons, with Support & Get Discount once at the bottom."""
    rows = [
        [InlineKeyboardButton(
            text=unicode_bold(f"📦 {p['name']} — ₹{p['price']} / {p['validity']}"),
            callback_data=f"plan:{p['id']}",
        )]
        for p in plans
    ]
    rows.append([
        InlineKeyboardButton(text=unicode_bold("📞 Support"),      url=_SUPPORT_URL),
        InlineKeyboardButton(text=unicode_bold("🏷️ Get Discount"), callback_data="open_refer"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def plan_interest_reminder_keyboard(plan_id: int) -> InlineKeyboardMarkup:
    """Keyboard sent with the plan-interest reminder.

    'Buy Now' opens the exact plan the user last viewed.
    'Get Discount' opens the referral page.
    """
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💳 Buy Now",        callback_data=f"buy:{plan_id}")],
            [InlineKeyboardButton(text="🏷️ Get Discount",   callback_data="open_refer")],
        ]
    )


def plan_detail_keyboard(plan_id: int, stars_enabled: bool = False) -> InlineKeyboardMarkup:
    """Plan detail screen — Buy Now, optional Stars link, and Back."""
    rows = [[InlineKeyboardButton(text="💳 Buy Now", callback_data=f"buy:{plan_id}")]]
    if stars_enabled:
        rows.append([InlineKeyboardButton(text="⭐ Pay with Stars", callback_data=f"stars:pay:{plan_id}")])
    rows.append([InlineKeyboardButton(text="⬅️ Back", callback_data="back")])
    return InlineKeyboardMarkup(
        inline_keyboard=rows
    )


# ── Payment flow ──────────────────────────────────────────────────────────────

def payment_details_keyboard(order_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Check Payment Status", callback_data=f"paid:{order_id}")],
            [InlineKeyboardButton(text="❌ Cancel",       callback_data=f"cancel_order:{order_id}")],
        ]
    )


def vc_payment_keyboard(order_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Check Payment Status", callback_data=f"vc_check:{order_id}")],
            [InlineKeyboardButton(text="❌ Cancel", callback_data=f"cancel_order:{order_id}")],
        ]
    )


def payment_provider_keyboard(plan_id: int, providers: list[str]) -> InlineKeyboardMarkup:
    labels = {
        "famapp": "🟢 FamApp",
        "manual": "🟠 Manual Payment",
        "vc_gateway": "🔵 VC Gateway",
    }
    rows = [
        [InlineKeyboardButton(text=labels[provider], callback_data=f"payment_method:{plan_id}:{provider}")]
        for provider in providers
    ]
    rows.append([InlineKeyboardButton(text="⬅️ Back", callback_data=f"plan:{plan_id}")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def manual_payment_keyboard(order_id: str) -> InlineKeyboardMarkup:
    """Keyboard shown on the manual payment screen."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📤 Upload Payment Screenshot", callback_data=f"upload_proof:{order_id}")],
            [InlineKeyboardButton(text="❌ Cancel",                    callback_data=f"cancel_order:{order_id}")],
        ]
    )


def manual_review_keyboard(order_id: str, user_id: int) -> InlineKeyboardMarkup:
    """Approve / Reject buttons posted to the review channel alongside the screenshot."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Approve", callback_data=f"manual_approve:{order_id}:{user_id}"),
                InlineKeyboardButton(text="❌ Reject",  callback_data=f"manual_reject:{order_id}:{user_id}"),
            ]
        ]
    )


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🏠 Main Menu", callback_data="main_menu")],
        ]
    )


# ── Referral admin keyboards ──────────────────────────────────────────────────

def referral_settings_keyboard(enabled: bool) -> InlineKeyboardMarkup:
    """Sub-panel for Referral Settings."""
    status = "✅ Enabled" if enabled else "❌ Disabled"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"Status: {status}",                    callback_data="admin_ref_noop")],
            [InlineKeyboardButton(text="✅ Enable Referral System",             callback_data="admin_ref_enable")],
            [InlineKeyboardButton(text="❌ Disable Referral System",            callback_data="admin_ref_disable")],
            [InlineKeyboardButton(text="✏️ Edit Referral Reward (%)",           callback_data="admin_ref_reward")],
            [InlineKeyboardButton(text="✏️ Edit Maximum Referral Discount (%)", callback_data="admin_ref_maxdiscount")],
            [InlineKeyboardButton(text="👥 Edit Maximum Referrals",             callback_data="admin_ref_maxreferrals")],
            [InlineKeyboardButton(text="➕ Add Referral",                       callback_data="admin_ref_add")],
            [InlineKeyboardButton(text="📊 Referral Statistics",                callback_data="admin_ref_stats")],
            [InlineKeyboardButton(text="🔄 Reset Referral Data",                callback_data="admin_ref_reset")],
            [InlineKeyboardButton(text="⬅️ Back",                               callback_data="admin_cancel")],
        ]
    )


def payment_settings_keyboard(active_provider: str) -> InlineKeyboardMarkup:
    """Sub-panel for payment configuration and active provider selection."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🖼 Change Manual Payment QR",            callback_data="admin_pm_qr")],
            [InlineKeyboardButton(text="📝 Change Manual UPI Text",              callback_data="admin_pm_upi")],
            [InlineKeyboardButton(text="⚙️ Payment Provider Settings",           callback_data="admin_payment_provider_settings")],
            [InlineKeyboardButton(text="⬅️ Back",                                callback_data="admin_cancel")],
        ]
    )


def payment_provider_settings_keyboard(active_provider: str) -> InlineKeyboardMarkup:
    labels = {
        "famapp": "FamApp",
        "manual": "Manual Payment",
        "vc_gateway": "VC Gateway",
    }

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"{'✅ ' if active_provider == 'famapp' else ''}{labels['famapp']}", callback_data="admin_pp_famapp")],
            [InlineKeyboardButton(text=f"{'✅ ' if active_provider == 'manual' else ''}{labels['manual']}", callback_data="admin_pp_manual")],
            [InlineKeyboardButton(text=f"{'✅ ' if active_provider == 'vc_gateway' else ''}{labels['vc_gateway']}", callback_data="admin_pp_vc_gateway")],
            [InlineKeyboardButton(text="⬅️ Back", callback_data="admin_payment_settings")],
        ]
    )


def referral_reset_confirm_keyboard() -> InlineKeyboardMarkup:
    """Confirmation keyboard before wiping all referral data."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Yes, Reset Everything", callback_data="admin_ref_reset_confirm"),
                InlineKeyboardButton(text="❌ Cancel",                callback_data="admin_referral"),
            ]
        ]
    )


# ── Referral reminder keyboard ────────────────────────────────────────────────

def referral_reminder_keyboard() -> InlineKeyboardMarkup:
    """Inline keyboard sent with the one-time referral reminder."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🏷️ Get Discount", callback_data="open_refer")],
        ]
    )


# ── Referral user-facing ──────────────────────────────────────────────────────

def refer_share_keyboard(referral_link: str) -> InlineKeyboardMarkup:
    """Share button that opens Telegram's native share dialog with a pre-filled message."""
    from urllib.parse import quote
    share_text = quote("🎉 Join this premium bot and unlock exclusive content!\n\n" + referral_link)
    share_url  = f"https://t.me/share/url?url={quote(referral_link)}&text={share_text}"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔗 Share Link", url=share_url)],
        ]
    )


# ── Legacy aliases (kept so older imports don't break) ────────────────────────

def product_keyboard() -> InlineKeyboardMarkup:
    """Fallback shown when no plans exist yet."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📦 View Plans", callback_data="show_plans")]
        ]
    )
