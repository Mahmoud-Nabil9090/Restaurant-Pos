"""ملف إضافة بيانات أساسية للمطعم: مجموعات أصناف + أصناف + ترابيزات + محطات مطبخ + سواقين دليفري.

الملف ده بيديك تحكم كامل في البيانات اللي تضيفها من غير ما تحتاج تفتح ERPNext.
كل اللي عليك تعدّل القوائم اللي تحت (STATIONS / GROUPS / ITEMS / TABLES / DRIVERS)
وبعدين تشغّل الأمر ده:

    bench --site YOUR_SITE execute restaurant_pos.setup.seed_data.seed

مسح البيانات اللي الملف ده ضافها:
    bench --site YOUR_SITE execute restaurant_pos.setup.seed_data.remove

ملاحظات:
  - آمن يتشغّل أكتر من مرة: اللي موجود بيتخطّاه.
  - مش بيمسح أي بيانات من عندك.
  - الأصناف المستخدمة في أوردرات بتتخفى بدل ما تتمسح.
"""

import frappe
from frappe.utils import cint

# ═══════════════════════════════════════════════════════════════
# 1. محطات المطبخ  (Kitchen Stations)
#    التذكرة بتروح لمحطة الصنف اللي الكاشير طلبه
# ═══════════════════════════════════════════════════════════════
STATIONS = [
    "كشري",
    "طواجن",
    "جريل",
    "حلو",
    "إضافات",
]

# ═══════════════════════════════════════════════════════════════
# 2. مجموعات الأصناف (Item Groups)
#    كل مجموعة بتظهر كـ tab في شاشة الكاشير
# ═══════════════════════════════════════════════════════════════
GROUPS = [
    "كشري علب",
    "كشري أطباق",
    "طواجن",
    "سندوتشات",
    "حلو",
    "إضافات",
]

# ═══════════════════════════════════════════════════════════════
# 3. الأصناف (Items)
#    (المجموعة، اسم الصنف، السعر، محطة المطبخ، وقت التحضير بالدقايق)
#
#    عدّل الأسعار والأسماء حسب المطعم بتاعك.
#    الأصناف الجديدة اللي تضيفها هنا هتظهر في الكاشير فورًا بعد التشغيل.
# ═══════════════════════════════════════════════════════════════
ITEMS = [
    # --- كشري علب ---
    ("كشري علب", "علبة كشري صغيرة", 30, "كشري", 3),
    ("كشري علب", "علبة كشري وسط", 40, "كشري", 3),
    ("كشري علب", "علبة كشري كبيرة", 50, "كشري", 4),
    ("كشري علب", "علبة كشري سوبر", 65, "كشري", 4),
    ("كشري علب", "علبة كشري عائلي", 120, "كشري", 6),

    # --- كشري أطباق ---
    ("كشري أطباق", "طبق كشري صغير", 35, "كشري", 3),
    ("كشري أطباق", "طبق كشري وسط", 45, "كشري", 3),
    ("كشري أطباق", "طبق كشري كبير", 55, "كشري", 4),
    ("كشري أطباق", "طبق كشري مخصوص", 70, "كشري", 5),
    ("كشري أطباق", "طبق كشري بالكبدة", 85, "كشري", 6),
    ("كشري أطباق", "طبق كشري بالسجق", 85, "كشري", 6),

    # --- طواجن ---
    ("طواجن", "طاجن مكرونة لحمة مفرومة", 65, "طواجن", 12),
    ("طواجن", "طاجن مكرونة فراخ", 75, "طواجن", 12),
    ("طواجن", "طاجن مكرونة كبدة", 75, "طواجن", 12),
    ("طواجن", "طاجن مكرونة سجق", 75, "طواجن", 12),
    ("طواجن", "طاجن مكرونة ميكس لحوم", 95, "طواجن", 14),
    ("طواجن", "طاجن مكرونة بالجبنة الموتزاريلا", 85, "طواجن", 14),

    # --- سندوتشات ---
    ("سندوتشات", "سندوتش كبدة إسكندراني", 35, "جريل", 7),
    ("سندوتشات", "سندوتش سجق شرقي", 35, "جريل", 7),
    ("سندوتشات", "سندوتش سوسيس", 30, "جريل", 6),
    ("سندوتشات", "سندوتش بطاطس", 20, "جريل", 6),
    ("سندوتشات", "سندوتش بطاطس بالجبنة", 30, "جريل", 7),
    ("سندوتشات", "سندوتش شاورما فراخ", 55, "جريل", 8),
    ("سندوتشات", "سندوتش ميكس كبدة وسجق", 45, "جريل", 8),

    # --- حلو ---
    ("حلو", "رز بلبن سادة", 25, "حلو", 2),
    ("حلو", "رز بلبن بالمكسرات", 35, "حلو", 2),
    ("حلو", "رز بلبن فرن", 35, "حلو", 6),
    ("حلو", "أم علي", 45, "حلو", 8),
    ("حلو", "أم علي بالمكسرات", 55, "حلو", 8),
    ("حلو", "مهلبية", 25, "حلو", 2),
    ("حلو", "كريم كراميل", 30, "حلو", 2),

    # --- إضافات ---
    ("إضافات", "إضافة بصل مقرمش (تقلية)", 10, "إضافات", 1),
    ("إضافات", "إضافة حمص", 10, "إضافات", 1),
    ("إضافات", "إضافة عدس", 10, "إضافات", 1),
    ("إضافات", "إضافة صلصة", 10, "إضافات", 1),
    ("إضافات", "إضافة دقة", 5, "إضافات", 1),
    ("إضافات", "إضافة شطة زيت", 5, "إضافات", 1),
    ("إضافات", "إضافة كبدة", 30, "جريل", 5),
    ("إضافات", "إضافة سجق", 30, "جريل", 5),
    ("إضافات", "عيش محمص", 10, "إضافات", 2),
]

