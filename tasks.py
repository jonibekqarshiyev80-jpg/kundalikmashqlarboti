TASKS = [
    {
        "id": 0,
        "title": "Salom mehmon",
        "xp": 10,
        "prompt": (
            "<code>salom_mehmon(ism)</code> funksiyasini yozing.\n"
            "U <code>\"Salom, &lt;ism&gt;!\"</code> matnini qaytarsin."
        ),
        "func_name": "salom_mehmon",
        "tests": [
            (("Ali",), "Salom, Ali!"),
            (("Xosiyat",), "Salom, Xosiyat!"),
        ],
    },
    {
        "id": 1,
        "title": "Mini kalkulyator",
        "xp": 20,
        "prompt": (
            "<code>calc(op, a, b)</code> funksiyasini yozing.\n"
            "<code>op</code>: <code>'+'</code>, <code>'-'</code>, <code>'*'</code> yoki <code>'/'</code>.\n"
            "Bo‘lishda <code>b == 0</code> bo‘lsa <code>\"Xato\"</code> qaytarsin."
        ),
        "func_name": "calc",
        "tests": [
            (("+", 4, 6), 10),
            (("-", 10, 3), 7),
            (("*", 5, 2), 10),
            (("/", 8, 2), 4.0),
            (("/", 5, 0), "Xato"),
        ],
    },
    {
        "id": 2,
        "title": "Juft yoki toq",
        "xp": 10,
        "prompt": (
            "<code>juft_yoki_toq(son)</code> funksiyasini yozing.\n"
            "Son juft bo‘lsa <code>\"juft\"</code>, aks holda <code>\"toq\"</code> qaytarsin."
        ),
        "func_name": "juft_yoki_toq",
        "tests": [
            ((2,), "juft"),
            ((7,), "toq"),
            ((-4,), "juft"),
        ],
    },
    {
        "id": 3,
        "title": "Kattasini topish",
        "xp": 10,
        "prompt": (
            "<code>kattasini_top(a, b)</code> funksiyasini yozing.\n"
            "Ikki sondan kattasini qaytarsin. Sonlar teng bo‘lsa, istalganini qaytarsa bo‘ladi."
        ),
        "func_name": "kattasini_top",
        "tests": [
            ((4, 9), 9),
            ((12, 3), 12),
            ((5, 5), 5),
        ],
    },
    {
        "id": 4,
        "title": "Sonning kvadrati",
        "xp": 10,
        "prompt": (
            "<code>kvadrat(son)</code> funksiyasini yozing.\n"
            "Sonning kvadratini qaytarsin."
        ),
        "func_name": "kvadrat",
        "tests": [
            ((3,), 9),
            ((-4,), 16),
            ((0,), 0),
        ],
    },
    {
        "id": 5,
        "title": "Son ishorasi",
        "xp": 10,
        "prompt": (
            "<code>son_ishorasi(son)</code> funksiyasini yozing.\n"
            "Musbat son uchun <code>\"musbat\"</code>, manfiy son uchun "
            "<code>\"manfiy\"</code>, nol uchun <code>\"nol\"</code> qaytarsin."
        ),
        "func_name": "son_ishorasi",
        "tests": [
            ((8,), "musbat"),
            ((-2,), "manfiy"),
            ((0,), "nol"),
        ],
    },
    {
        "id": 6,
        "title": "Chegirmani hisoblash",
        "xp": 15,
        "prompt": (
            "<code>chegirmali_narx(narx, foiz)</code> funksiyasini yozing.\n"
            "Chegirmadan keyingi narxni qaytarsin."
        ),
        "func_name": "chegirmali_narx",
        "tests": [
            ((100, 20), 80.0),
            ((250, 10), 225.0),
            ((80, 0), 80.0),
        ],
    },
    {
        "id": 7,
        "title": "Baho harfi",
        "xp": 15,
        "prompt": (
            "<code>baho_harfi(baho)</code> funksiyasini yozing.\n"
            "90 va undan yuqori — <code>\"A\"</code>, 80–89 — <code>\"B\"</code>, "
            "70–79 — <code>\"C\"</code>, 60–69 — <code>\"D\"</code>, "
            "60 dan past — <code>\"F\"</code> qaytarsin."
        ),
        "func_name": "baho_harfi",
        "tests": [
            ((95,), "A"),
            ((85,), "B"),
            ((75,), "C"),
            ((65,), "D"),
            ((40,), "F"),
        ],
    },
    {
        "id": 8,
        "title": "Oxirgi harf",
        "xp": 10,
        "prompt": (
            "<code>oxirgi_harf(matn)</code> funksiyasini yozing.\n"
            "Bo‘sh bo‘lmagan matnning oxirgi harfini qaytarsin."
        ),
        "func_name": "oxirgi_harf",
        "tests": [
            (("salom",), "m"),
            (("Python",), "n"),
        ],
    },
    {
        "id": 9,
        "title": "Darajaga oshirish",
        "xp": 15,
        "prompt": (
            "<code>darajaga_oshir(asos, daraja)</code> funksiyasini yozing.\n"
            "Sonni berilgan darajaga oshirib, natijani qaytarsin."
        ),
        "func_name": "darajaga_oshir",
        "tests": [
            ((2, 3), 8),
            ((5, 2), 25),
            ((7, 0), 1),
        ],
    },
]


