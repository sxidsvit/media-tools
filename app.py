import os
import re
import sys
import uuid
import json
import struct
import zlib
import threading
import urllib.request
import http.cookiejar
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# ==============================================================================
# ЦВЕТОВАЯ СХЕМА (ТЁМНЫЙ НЕОН / ИНДИГО)
# ==============================================================================
BG_MAIN = "#070913"
BG_CARD = "#0F1426"
BG_INPUT = "#0A0E1C"
BG_PILL = "#141B36"
BORDER_SUBTLE = "#1E294B"
TEXT_PRIMARY = "#F4F7FF"
TEXT_SECONDARY = "#9AA6C8"
TEXT_MUTED = "#677396"
ACCENT_PURPLE = "#6C5CE7"
ACCENT_PURPLE_HOVER = "#5A4BD6"
ACCENT_BLUE = "#3B82F6"
ACCENT_GREEN = "#10B981"

# ==============================================================================
# СЛОВАРЬ ЛОКАЛИЗАЦИИ (EN / RU)
# ==============================================================================
TRANSLATIONS = {
    "en": {
        "window_title": "QuickMark — Batch Rename & Postimages Markdown Uploader",
        "pill": "Windows 11 • Local UI • Spaces -> _ & Postimages Markdown",
        "lang_btn": "🌐 Язык: EN -> RU",
        "title": "QuickMark — File Renamer & Image Uploader",
        "subtitle": "Replace spaces with underscores in any folder and upload images to Postimages to get ready-to-use Markdown links.",
        "btn_main_rename": "Replace Spaces with _",
        "btn_main_upload": "Upload to Postimages",
        "sel_none": "Current selection: nothing selected",
        "sel_folder": "Selected folder: {folder}",
        "sel_images": "Selected images: {count}",
        "btn_pr_choose": "Select (choose folder)",
        "btn_pr_again": "Rename files again",
        "btn_pr_upload": "Select image files to upload to server",
        "btn_pu_choose": "Select (choose images)",
        "btn_pu_again": "Upload images to server again",
        "btn_pu_copy_md": "Copy Markdown again",
        "btn_pu_rename": "Rename files in folder",
        "log_header": "Execution Log & Generated Markdown Links",
        "btn_clear_log": "Clear log",
        "log_ready": "Ready to work. Choose an action above.",
        "dlg_choose_folder": "Select a folder to rename files",
        "dlg_choose_images": "Select images to upload to Postimages",
        "dlg_filter_images": "Images",
        "dlg_filter_all": "All files",
        "log_folder_cancel": "Folder selection canceled.",
        "log_images_cancel": "No image files selected.",
        "log_rename_start": "--- Renaming files in folder: {folder} ---",
        "log_rename_conflict": "[SKIP] Name conflict: {name} already exists.",
        "log_rename_ok": "[OK] '{old}'  ->  '{new}'",
        "log_rename_err": "[ERROR] '{name}': {err}",
        "summary_rename": "Renaming finished! Renamed: {renamed}, without spaces: {skipped}, errors: {errors}.",
        "summary_rename_err": "Error during renaming: {err}",
        "log_upload_start": "--- Uploading {count} file(s) to Postimages.org ---",
        "log_upload_item": "[{idx}/{total}] Uploading: {name} ...",
        "log_upload_ok": "    DONE: {link}",
        "log_upload_err": "    ERROR ({name}): {err}",
        "log_md_header": "--- Ready Markdown links (copied to clipboard) ---",
        "banner_upload_ok": "Server upload finished! Successfully uploaded: {ok} of {total}. Markdown links copied to clipboard (Ctrl+V).",
        "banner_upload_fail": "Upload finished with errors: 0 of {total} uploaded (errors: {failed}). Check the log for details.",
        "msg_clip_title": "Clipboard",
        "msg_clip_copied": "Markdown links have been copied to the clipboard again (Ctrl+V).",
        "msg_clip_empty": "No saved Markdown links available."
    },
    "ru": {
        "window_title": "QuickMark — Переименование файлов и загрузка на Postimages",
        "pill": "Windows 11 • Локальный интерфейс • Пробелы -> _ и Postimages Markdown",
        "lang_btn": "🌐 Language: RU -> EN",
        "title": "QuickMark — Переименование и загрузка изображений",
        "subtitle": "Заменяйте пробелы на нижнее подчёркивание в выбранной папке и загружайте изображения на Postimages с получением Markdown-ссылок.",
        "btn_main_rename": "Заменить пробелы на _",
        "btn_main_upload": "Загрузить на Postimages",
        "sel_none": "Текущий выбор: ничего не выбрано",
        "sel_folder": "Выбрана папка: {folder}",
        "sel_images": "Выбрано изображений: {count}",
        "btn_pr_choose": "Выбора (выбрать папку)",
        "btn_pr_again": "Снова заняться переименованием файлов",
        "btn_pr_upload": "Выбрать файлы изображения для загрузки на сервер",
        "btn_pu_choose": "Выбора (выбрать изображения)",
        "btn_pu_again": "Снова загрузить изображения на сервер",
        "btn_pu_copy_md": "Скопировать Markdown ещё раз",
        "btn_pu_rename": "Переименовать файлы в папке",
        "log_header": "Журнал выполнения и готовые Markdown-ссылки",
        "btn_clear_log": "Очистить журнал",
        "log_ready": "Готово к работе. Выберите действие сверху.",
        "dlg_choose_folder": "Выберите папку для переименования файлов",
        "dlg_choose_images": "Выберите изображения для загрузки на Postimages",
        "dlg_filter_images": "Изображения",
        "dlg_filter_all": "Все файлы",
        "log_folder_cancel": "Выбор папки отменён.",
        "log_images_cancel": "Файлы изображений не выбраны.",
        "log_rename_start": "--- Переименование файлов в папке: {folder} ---",
        "log_rename_conflict": "[ПРОПУСК] Конфликт имени: {name} уже существует.",
        "log_rename_ok": "[OK] '{old}'  ->  '{new}'",
        "log_rename_err": "[ОШИБКА] '{name}': {err}",
        "summary_rename": "Переименование закончено! Переименовано файлов: {renamed}, без пробелов: {skipped}, ошибок: {errors}.",
        "summary_rename_err": "Ошибка при переименовании: {err}",
        "log_upload_start": "--- Загрузка {count} файл(ов) на Postimages.org ---",
        "log_upload_item": "[{idx}/{total}] Загружаю: {name} ...",
        "log_upload_ok": "    ГОТОВО: {link}",
        "log_upload_err": "    ОШИБКА ({name}): {err}",
        "log_md_header": "--- Готовые Markdown-ссылки (скопированы в буфер обмена) ---",
        "banner_upload_ok": "Загрузка на сервер закончена! Успешно загружено: {ok} из {total}. Markdown-ссылки скопированы в буфер обмена (Ctrl+V).",
        "banner_upload_fail": "Загрузка завершена с ошибками: загружено 0 из {total} (ошибок: {failed}). Подробности в журнале.",
        "msg_clip_title": "Буфер обмена",
        "msg_clip_copied": "Markdown-ссылки снова скопированы в буфер обмена (Ctrl+V).",
        "msg_clip_empty": "Нет сохранённых Markdown-ссылок."
    }
}