# ═══════════════════════════════════════════════════════════════
# 4. الترابيزات (Tables)
#    (المنطقة، اسم الترابيزة، السعة)
#
#    المناطق المتاحة في الـ DocType: Indoor / Outdoor / VIP
#    تقدر تضيف مناطق جديدة بتعديل ملف restaurant_table.json
# ═══════════════════════════════════════════════════════════════
TABLES = [
    # Indoor
    ("Indoor", "T1", 2),
    ("Indoor", "T2", 4),
    ("Indoor", "T3", 4),
    ("Indoor", "T4", 2),
    ("Indoor", "T5", 6),
    ("Indoor", "T6", 4),
    ("Indoor", "T7", 4),
    ("Indoor", "T8", 2),
    # Outdoor
    ("Outdoor", "O1", 4),
    ("Outdoor", "O2", 4),
    ("Outdoor", "O3", 6),
    ("Outdoor", "O4", 4),
    # VIP
    ("VIP", "VIP1", 8),
    ("VIP", "VIP2", 6),
]

# ═══════════════════════════════════════════════════════════════
# 5. سواقين دليفري (Delivery Drivers)
#    (الاسم، رقم التليفون)
# ═══════════════════════════════════════════════════════════════
DRIVERS = [
    ("أحمد محمد", "01000000001"),
    ("محمود على", "01000000002"),
    ("خالد حسن", "01000000003"),
]


# ═══════════════════════════════════════════════════════════════
#  أدوات مساعدة (مش محتاج تعدّل فيها)
# ═══════════════════════════════════════════════════════════════

def _field_ok(meta, fieldname):
    """يتأكد إن الحقل موجود في الـ DocType."""
    return meta.has_field(fieldname)


def _select_ok(meta, fieldname, value):
    """يتأكد إن القيمة ضمن اختيارات حقل Select."""
    df = meta.get_field(fieldname)
    if not df or df.fieldtype != "Select":
        return True
    opts = [o for o in (df.options or "").split("\n") if o]
    return not opts or value in opts


def _ensure_station(name):
    if not frappe.db.exists("Kitchen Station", name):
        try:
            frappe.get_doc({"doctype": "Kitchen Station", "station_name": name}).insert(ignore_permissions=True)
            frappe.db.commit()
            return "✓ created"
        except Exception as e:
            frappe.db.rollback()
            return f"✗ {e}"
    return "– exists"


