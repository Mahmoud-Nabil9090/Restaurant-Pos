"""تجهيز المنيو بالكامل (الأقسام + محطات المطبخ + الأصناف + الأسعار + الصور).

طريقة الاستخدام في أي موقع جديد أو موجود:
1. عدّل القوائم تحت (CATEGORY_IMAGES اختياري + MENU).
2. شغّل الأمر:
    bench --site YOUR_SITE execute restaurant_pos.setup.menu_seed.run

خيارات إضافية (لو احتجتها):
- استبدال كل الصور التلقائية برسومات جديدة:
    bench --site YOUR_SITE execute restaurant_pos.setup.menu_seed.run --kwargs "{'replace_images': 1}"
- إخفاء أي أصناف مطعم قديمة مش موجودة في MENU الحالي:
    bench --site YOUR_SITE execute restaurant_pos.setup.menu_seed.run --kwargs "{'hide_unlisted': 1}"
- عدم تعديل أسعار الأصناف الموجودة بالفعل (إضافة الجديد فقط):
    bench --site YOUR_SITE execute restaurant_pos.setup.menu_seed.run --kwargs "{'update_existing': 0}"

ملحوظة عن الصور:
- تقدر تسيب خانة الصورة فاضية (5 عناصر في السطر) وهيعمل صورة SVG تلقائية لأي صنف (عربي أو إنجليزي).
- أو تحط رابط/اسم الصورة كعنصر سادس في السطر:
    * اسم ملف داخل public/images/menu/ مثلاً: "my-pizza.png"
    * مسار من ERPNext Files مثلاً: "/files/pizza.jpg"
    * رابط مباشر: "https://..."
"""
import os

import frappe
from frappe.utils import cint, flt

from restaurant_pos.setup import menu_art

IMG_URL = "/assets/restaurant_pos/images/menu"

# صور اختيارية للأقسام: لو سبت القسم فاضي هيتعمله صورة SVG تلقائية
# مثال: {"مشويات": "/files/grills.jpg", "بيتزا": "pizza.png"}
CATEGORY_IMAGES = {

}

# (التصنيف، الاسم، محطة المطبخ، السعر، وقت التحضير بالدقايق، [الصورة - اختياري])
MENU = [
    ("Burgers", "Beef Burger", "Grill", 150, 12),
    ("Burgers", "Chicken Burger", "Grill", 130, 12),
    ("Burgers", "Cheese Burger", "Grill", 165, 12),
    ("Burgers", "Double Smash", "Grill", 210, 14),
    ("Burgers", "BBQ Bacon Burger", "Grill", 195, 14),
    ("Burgers", "Mushroom Swiss Burger", "Grill", 185, 14),
    ("Burgers", "Spicy Jalapeno Burger", "Grill", 175, 12),
    ("Burgers", "Crispy Chicken Burger", "Fryer", 145, 12),
    ("Burgers", "Veggie Burger", "Grill", 140, 12),
    ("Burgers", "Kids Mini Burger", "Grill", 95, 8),
    ("بيتزا" , "بينزا ميكس جبن" ,120 , 20 , "public/images/menu/pizza.jpg"),
    ("Main Dishes", "Grilled Chicken", "Grill", 180, 20),
    ("Main Dishes", "Mixed Grill", "Grill", 260, 25),
    ("Main Dishes", "Chicken Wings", "Fryer", 120, 12),
    ("Main Dishes", "Chicken Strips", "Fryer", 110, 10),
    ("Main Dishes", "Beef Steak", "Grill", 320, 22),
    ("Main Dishes", "Chicken Shawarma Plate", "Grill", 140, 12),
    ("Main Dishes", "Grilled Kofta", "Grill", 190, 18),
    ("Main Dishes", "Fish Fillet", "Fryer", 230, 15),
    ("Main Dishes", "Pasta Alfredo", "Grill", 160, 14),
    ("Main Dishes", "Chicken Fajita", "Grill", 210, 16),
    ("Sides", "French Fries", "Fryer", 50, 7),
    ("Sides", "Onion Rings", "Fryer", 55, 7),
    ("Sides", "Cheese Fries", "Fryer", 70, 8),
    ("Sides", "Sweet Potato Fries", "Fryer", 65, 8),
    ("Sides", "Coleslaw", "Cold Kitchen", 35, 3),
    ("Sides", "Mozzarella Sticks", "Fryer", 75, 8),
    ("Sides", "Potato Wedges", "Fryer", 60, 9),
    ("Sides", "Corn Cup", "Cold Kitchen", 40, 4),
    ("Sides", "Garlic Bread", "Grill", 45, 6),
    ("Sides", "Nachos", "Cold Kitchen", 85, 6),
    ("Salads", "Caesar Salad", "Cold Kitchen", 90, 5),
    ("Salads", "Greek Salad", "Cold Kitchen", 85, 5),
    ("Salads", "Tuna Salad", "Cold Kitchen", 95, 5),
    ("Salads", "Chicken Salad", "Cold Kitchen", 100, 6),
    ("Salads", "Fattoush", "Cold Kitchen", 70, 5),
    ("Salads", "Tabbouleh", "Cold Kitchen", 70, 5),
    ("Salads", "Rocca Salad", "Cold Kitchen", 75, 4),
    ("Salads", "Garden Salad", "Cold Kitchen", 60, 4),
    ("Salads", "Quinoa Salad", "Cold Kitchen", 105, 6),
    ("Salads", "Avocado Salad", "Cold Kitchen", 110, 5),
    ("Drinks", "Pepsi", "Beverages", 25, 1),
    ("Drinks", "7Up", "Beverages", 25, 1),
    ("Drinks", "Mineral Water", "Beverages", 15, 1),
    ("Drinks", "Fresh Orange Juice", "Beverages", 55, 3),
    ("Drinks", "Mango Juice", "Beverages", 60, 3),
    ("Drinks", "Lemon Mint", "Beverages", 45, 3),
    ("Drinks", "Iced Coffee", "Beverages", 55, 4),
    ("Drinks", "Turkish Coffee", "Beverages", 35, 4),
    ("Drinks", "Vanilla Milkshake", "Beverages", 75, 5),
    ("Drinks", "Chocolate Milkshake", "Beverages", 75, 5),
    ("Desserts", "Cheesecake", "Dessert", 80, 2),
    ("Desserts", "Om Ali", "Dessert", 70, 8),
    ("Desserts", "Chocolate Brownie", "Dessert", 65, 4),
    ("Desserts", "Ice Cream Cup", "Dessert", 50, 2),
    ("Desserts", "Molten Lava Cake", "Dessert", 90, 8),
    ("Desserts", "Tiramisu", "Dessert", 85, 2),
    ("Desserts", "Waffle", "Dessert", 80, 7),
    ("Desserts", "Pancakes", "Dessert", 75, 7),
    ("Desserts", "Basbousa", "Dessert", 45, 2),
    ("Desserts", "Apple Pie", "Dessert", 70, 4),
]