# ==============================================================================
# ГЕНЕРАТОР ВСТРОЕННОЙ ИКОНКИ (БЕЗ СТОРОННИХ БИБЛИОТЕК)
# ==============================================================================
def generate_quickmark_ico(ico_path: str):
    """Создаёт стильную 64x64 .ico иконку QuickMark (фиолетовый квадрат со знаком M / стрелкой)."""
    size = 64
    raw_rows = []
    for y in range(size):
        row = bytearray([0])  # filter type 0
        for x in range(size):
            # Закруглённый квадрат
            dx = max(0, 6 - x, x - (size - 7))
            dy = max(0, 6 - y, y - (size - 7))
            dist = (dx * dx + dy * dy) ** 0.5
            if dist > 6.5:
                row.extend((0, 0, 0, 0))
                continue

            # Градиент от #6C5CE7 к #3B82F6
            t = (x + y) / (2.0 * size)
            r = int(108 * (1 - t) + 59 * t)
            g = int(92 * (1 - t) + 130 * t)
            b = int(231 * (1 - t) + 246 * t)
            a = 255

            # Белая буква "M" (символ Markdown) в центре
            in_left_bar = (15 <= x <= 20) and (18 <= y <= 46)
            in_right_bar = (44 <= x <= 49) and (18 <= y <= 46)
            in_left_diag = (18 <= x <= 32) and (abs((y - 18) - (x - 18) * 1.15) <= 3.2)
            in_right_diag = (32 <= x <= 46) and (abs((y - 18) - (46 - x) * 1.15) <= 3.2)

            if in_left_bar or in_right_bar or in_left_diag or in_right_diag:
                r, g, b = 248, 250, 255

            row.extend((r, g, b, a))
        raw_rows.append(bytes(row))

    raw_data = b"".join(raw_rows)
    compressed = zlib.compress(raw_data, level=9)

    def png_chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    png_bytes = b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", ihdr) + png_chunk(b"IDAT", compressed) + png_chunk(b"IEND", b"")

    # Упаковываем PNG внутрь контейнера ICO (поддерживается в Windows Vista/7/10/11)
    ico_header = struct.pack("<HHH", 0, 1, 1)
    ico_entry = struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(png_bytes), 22)
    with open(ico_path, "wb") as f:
        f.write(ico_header + ico_entry + png_bytes)