def _ensure_group(name):
    if not frappe.db.exists("Item Group", name):
        try:
            frappe.get_doc({
                "doctype": "Item Group",
                "item_group_name": name,
                "parent_item_group": "All Item Groups",
                "is_group": 0,
            }).insert(ignore_permissions=True)
            frappe.db.commit()
            return "✓ created"
        except Exception as e:
            frappe.db.rollback()
            return f"✗ {e}"
    return "– exists"


def _ensure_item(group, name, price, station, prep_time):
    if frappe.db.exists("Item", name) or frappe.db.exists("Item", {"item_name": name}):
        # update missing fields only
        existing = frappe.db.get_value("Item", {"item_name": name}, "name") or name
        patch = {"is_restaurant_item": 1, "available_today": 1}
        if not frappe.db.get_value("Item", existing, "kitchen_station"):
            patch["kitchen_station"] = station
        if not frappe.db.get_value("Item", existing, "standard_rate"):
            patch["standard_rate"] = price
        frappe.db.set_value("Item", existing, patch)
        return "– exists (updated)"
    try:
        frappe.get_doc({
            "doctype": "Item",
            "item_code": name,
            "item_name": name,
            "item_group": group,
            "stock_uom": "Nos",
            "is_stock_item": 0,
            "is_restaurant_item": 1,
            "kitchen_station": station,
            "prep_time_min": prep_time,
            "available_today": 1,
            "standard_rate": price,
        }).insert(ignore_permissions=True)
        frappe.db.commit()
        return "✓ created"
    except Exception as e:
        frappe.db.rollback()
        return f"✗ {e}"


def _ensure_table(area, name, capacity):
    meta = frappe.get_meta("Restaurant Table")
    if frappe.db.exists("Restaurant Table", name) or frappe.db.exists("Restaurant Table", {"table_name": name}):
        return "– exists"
    # لو المنطقة مش من الاختيارات المتاحة، ياخد أول اختيار
    if not _select_ok(meta, "area", area):
        df = meta.get_field("area")
        opts = [o for o in (df.options or "").split("\n") if o]
        area = opts[0] if opts else area
    try:
        frappe.get_doc({
            "doctype": "Restaurant Table",
            "table_name": name,
            "area": area,
            "capacity": capacity,
        }).insert(ignore_permissions=True)
        frappe.db.commit()
        return "✓ created"
    except Exception as e:
        frappe.db.rollback()
        return f"✗ {e}"


def _ensure_driver(name, phone):
    meta = frappe.get_meta("Delivery Driver")
    key = None
    for c in ("driver_name", "full_name", "title"):
        if meta.has_field(c):
            key = c
            break
    if key and frappe.db.exists("Delivery Driver", {key: name}):
        return "– exists"
    vals = {"doctype": "Delivery Driver"}
    if meta.has_field("driver_name"):
        vals["driver_name"] = name
    if meta.has_field("phone"):
        vals["phone"] = phone
    if meta.has_field("mobile"):
        vals["mobile"] = phone
    if meta.has_field("mobile_no"):
        vals["mobile_no"] = phone
    if meta.has_field("is_active"):
        vals["is_active"] = 1
    try:
        frappe.get_doc(vals).insert(ignore_permissions=True)
        frappe.db.commit()
        return "✓ created"
    except Exception as e:
        frappe.db.rollback()
        return f"✗ {e}"


# ═══════════════════════════════════════════════════════════════
#  التشغيل
# ═══════════════════════════════════════════════════════════════

