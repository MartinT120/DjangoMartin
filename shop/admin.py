from decimal import Decimal
from django.contrib import admin
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import Category, Product


INITIAL_CATALOG = {
    "Видеокарти (GPU)": [
        (
            "ASUS ROG Strix GeForce RTX 4080 Super 16GB",
            Decimal("1149.00"),
            "Марка: ASUS | 16GB GDDR6X, DLSS 3, 3x HDMI 2.1a, 2x DisplayPort 1.4a, тройно Axial-tech охлаждане.",
        ),
        (
            "MSI Gaming X Slim GeForce RTX 4070 Ti Super 16GB",
            Decimal("879.00"),
            "Марка: MSI | 16GB GDDR6X, 256-bit шина, TRI FROZR 3 охлаждане, компактна гейминг платка.",
        ),
        (
            "Gigabyte Radeon RX 7900 XTX Gaming OC 24GB",
            Decimal("1029.00"),
            "Марка: Gigabyte | 24GB GDDR6, RDNA 3 архитектура, WINDFORCE охлаждане, Dual BIOS.",
        ),
    ],
    "Процесори (CPU)": [
        (
            "AMD Ryzen 7 7800X3D",
            Decimal("429.00"),
            "Марка: AMD | Сокет AM5, 8 ядра / 16 нишки, до 5.0 GHz, 96MB 3D V-Cache за висок FPS в игри.",
        ),
        (
            "Intel Core i7-14700K",
            Decimal("419.00"),
            "Марка: Intel | Сокет LGA1700, 20 ядра (8P + 12E) / 28 нишки, до 5.6 GHz, отключен множител.",
        ),
        (
            "AMD Ryzen 9 9950X",
            Decimal("669.00"),
            "Марка: AMD | Сокет AM5, 16 ядра / 32 нишки, до 5.7 GHz, Zen 5 архитектура за тежък рендър и стрийминг.",
        ),
    ],
    "Дънни платки": [
        (
            "ASUS TUF Gaming B650-PLUS WiFi",
            Decimal("219.00"),
            "Марка: ASUS | Сокет AM5, DDR5, PCIe 5.0 M.2 слот, Wi-Fi 6, 2.5Gb Ethernet, усилена VRM секция.",
        ),
        (
            "MSI MAG Z790 Tomahawk WiFi",
            Decimal("269.00"),
            "Марка: MSI | Сокет LGA1700, DDR5 до 7200+ MHz (OC), 4x M.2 слота, Wi-Fi 7, USB-C 20Gbps.",
        ),
        (
            "Gigabyte X670E AORUS Master",
            Decimal("479.00"),
            "Марка: Gigabyte | Сокет AM5, DDR5, PCIe 5.0 x16 и 4x PCIe 5.0 M.2, 16+2+2 фази захранване.",
        ),
    ],
    "Оперативна памет (RAM)": [
        (
            "Corsair Vengeance DDR5 32GB (2x16GB) 6000MHz CL30",
            Decimal("129.00"),
            "Марка: Corsair | 32GB кит (2x16GB), DDR5 6000 MT/s, ниска латентност CL30, поддръжка на AMD EXPO и Intel XMP.",
        ),
        (
            "Kingston FURY Beast RGB DDR5 64GB (2x32GB) 5600MHz",
            Decimal("214.00"),
            "Марка: Kingston | 64GB кит (2x32GB), DDR5 5600 MT/s, адресируема RGB подсветка и нископрофилен радиатор.",
        ),
        (
            "G.SKILL Trident Z5 Neo RGB DDR5 32GB 6000MHz CL30",
            Decimal("139.00"),
            "Марка: G.SKILL | 32GB кит (2x16GB), оптимизиран за AM5 платформи, алуминиев разсейвач.",
        ),
    ],
    "SSD дискове": [
        (
            "Samsung 990 PRO 2TB NVMe PCIe 4.0 M.2",
            Decimal("169.00"),
            "Марка: Samsung | 2TB капацитет, скорости до 7450 MB/s четене и 6900 MB/s запис, DRAM кеш.",
        ),
        (
            "Kingston KC3000 1TB PCIe 4.0 NVMe M.2",
            Decimal("94.00"),
            "Марка: Kingston | 1TB капацитет, до 7000 MB/s последователно четене, графенов алуминиев радиатор.",
        ),
        (
            "WD Black SN850X 2TB NVMe SSD",
            Decimal("164.00"),
            "Марка: Western Digital | 2TB капацитет, до 7300 MB/s, Game Mode 2.0 за бързо зареждане на игри.",
        ),
    ],
    "Захранвания и кутии": [
        (
            "Corsair RM850e 850W ATX 3.0 80+ Gold",
            Decimal("124.00"),
            "Марка: Corsair | 850W мощност, сертификат 80 PLUS Gold, напълно модулни кабели, 12VHPWR конектор за GPU.",
        ),
        (
            "be quiet! Pure Power 12 M 750W 80+ Gold",
            Decimal("114.00"),
            "Марка: be quiet! | 750W мощност, ATX 3.0 съвместимост, тих 120mm вентилатор, модулен дизайн.",
        ),
        (
            "NZXT H6 Flow RGB Compact Dual-Chamber",
            Decimal("134.00"),
            "Марка: NZXT | Панорамно закалено стъкло, 3x предварително инсталирани 120mm RGB вентилатора, отличен въздушен поток.",
        ),
    ],
}


def seed_hardware_data(sender, **kwargs):
    if Category.objects.exists() or Product.objects.exists():
        return

    for cat_name, items in INITIAL_CATALOG.items():
        category = Category.objects.create(name=cat_name)
        for prod_name, price, desc in items:
            Product.objects.create(
                name=prod_name,
                price=price,
                description=desc,
                category=category,
            )


@receiver(post_migrate)
def on_post_migrate(sender, **kwargs):
    if sender.name == "shop":
        seed_hardware_data(sender, **kwargs)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "price")
    list_filter = ("category",)
    search_fields = ("name", "description")