def get_resource_path(filename: str) -> str:
    """Возвращает путь к ресурсу рядом со скриптом или внутри PyInstaller _MEIPASS."""
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, filename)


# ==============================================================================
# ТРАНСЛИТЕРАЦИЯ И ЗАГРУЗКА НА POSTIMAGES
# ==============================================================================
TRANSLIT_MAP = {
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'yo',
    'ж': 'zh', 'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm',
    'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
    'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch', 'ш': 'sh', 'щ': 'shch',
    'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu', 'я': 'ya'
}


def sanitize_filename(filename: str) -> str:
    name, ext = os.path.splitext(filename)
    res = []
    for ch in name:
        low = ch.lower()
        if low in TRANSLIT_MAP:
            t = TRANSLIT_MAP[low]
            res.append(t.capitalize() if ch.isupper() else t)
        elif ch.isalnum() or ch in ['-', '_']:
            res.append(ch)
        else:
            res.append('-')
    clean_name = re.sub(r'-+', '-', "".join(res)).strip('-')
    return f"{clean_name or 'image'}{ext.lower()}"


def create_browser_opener():
    cookie_jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookie_jar))
    opener.addheaders = [
        ('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'),
        ('Accept', 'application/json, text/javascript, */*; q=0.01'),
        ('Accept-Language', 'en-US,en;q=0.9,ru;q=0.8'),
        ('Origin', 'https://postimages.org'),
        ('Referer', 'https://postimages.org/')
    ]
    return opener