def _make_task(
    task_id: int,
    title: str,
    signature: str,
    description: str,
    tests: list,
    xp: int = 10,
) -> dict:
    return {
        "id": task_id,
        "title": title,
        "xp": xp,
        "prompt": f"<code>{signature}</code> funksiyasini yozing.\n{description}",
        "func_name": signature.partition("(")[0],
        "tests": tests,
    }


TASKS.extend(
    [
        _make_task(10, "Yig‘indi", "yigindi(a, b)", "Ikki son yig‘indisini qaytarsin.", [((3, 5), 8), ((-2, 7), 5)]),
        _make_task(11, "Ayirma", "ayirma(a, b)", "Birinchi sondan ikkinchi sonni ayirib qaytarsin.", [((9, 4), 5), ((3, 8), -5)]),
        _make_task(12, "Ko‘paytma", "kopaytma(a, b)", "Ikki son ko‘paytmasini qaytarsin.", [((4, 3), 12), ((-2, 5), -10)]),
        _make_task(13, "Bo‘lish", "bolinma(a, b)", "Birinchi sonni ikkinchisiga bo‘lsin. Ikkinchi son nol bo‘lsa, <code>\"Xato\"</code> qaytarsin.", [((10, 2), 5.0), ((7, 2), 3.5), ((5, 0), "Xato")], 15),
        _make_task(14, "Qoldiq", "qoldiq(a, b)", "Birinchi sonni ikkinchisiga bo‘lgandagi qoldiqni qaytarsin.", [((10, 3), 1), ((14, 5), 4)]),
        _make_task(15, "Uchga karralimi", "uchga_karralimi(son)", "Son 3 ga bo‘linsa <code>True</code>, aks holda <code>False</code> qaytarsin.", [((9,), True), ((10,), False), ((0,), True)]),
        _make_task(16, "Oraliqni tekshirish", "oraliqdami(son, quyi, yuqori)", "Son berilgan oraliq ichida yoki chegarasida bo‘lsa <code>True</code> qaytarsin.", [((5, 1, 8), True), ((1, 1, 8), True), ((9, 1, 8), False)]),
        _make_task(17, "Uch sondan kattasi", "eng_kattasi_uchta(a, b, c)", "Uchta sondan eng kattasini qaytarsin.", [((2, 9, 4), 9), ((10, 3, 8), 10), ((1, 2, 7), 7)]),
        _make_task(18, "Teng tomonli uchburchak", "teng_tomonli(a, b, c)", "Tomonlari teng bo‘lsa <code>True</code>, aks holda <code>False</code> qaytarsin.", [((4, 4, 4), True), ((4, 4, 5), False)]),
        _make_task(19, "Uchburchak mumkinmi", "uchburchak_mumkinmi(a, b, c)", "Uchta tomon uchburchak hosil qilsa <code>True</code>, aks holda <code>False</code> qaytarsin.", [((3, 4, 5), True), ((1, 2, 5), False), ((2, 2, 4), False)], 15),
        _make_task(20, "To‘rtburchak yuzi", "tortburchak_yuzasi(eni, boyi)", "To‘rtburchakning yuzini qaytarsin.", [((4, 6), 24), ((3, 5), 15)]),
        _make_task(21, "Aylana uzunligi", "aylana_uzunligi(radius)", "Aylana uzunligini 3.14 qiymatidan foydalanib hisoblasin.", [((1,), 6.28), ((2,), 12.56)]),
        _make_task(22, "Farengeytni Selsiyga", "farengeyt_selsiy(f)", "Farengeyt haroratini Selsiyga o‘girib qaytarsin.", [((32,), 0.0), ((212,), 100.0)]),
        _make_task(23, "Selsiyni Farengeytga", "selsiy_farengeyt(c)", "Selsiy haroratini Farengeytga o‘girib qaytarsin.", [((0,), 32.0), ((100,), 212.0)]),
        _make_task(24, "Daqiqani sekundga", "daqiqani_sekundga(daqiqa)", "Daqiqani sekundga aylantirib qaytarsin.", [((1,), 60), ((5,), 300)]),
        _make_task(25, "Soatni daqiqaga", "soatni_daqiqaga(soat)", "Soatni daqiqaga aylantirib qaytarsin.", [((2,), 120), ((3,), 180)]),
        _make_task(26, "Birinchi harf", "birinchi_harf(matn)", "Bo‘sh bo‘lmagan matnning birinchi harfini qaytarsin.", [(("salom",), "s"), (("Python",), "P")]),
        _make_task(27, "Ikkinchi harf", "ikkinchi_harf(matn)", "Kamida ikkita belgili matnning ikkinchi harfini qaytarsin.", [(("salom",), "a"), (("bot",), "o")]),
        _make_task(28, "Matnni teskari qilish", "teskari_matn(matn)", "Matnni teskari tartibda qaytarsin.", [(("salom",), "molas"), (("abc",), "cba")]),
        _make_task(29, "Matnlarni birlashtirish", "birlashtir(a, b)", "Ikkita matnni ketma-ket qo‘shib qaytarsin.", [(("kun", "bot"), "kunbot"), (("Py", "thon"), "Python")]),
        _make_task(30, "Indeksdagi harf", "harfni_ol(matn, indeks)", "Berilgan indeksdagi belgini qaytarsin.", [(("salom", 0), "s"), (("salom", 3), "o")]),
        _make_task(31, "Harf matnda bormi", "harf_bormi(matn, harf)", "Harf matn ichida bo‘lsa <code>True</code>, bo‘lmasa <code>False</code> qaytarsin.", [(("salom", "a"), True), (("salom", "z"), False)]),
        _make_task(32, "Katta harflar", "katta_harf(matn)", "Matndagi harflarni katta harflarga o‘girib qaytarsin.", [(("salom",), "SALOM"), (("Python",), "PYTHON")]),
        _make_task(33, "Kichik harflar", "kichik_harf(matn)", "Matndagi harflarni kichik harflarga o‘girib qaytarsin.", [(("SALOM",), "salom"), (("PyThOn",), "python")]),
        _make_task(34, "Matnni takrorlash", "matnni_takrorla(matn, son)", "Matnni berilgan marta takrorlab qaytarsin.", [(("ha", 3), "hahaha"), (("a", 4), "aaaa")]),
        _make_task(35, "Dastlabki uchta belgi", "dastlabki_uch(matn)", "Matnning dastlabki uchta belgisini qaytarsin.", [(("salom",), "sal"), (("Python",), "Pyt")]),
        _make_task(36, "Oxirgi ikki belgi", "oxirgi_ikki(matn)", "Kamida ikkita belgili matnning oxirgi ikki belgisini qaytarsin.", [(("salom",), "om"), (("Python",), "on")]),
        _make_task(37, "Matndan almashtirish", "almashtir(matn, eski, yangi)", "Matndagi eski belgining barcha uchragan joylarini yangisiga almashtirsin.", [(("olma", "a", "o"), "olmo"), (("banana", "a", "o"), "bonono")]),
        _make_task(38, "Unli harfmi", "unli_harfmi(harf)", "Ingliz alifbosidagi a, e, i, o, u unlilaridan biri bo‘lsa <code>True</code> qaytarsin. Katta harfni ham hisobga olsin.", [(("a",), True), (("E",), True), (("b",), False)]),
        _make_task(39, "Oydagi kunlar", "oy_kunlari(oy)", "Oy raqamiga qarab kunlar sonini qaytarsin. Noto‘g‘ri oy uchun 0 qaytarsin.", [((1,), 31), ((4,), 30), ((2,), 28), ((13,), 0)], 15),
        _make_task(40, "Kabisa yili", "kabisa_yilimi(yil)", "Kabisa yili bo‘lsa <code>True</code>, aks holda <code>False</code> qaytarsin.", [((2024,), True), ((2023,), False), ((2000,), True), ((1900,), False)], 15),
        _make_task(41, "VIP chegirmasi", "vip_narx(narx, vip)", "VIP mijozga 20 foiz, boshqalarga 10 foiz chegirma qo‘llab, yakuniy narxni qaytarsin.", [((100, True), 80.0), ((100, False), 90.0)]),
        _make_task(42, "Yetkazib berish narxi", "yetkazish_narxi(km)", "Narx 5000 so‘mdan boshlanadi va har bir kilometr uchun 1000 so‘m qo‘shiladi.", [((0,), 5000), ((3,), 8000)]),
        _make_task(43, "Harorat tavsifi", "harorat_tavsiyasi(c)", "Harorat 0 yoki past bo‘lsa <code>\"sovuq\"</code>, 30 yoki yuqori bo‘lsa <code>\"issiq\"</code>, qolganida <code>\"iliq\"</code> qaytarsin.", [((-2,), "sovuq"), ((20,), "iliq"), ((35,), "issiq")]),
        _make_task(44, "Hafta kuni", "hafta_kuni(raqam)", "1 dan 7 gacha bo‘lgan raqamga mos hafta kunini qaytarsin. Boshqa raqam uchun <code>\"xato\"</code> qaytarsin.", [((1,), "dushanba"), ((5,), "juma"), ((7,), "yakshanba"), ((0,), "xato")], 15),
        _make_task(45, "Ikki xonali son", "ikki_xonalimi(son)", "Son 10 dan 99 gacha bo‘lsa <code>True</code>, aks holda <code>False</code> qaytarsin.", [((25,), True), ((9,), False), ((100,), False)]),
        _make_task(46, "Foizni hisoblash", "foizni_hisobla(son, foiz)", "Sonning berilgan foizini hisoblab qaytarsin.", [((200, 10), 20.0), ((80, 25), 20.0)]),
        _make_task(47, "Amalni bajarish", "amalni_bajar(a, amal, b)", "Amal <code>\"+\"</code> bo‘lsa qo‘shsin, <code>\"-\"</code> bo‘lsa ayirsin, boshqa holatda <code>\"xato\"</code> qaytarsin.", [((4, "+", 3), 7), ((9, "-", 2), 7), ((1, "*", 2), "xato")]),
        _make_task(48, "Sonlarni solishtirish", "solishtir(a, b)", "Birinchi son katta bo‘lsa <code>\"katta\"</code>, kichik bo‘lsa <code>\"kichik\"</code>, teng bo‘lsa <code>\"teng\"</code> qaytarsin.", [((5, 3), "katta"), ((2, 8), "kichik"), ((4, 4), "teng")]),
        _make_task(49, "Oxirgi raqam", "oxirgi_raqam(son)", "Musbat butun sonning oxirgi raqamini qaytarsin.", [((123,), 3), ((50,), 0)]),
    ]
)


_LESSON_ORDER = [
    0, 10, 11, 12, 4, 20, 24, 25, 14, 2,
    15, 5, 3, 17, 16, 1, 13, 6, 46, 41,
    7, 43, 45, 49, 39, 40, 44, 42, 29, 26,
    27, 8, 30, 35, 36, 28, 31, 32, 33, 37,
    34, 38, 21, 22, 23, 9, 19, 18, 47, 48,
]
_tasks_by_id = {task["id"]: task for task in TASKS}
TASKS = []
for lesson_id, task_id in enumerate(_LESSON_ORDER):
    task = _tasks_by_id[task_id].copy()
    task["id"] = lesson_id
    if lesson_id < 15:
        task["difficulty"] = "Boshlang‘ich"
    elif lesson_id < 28:
        task["difficulty"] = "Oson"
    elif lesson_id < 41:
        task["difficulty"] = "O‘rta"
    else:
        task["difficulty"] = "Murakkab"
    TASKS.append(task)