def _resolve_image(image):
    img = (image or "").strip()
    if not img:
        return None
    if img.startswith(("/", "http://", "https://", "data:")):
        return img
    return f"{IMG_URL}/{img}"


def _parse_row(row):
    if len(row) == 5:
        group, name, station, price, prep = row
        image = None
    elif len(row) == 6:
        group, name, station, price, prep, image = row
    else:
        raise ValueError(f"Expected 5 or 6 values in MENU row, got {len(row)}: {row!r}")
    return (
        group.strip(),
        name.strip(),
        (station or "").strip() or None,
        flt(price),
        cint(prep),
        _resolve_image(image),
    )


def _save_svg(fname, svg):
    folder = frappe.get_app_path("restaurant_pos", "public", "images", "menu")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, fname), "w", encoding="utf-8") as f:
        f.write(svg)

    # لو السيرفر ناسخ مجلد assets بدل symlink، ننسخ الملف فيه عشان الصورة تظهر فورًا من غير bench build
    assets_root = os.path.abspath(os.path.join(frappe.get_site_path(), "..", "assets", "restaurant_pos"))
    if os.path.isdir(assets_root) and not os.path.islink(assets_root):
        assets_menu = os.path.join(assets_root, "images", "menu")
        os.makedirs(assets_menu, exist_ok=True)
        with open(os.path.join(assets_menu, fname), "w", encoding="utf-8") as f:
            f.write(svg)

    return f"{IMG_URL}/{fname}"


def _sync_item_price(item_code, price, price_list, update_existing):
    if not price_list:
        return
    existing_price = frappe.db.get_value(
        "Item Price",
        {"item_code": item_code, "price_list": price_list, "selling": 1},
        ["name", "price_list_rate"],
        as_dict=True,
    )
    if existing_price:
        if update_existing and flt(existing_price.price_list_rate) != flt(price):
            frappe.db.set_value("Item Price", existing_price.name, "price_list_rate", flt(price))
    else:
        frappe.get_doc(
            {
                "doctype": "Item Price",
                "item_code": item_code,
                "price_list": price_list,
                "selling": 1,
                "price_list_rate": flt(price),
            }
        ).insert(ignore_permissions=True)