def upload_to_postimages(file_path: str, opener) -> str:
    raw_filename = os.path.basename(file_path)
    safe_filename = sanitize_filename(raw_filename)

    with opener.open("https://postimages.org/", timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')

    session_match = re.search(r'"upload_session"\s*:\s*"([^"]+)"', html) or \
                    re.search(r'upload_session["\']?\s*[:=]\s*["\']([a-zA-Z0-9]+)["\']', html)
    token_match = re.search(r'"token"\s*:\s*"([^"]+)"', html) or \
                  re.search(r'token["\']?\s*[:=]\s*["\']([a-zA-Z0-9]+)["\']', html)

    upload_session = session_match.group(1) if session_match else uuid.uuid4().hex
    token = token_match.group(1) if token_match else '61aa06d6116f7331ad7b2ba9c7fb707ec9b182e8'

    boundary = f"----WebKitFormBoundary{uuid.uuid4().hex[:16]}"
    ext = os.path.splitext(safe_filename)[1].lower()
    mime_types = {
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
        '.bmp': 'image/bmp'
    }
    content_type = mime_types.get(ext, 'application/octet-stream')

    with open(file_path, 'rb') as f:
        file_data = f.read()

    fields = {
        'token': token,
        'upload_session': upload_session,
        'numfiles': '1',
        'optsize': '0',
        'expire': '0',
        'session_upload': str(int(uuid.uuid1().time))
    }

    body = bytearray()
    for key, value in fields.items():
        body.extend(f"--{boundary}\r\n".encode('utf-8'))
        body.extend(f'Content-Disposition: form-data; name="{key}"\r\n\r\n'.encode('utf-8'))
        body.extend(f"{value}\r\n".encode('utf-8'))

    body.extend(f"--{boundary}\r\n".encode('utf-8'))
    body.extend(f'Content-Disposition: form-data; name="file"; filename="{safe_filename}"\r\n'.encode('utf-8'))
    body.extend(f"Content-Type: {content_type}\r\n\r\n".encode('utf-8'))
    body.extend(file_data)
    body.extend(f"\r\n--{boundary}--\r\n".encode('utf-8'))

    req_upload = urllib.request.Request(
        "https://postimages.org/json/rr",
        data=bytes(body),
        headers={
            'Content-Type': f'multipart/form-data; boundary={boundary}',
            'X-Requested-With': 'XMLHttpRequest'
        }
    )

    with opener.open(req_upload, timeout=30) as response:
        result_json = json.loads(response.read().decode('utf-8'))

    if 'url' in result_json and result_json['url']:
        raw_url = result_json['url']
        page_url = re.sub(r'(https://postimg\.cc/[^/]+)/.*', r'\1', raw_url)

        with opener.open(page_url, timeout=15) as page_resp:
            page_html = page_resp.read().decode('utf-8', errors='ignore')

        direct_match = re.search(r'<meta property="og:image" content="([^"]+)"', page_html)
        if direct_match:
            direct_url = direct_match.group(1)
            return f"[![{safe_filename}]({direct_url})]({page_url})"
        else:
            raise Exception("Could not extract direct image URL from page.")
    else:
        raise Exception(f"Server returned an error: {result_json}")


# ==============================================================================
# ГЛАВНОЕ ПРИЛОЖЕНИЕ QUICKMARK (TKINTER)
# ==============================================================================
class QuickMarkApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.lang = "en"  # Исходный язык интерфейса: английский
        self.selected_folder: str = ""
        self.selected_images: tuple = ()
        self.selection_mode: str = "none"  # none | folder | images
        self.last_markdown: str = ""
        self.last_banner_key: str = ""
        self.last_banner_kwargs: dict = {}
        self.last_banner_mode: str = ""
        self.is_busy: bool = False

        self.root.geometry("920x710")
        self.root.minsize(800, 610)
        self.root.configure(bg=BG_MAIN)
        self._apply_window_icon()

        self._build_ui()
        self._apply_language()
        self._append_log(self.t("log_ready"))

    def t(self, key: str, **kwargs) -> str:
        template = TRANSLATIONS[self.lang].get(key, key)
        return template.format(**kwargs) if kwargs else template

    def _apply_window_icon(self):
        try:
            ico_path = get_resource_path("app_icon.ico")
            if not os.path.exists(ico_path):
                ico_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app_icon.ico")
                generate_quickmark_ico(ico_path)
            self.root.iconbitmap(ico_path)
        except Exception:
            pass

    def toggle_language(self):
        self.lang = "ru" if self.lang == "en" else "en"
        self._apply_language()

    def _apply_language(self):
        self.root.title(self.t("window_title"))
        self.pill_lbl.configure(text=self.t("pill"))
        self.btn_lang.configure(text=self.t("lang_btn"))
        self.title_lbl.configure(text=self.t("title"))
        self.subtitle_lbl.configure(text=self.t("subtitle"))

        self.btn_main_rename.configure(text=self.t("btn_main_rename"))
        self.btn_main_upload.configure(text=self.t("btn_main_upload"))

        self.btn_pr_choose.configure(text=self.t("btn_pr_choose"))
        self.btn_pr_again.configure(text=self.t("btn_pr_again"))
        self.btn_pr_upload.configure(text=self.t("btn_pr_upload"))

        self.btn_pu_choose.configure(text=self.t("btn_pu_choose"))
        self.btn_pu_again.configure(text=self.t("btn_pu_again"))
        self.btn_pu_copy_md.configure(text=self.t("btn_pu_copy_md"))
        self.btn_pu_rename.configure(text=self.t("btn_pu_rename"))

        self.log_header_lbl.configure(text=self.t("log_header"))
        self.btn_clear_log.configure(text=self.t("btn_clear_log"))

        # Обновляем строку текущего выбора
        if self.selection_mode == "folder" and self.selected_folder:
            self.selection_lbl.configure(text=self.t("sel_folder", folder=self.selected_folder))
        elif self.selection_mode == "images" and self.selected_images:
            self.selection_lbl.configure(text=self.t("sel_images", count=len(self.selected_images)))
        else:
            self.selection_lbl.configure(text=self.t("sel_none"))

        # Обновляем активный баннер завершения, если он показан
        if self.last_banner_key:
            self.status_banner_lbl.configure(text=self.t(self.last_banner_key, **self.last_banner_kwargs))

    def _make_button(self, parent, text: str, command, bg=ACCENT_PURPLE, hover_bg=ACCENT_PURPLE_HOVER, fg=TEXT_PRIMARY, padx=16, pady=9, font_size=10):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=hover_bg,
            activeforeground=fg,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            font=("Segoe UI", font_size, "bold"),
            padx=padx,
            pady=pady,
            highlightthickness=1,
            highlightbackground=BORDER_SUBTLE
        )
        btn.bind("<Enter>", lambda e: btn.configure(bg=hover_bg) if btn["state"] != "disabled" else None)
        btn.bind("<Leave>", lambda e: btn.configure(bg=bg) if btn["state"] != "disabled" else None)
        return btn

    def _build_ui(self):
        top_bar = tk.Frame(self.root, bg=BG_MAIN)
        top_bar.pack(fill=tk.X, padx=28, pady=(20, 6))

        self.pill_lbl = tk.Label(
            top_bar,
            text="",
            bg=BG_PILL,
            fg="#A5B4FC",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=4
        )
        self.pill_lbl.pack(side=tk.LEFT)

        # Кнопка переключения языка EN <-> RU в правом верхнем углу
        self.btn_lang = self._make_button(
            top_bar,
            "",
            self.toggle_language,
            bg=BG_PILL,
            hover_bg="#232E58",
            fg="#C7D2FE",
            padx=12,
            pady=4,
            font_size=9
        )
        self.btn_lang.pack(side=tk.RIGHT)

        self.title_lbl = tk.Label(
            self.root,
            text="",
            bg=BG_MAIN,
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 22, "bold")
        )
        self.title_lbl.pack(anchor=tk.W, padx=28, pady=(4, 2))

        self.subtitle_lbl = tk.Label(
            self.root,
            text="",
            bg=BG_MAIN,
            fg=TEXT_SECONDARY,
            font=("Segoe UI", 10)
        )
        self.subtitle_lbl.pack(anchor=tk.W, padx=28, pady=(0, 14))

        main_card = tk.Frame(
            self.root,
            bg=BG_CARD,
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1
        )
        main_card.pack(fill=tk.BOTH, expand=True, padx=28, pady=(0, 22))

        actions_row = tk.Frame(main_card, bg=BG_CARD)
        actions_row.pack(fill=tk.X, padx=20, pady=(18, 10))

        self.btn_main_rename = self._make_button(
            actions_row,
            "",
            self.start_rename_flow,
            bg=ACCENT_PURPLE,
            hover_bg=ACCENT_PURPLE_HOVER,
            padx=18,
            pady=11,
            font_size=10
        )
        self.btn_main_rename.pack(side=tk.LEFT, padx=(0, 12))

        self.btn_main_upload = self._make_button(
            actions_row,
            "",
            self.start_upload_flow,
            bg="#1E294B",
            hover_bg="#283763",
            padx=18,
            pady=11,
            font_size=10
        )
        self.btn_main_upload.pack(side=tk.LEFT)

        self.selection_lbl = tk.Label(
            main_card,
            text="",
            bg=BG_CARD,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9),
            anchor=tk.W
        )
        self.selection_lbl.pack(fill=tk.X, padx=20, pady=(0, 10))

        self.status_banner = tk.Frame(
            main_card,
            bg="#0D241E",
            highlightbackground=ACCENT_GREEN,
            highlightthickness=1
        )
        self.status_banner_lbl = tk.Label(
            self.status_banner,
            text="",
            bg="#0D241E",
            fg="#6EE7B7",
            font=("Segoe UI", 10, "bold"),
            anchor=tk.W,
            justify=tk.LEFT
        )
        self.status_banner_lbl.pack(fill=tk.X, padx=14, pady=(10, 6))

        # Кнопки после завершения ПЕРЕИМЕНОВАНИЯ
        self.post_rename_actions = tk.Frame(main_card, bg="#0D241E")
        self.btn_pr_choose = self._make_button(
            self.post_rename_actions,
            "",
            self.choose_folder_and_rename,
            bg="#16382F",
            hover_bg="#1E4B3F",
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pr_choose.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_pr_again = self._make_button(
            self.post_rename_actions,
            "",
            self.repeat_rename_flow,
            bg=ACCENT_PURPLE,
            hover_bg=ACCENT_PURPLE_HOVER,
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pr_again.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_pr_upload = self._make_button(
            self.post_rename_actions,
            "",
            self.start_upload_flow,
            bg="#2563EB",
            hover_bg="#1D4ED8",
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pr_upload.pack(side=tk.LEFT)

        # Кнопки после завершения ЗАГРУЗКИ НА СЕРВЕР
        self.post_upload_actions = tk.Frame(main_card, bg="#0D241E")
        self.btn_pu_choose = self._make_button(
            self.post_upload_actions,
            "",
            self.start_upload_flow,
            bg="#16382F",
            hover_bg="#1E4B3F",
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pu_choose.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_pu_again = self._make_button(
            self.post_upload_actions,
            "",
            self.repeat_upload_flow,
            bg=ACCENT_PURPLE,
            hover_bg=ACCENT_PURPLE_HOVER,
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pu_again.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_pu_copy_md = self._make_button(
            self.post_upload_actions,
            "",
            self.copy_last_markdown,
            bg="#059669",
            hover_bg="#047857",
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pu_copy_md.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_pu_rename = self._make_button(
            self.post_upload_actions,
            "",
            self.start_rename_flow,
            bg="#2563EB",
            hover_bg="#1D4ED8",
            padx=12,
            pady=7,
            font_size=9
        )
        self.btn_pu_rename.pack(side=tk.LEFT)

        log_header = tk.Frame(main_card, bg=BG_CARD)
        log_header.pack(fill=tk.X, padx=20, pady=(12, 4))

        self.log_header_lbl = tk.Label(
            log_header,
            text="",
            bg=BG_CARD,
            fg=TEXT_SECONDARY,
            font=("Segoe UI", 9, "bold")
        )
        self.log_header_lbl.pack(side=tk.LEFT)

        self.btn_clear_log = tk.Button(
            log_header,
            text="",
            command=self.clear_log,
            bg=BG_CARD,
            fg=TEXT_MUTED,
            activebackground=BG_INPUT,
            activeforeground=TEXT_PRIMARY,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 9)
        )
        self.btn_clear_log.pack(side=tk.RIGHT)

        self.log_area = scrolledtext.ScrolledText(
            main_card,
            bg=BG_INPUT,
            fg=TEXT_PRIMARY,
            insertbackground=TEXT_PRIMARY,
            selectbackground=ACCENT_PURPLE,
            font=("Consolas", 9),
            relief=tk.FLAT,
            bd=0,
            wrap=tk.WORD,
            height=15
        )
        self.log_area.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 18))
        self.log_area.configure(
            highlightbackground=BORDER_SUBTLE,
            highlightthickness=1
        )

    def _append_log(self, text: str):
        self.log_area.configure(state=tk.NORMAL)
        self.log_area.insert(tk.END, text + "\n")
        self.log_area.see(tk.END)

    def clear_log(self):
        self.log_area.delete("1.0", tk.END)

    def copy_to_clipboard(self, text: str):
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()

    def copy_last_markdown(self):
        if self.last_markdown:
            self.copy_to_clipboard(self.last_markdown)
            messagebox.showinfo(self.t("msg_clip_title"), self.t("msg_clip_copied"))
        else:
            messagebox.showwarning(self.t("msg_clip_title"), self.t("msg_clip_empty"))

    def _set_busy(self, busy: bool):
        self.is_busy = busy
        state = tk.DISABLED if busy else tk.NORMAL
        for btn in [
            self.btn_main_rename, self.btn_main_upload,
            self.btn_pr_choose, self.btn_pr_again, self.btn_pr_upload,
            self.btn_pu_choose, self.btn_pu_again, self.btn_pu_copy_md, self.btn_pu_rename
        ]:
            btn.configure(state=state)

    def _show_completion_banner(self, key: str, kwargs: dict, mode: str):
        self.last_banner_key = key
        self.last_banner_kwargs = kwargs
        self.last_banner_mode = mode

        self.status_banner_lbl.configure(text=self.t(key, **kwargs))
        self.post_rename_actions.pack_forget()
        self.post_upload_actions.pack_forget()

        if mode == "rename":
            self.post_rename_actions.pack(fill=tk.X, padx=14, pady=(0, 12))
        elif mode == "upload":
            self.post_upload_actions.pack(fill=tk.X, padx=14, pady=(0, 12))

        self.status_banner.pack(fill=tk.X, padx=20, pady=(0, 6))

    # --------------------------------------------------------------------------
    # СЦЕНАРИЙ 1: ПЕРЕИМЕНОВАНИЕ ФАЙЛОВ (ПРОБЕЛЫ -> _)
    # --------------------------------------------------------------------------
    def start_rename_flow(self):
        if self.is_busy:
            return
        folder = filedialog.askdirectory(title=self.t("dlg_choose_folder"))
        if not folder:
            self._append_log(self.t("log_folder_cancel"))
            return
        self.selected_folder = folder
        self.selection_mode = "folder"
        self.selection_lbl.configure(text=self.t("sel_folder", folder=folder), fg=TEXT_SECONDARY)
        self._run_rename_in_thread(folder)

    def choose_folder_and_rename(self):
        self.start_rename_flow()

    def repeat_rename_flow(self):
        if self.is_busy:
            return
        if self.selected_folder and os.path.isdir(self.selected_folder):
            self._run_rename_in_thread(self.selected_folder)
        else:
            self.start_rename_flow()

    def _run_rename_in_thread(self, folder: str):
        self._set_busy(True)
        self._append_log("")
        self._append_log(self.t("log_rename_start", folder=folder))
        threading.Thread(target=self._rename_worker, args=(folder,), daemon=True).start()

    def _rename_worker(self, folder: str):
        renamed_count = 0
        skipped_count = 0
        errors = 0

        try:
            entries = sorted(os.listdir(folder))
            for name in entries:
                old_path = os.path.join(folder, name)
                if not os.path.isfile(old_path):
                    continue
                if " " not in name:
                    skipped_count += 1
                    continue

                new_name = re.sub(r" +", "_", name)
                new_path = os.path.join(folder, new_name)

                if os.path.exists(new_path):
                    self.root.after(0, self._append_log, self.t("log_rename_conflict", name=new_name))
                    errors += 1
                    continue

                try:
                    os.rename(old_path, new_path)
                    renamed_count += 1
                    self.root.after(0, self._append_log, self.t("log_rename_ok", old=name, new=new_name))
                except Exception as exc:
                    errors += 1
                    self.root.after(0, self._append_log, self.t("log_rename_err", name=name, err=exc))

            kwargs = {"renamed": renamed_count, "skipped": skipped_count, "errors": errors}
            self.root.after(0, self._append_log, self.t("summary_rename", **kwargs))
            self.root.after(0, self._on_rename_finished, "summary_rename", kwargs)
        except Exception as exc:
            kwargs = {"err": exc}
            self.root.after(0, self._append_log, self.t("summary_rename_err", **kwargs))
            self.root.after(0, self._on_rename_finished, "summary_rename_err", kwargs)

    def _on_rename_finished(self, key: str, kwargs: dict):
        self._set_busy(False)
        self._show_completion_banner(key, kwargs, mode="rename")

    # --------------------------------------------------------------------------
    # СЦЕНАРИЙ 2: ЗАГРУЗКА ИЗОБРАЖЕНИЙ НА POSTIMAGES (MARKDOWN)
    # --------------------------------------------------------------------------
    def start_upload_flow(self):
        if self.is_busy:
            return
        files = filedialog.askopenfilenames(
            title=self.t("dlg_choose_images"),
            filetypes=[
                (self.t("dlg_filter_images"), "*.png *.jpg *.jpeg *.gif *.webp *.bmp"),
                (self.t("dlg_filter_all"), "*.*")
            ]
        )
        if not files:
            self._append_log(self.t("log_images_cancel"))
            return
        self.selected_images = files
        self.selection_mode = "images"
        self.selection_lbl.configure(
            text=self.t("sel_images", count=len(files)),
            fg=TEXT_SECONDARY
        )
        self._run_upload_in_thread(files)

    def repeat_upload_flow(self):
        if self.is_busy:
            return
        valid_files = tuple(f for f in self.selected_images if os.path.isfile(f))
        if valid_files:
            self._run_upload_in_thread(valid_files)
        else:
            self.start_upload_flow()

    def _run_upload_in_thread(self, files: tuple):
        self._set_busy(True)
        self._append_log("")
        self._append_log(self.t("log_upload_start", count=len(files)))
        threading.Thread(target=self._upload_worker, args=(files,), daemon=True).start()

    def _upload_worker(self, files: tuple):
        opener = create_browser_opener()
        markdown_links = []
        failed = 0

        for idx, file_path in enumerate(files, start=1):
            fname = os.path.basename(file_path)
            self.root.after(0, self._append_log, self.t("log_upload_item", idx=idx, total=len(files), name=fname))
            try:
                md_link = upload_to_postimages(file_path, opener)
                markdown_links.append(md_link)
                self.root.after(0, self._append_log, self.t("log_upload_ok", link=md_link))
            except Exception as exc:
                failed += 1
                self.root.after(0, self._append_log, self.t("log_upload_err", name=fname, err=exc))

        if markdown_links:
            final_md = "\n".join(markdown_links)
            self.last_markdown = final_md
            self.root.after(0, self.copy_to_clipboard, final_md)
            self.root.after(0, self._append_log, "")
            self.root.after(0, self._append_log, self.t("log_md_header"))
            self.root.after(0, self._append_log, final_md)
            banner_key = "banner_upload_ok"
            banner_kwargs = {"ok": len(markdown_links), "total": len(files)}
        else:
            banner_key = "banner_upload_fail"
            banner_kwargs = {"total": len(files), "failed": failed}

        self.root.after(0, self._on_upload_finished, banner_key, banner_kwargs)

    def _on_upload_finished(self, banner_key: str, banner_kwargs: dict):
        self._set_busy(False)
        self._show_completion_banner(banner_key, banner_kwargs, mode="upload")


def main():
    root = tk.Tk()
    app = QuickMarkApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()