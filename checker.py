FORBIDDEN = ("import ", "__", "open(", "exec(", "eval(", "compile(", "os.", "sys.")


def check_solution(code: str, func_name: str, tests: list) -> tuple[bool, str]:
    lowered = code.lower()
    if any(word in lowered for word in FORBIDDEN):
        return False, "Xavfsizlik cheklovi: import yoki tizim chaqiruvlari mumkin emas."

    namespace: dict = {}
    try:
        exec(code, {"__builtins__": {}}, namespace)
    except Exception as e:
        return False, f"Sintaksis/ishga tushirish xatosi: {e}"

    func = namespace.get(func_name)
    if not callable(func):
        return False, f"`{func_name}` funksiyasi topilmadi."

    for args, expected in tests:
        try:
            result = func(*args)
        except Exception as e:
            return False, f"Test xatosi {args}: {e}"

        if result != expected:
            return False, f"Test o‘tmadi: kirish {args} → kutilgan `{expected}`, sizniki `{result}`."

    return True, "Barcha testlar muvaffaqiyatli o‘tdi!"