def run(replace_images=0, update_existing=1, hide_unlisted=0):
    replace_images = cint(replace_images)
    update_existing = cint(update_existing)
    hide_unlisted = cint(hide_unlisted)

    rows = [_parse_row(r) for r in MENU]
    created = updated = hidden = 0

    # 1. محطات المطبخ من المنيو
    for station in sorted({r[2] for r in rows if r[2]}):
        if not frappe.db.exists("Kitchen Station", station):
            frappe.get_doc({"doctype": "Kitchen Station", "station_name": station}).insert(
                ignore_permissions=True
            )

    # 2. التصنيفات من المنيو + CATEGORY_IMAGES (أي تصنيف جديد يتعمل تلقائي)
    groups = []
    seen_groups = set()
    first_item_for_group = {}
    for group, name, *_ in rows:
        if group not in seen_groups:
            seen_groups.add(group)
            groups.append(group)
            first_item_for_group[group] = name
    for group in CATEGORY_IMAGES:
        if group not in seen_groups:
            seen_groups.add(group)
            groups.append(group)

    group_has_image = frappe.get_meta("Item Group").has_field("image")
    for group in groups:
        if not frappe.db.exists("Item Group", group):
            frappe.get_doc(
                {
                    "doctype": "Item Group",
                    "item_group_name": group,
                    "parent_item_group": "All Item Groups",
                    "is_group": 0,
                }
            ).insert(ignore_permissions=True)
        if group_has_image:
            explicit_img = _resolve_image(CATEGORY_IMAGES.get(group))
            if explicit_img:
                frappe.db.set_value("Item Group", group, "image", explicit_img)
            else:
                current = frappe.db.get_value("Item Group", group, "image")
                if replace_images or not current:
                    svg = menu_art.render_category(group, first_item_for_group.get(group, ""))
                    url = _save_svg(f"cat-{menu_art.safe_slug(group, 'cat')}.svg", svg)
                    frappe.db.set_value("Item Group", group, "image", url)

    # 3. الأصناف + الأسعار + الصور
    price_list = (
        frappe.db.get_value("Price List", {"selling": 1, "enabled": 1}, "name")
        or ("Standard Selling" if frappe.db.exists("Price List", "Standard Selling") else None)
    )
    active_items = set()

    for group, name, station, price, prep, explicit_image in rows:
        existing = frappe.db.get_value("Item", {"item_name": name}, "name") or (
            name if frappe.db.exists("Item", name) else None
        )
        if not existing:
            doc = frappe.get_doc(
                {
                    "doctype": "Item",
                    "item_code": name,
                    "item_name": name,
                    "item_group": group,
                    "stock_uom": "Nos",
                    "is_stock_item": 0,
                    "is_restaurant_item": 1,
                    "kitchen_station": station,
                    "prep_time_min": prep,
                    "available_today": 1,
                    "disabled": 0,
                    "standard_rate": price,
                }
            ).insert(ignore_permissions=True)
            existing = doc.name
            created += 1
        else:
            vals = frappe.db.get_value(
                "Item",
                existing,
                ["item_group", "kitchen_station", "prep_time_min", "standard_rate"],
                as_dict=True,
            )
            patch = {"is_restaurant_item": 1, "available_today": 1, "disabled": 0}
            if update_existing:
                patch.update(
                    {
                        "item_group": group,
                        "kitchen_station": station,
                        "prep_time_min": prep,
                        "standard_rate": price,
                    }
                )
            else:
                if not vals.item_group:
                    patch["item_group"] = group
                if not vals.kitchen_station and station:
                    patch["kitchen_station"] = station
                if not vals.prep_time_min and prep:
                    patch["prep_time_min"] = prep
                if not vals.standard_rate:
                    patch["standard_rate"] = price
            frappe.db.set_value("Item", existing, patch)
            updated += 1

        active_items.add(existing)
        _sync_item_price(existing, price, price_list, update_existing)

        if explicit_image:
            frappe.db.set_value("Item", existing, "image", explicit_image)
        else:
            current_img = frappe.db.get_value("Item", existing, "image")
            if replace_images or not current_img:
                svg = menu_art.render(name, group)
                url = _save_svg(f"{menu_art.safe_slug(name)}.svg", svg)
                frappe.db.set_value("Item", existing, "image", url)

    # 4. اختياري: إخفاء أصناف المطعم القديمة اللي مش في MENU الحالي
    if hide_unlisted:
        for old_name in frappe.get_all("Item", filters={"is_restaurant_item": 1, "disabled": 0}, pluck="name"):
            if old_name not in active_items:
                frappe.db.set_value("Item", old_name, {"disabled": 1, "available_today": 0})
                hidden += 1

    frappe.db.commit()
    frappe.clear_cache()

    counts = {g: frappe.db.count("Item", {"item_group": g, "is_restaurant_item": 1, "disabled": 0}) for g in groups}
    print(f"created={created} updated={updated} hidden={hidden}")
    print("items per category:", counts)
    print("Category images supported:", group_has_image)