def seed():
    """إضافة كل البيانات.

    bench --site YOUR_SITE execute restaurant_pos.setup.seed_data.seed
    """
    print("\n🔧 بدأنا إضافة البيانات...\n")

    print("━━━ محطات المطبخ ━━━")
    for s in STATIONS:
        print(f"  {s}: {_ensure_station(s)}")

    print("\n━━━ مجموعات الأصناف ━━━")
    for g in GROUPS:
        print(f"  {g}: {_ensure_group(g)}")

    print("\n━━━ الأصناف ━━━")
    created = exists = failed = 0
    for group, name, price, station, prep in ITEMS:
        result = _ensure_item(group, name, price, station, prep)
        if "created" in result:
            created += 1
        elif "exists" in result:
            exists += 1
        else:
            failed += 1
            print(f"  ✗ {name}: {result}")
    print(f"  جديد: {created} | موجود: {exists} | فشل: {failed}")

    print("\n━━━ الترابيزات ━━━")
    for area, name, cap in TABLES:
        print(f"  {name} ({area}, {cap} أشخاص): {_ensure_table(area, name, cap)}")

    print("\n━━━ سواقين الدليفري ━━━")
    for name, phone in DRIVERS:
        print(f"  {name}: {_ensure_driver(name, phone)}")

    frappe.clear_cache()
    print("\n✅ خلصنا! افتح الكاشير واعمل Ctrl+Shift+R.\n")


def remove():
    """مسح البيانات اللي الملف ده ضافها بس.

    bench --site YOUR_SITE execute restaurant_pos.setup.seed_data.remove
    """
    print("\n🗑️  بنمسح البيانات...")

    # مسح الأصناف (أو إخفائها لو مستخدمة في أوردرات)
    for _g, name, *_ in ITEMS:
        if not frappe.db.exists("Item", name) and not frappe.db.exists("Item", {"item_name": name}):
            continue
        actual = frappe.db.get_value("Item", {"item_name": name}, "name") or name
        used = (
            frappe.db.exists("Restaurant Order Item", {"item": actual})
            or frappe.db.exists("Sales Invoice Item", {"item_code": actual})
        )
        if used:
            frappe.db.set_value("Item", actual, {"disabled": 1, "available_today": 0})
            print(f"  • {name}: مستخدم → اتخفى")
        else:
            try:
                frappe.delete_doc("Item", actual, ignore_permissions=True, force=True)
                print(f"  • {name}: اتمسح")
            except Exception:
                frappe.db.rollback()
                frappe.db.set_value("Item", actual, {"disabled": 1, "available_today": 0})
                print(f"  • {name}: مرتبط → اتخفى")

    # مسح الترابيزات
    for _a, name, _c in TABLES:
        for t in frappe.get_all("Restaurant Table", filters={"table_name": name}, pluck="name"):
            try:
                frappe.delete_doc("Restaurant Table", t, ignore_permissions=True, force=True)
                print(f"  • ترابيزة {name}: اتمسحت")
            except Exception:
                frappe.db.rollback()
                print(f"  • ترابيزة {name}: مرتبطة بأوردرات → سيبتها")

    frappe.db.commit()
    frappe.clear_cache()
    print("\n✅ خلصنا المسح. الأقسام والمحطات والسواقين سيبتهم (امسحهم يدوي لو عايز).\n")


def clear_old_items():
    """يمسح أو يخفي أي أصناف مطعم قديمة مش موجودة في ITEMS الحالية.

    bench --site YOUR_SITE execute restaurant_pos.setup.seed_data.clear_old_items
    """
    keep = {name for _g, name, *_ in ITEMS}
    old_items = frappe.get_all(
        "Item",
        filters={"is_restaurant_item": 1},
        fields=["name", "item_name"],
    )
    removed = hidden = 0
    for row in old_items:
        if row.name in keep or row.item_name in keep:
            continue
        used = (
            frappe.db.exists("Restaurant Order Item", {"item": row.name})
            or frappe.db.exists("Sales Invoice Item", {"item_code": row.name})
        )
        if used:
            frappe.db.set_value("Item", row.name, {"disabled": 1, "available_today": 0})
            hidden += 1
        else:
            try:
                frappe.delete_doc("Item", row.name, ignore_permissions=True, force=True)
                removed += 1
            except Exception:
                frappe.db.rollback()
                frappe.db.set_value("Item", row.name, {"disabled": 1, "available_today": 0})
                hidden += 1
    frappe.db.commit()
    frappe.clear_cache()
    print(f"🧹 تم التنظيف: محذوف {removed} | مخفي (مرتبط بأوردرات) {hidden}")
