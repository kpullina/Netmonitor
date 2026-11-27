
import customtkinter as ctk
from tkinter import messagebox
from threading import Thread
from queue import Queue, Empty
import os
import re
import shutil
import subprocess

from models import CellData
from database import init_db, get_history
from api import search_cell
from map_view import MapView
from adb_utils import parse_adb_cell_info




# Цветовая палитра

BG = "#F7F0F3"
WHITE = "#FFFFFF"
PINK = "#962956"
HOVER = "#762043"
LIGHT_PINK = "#EAD8E3"
INPUT_BG = "#FAF5F8"
BORDER = "#E8D6E0"
TEXT = "#492237"
MUTED = "#916C80"
SUCCESS = "#43856A"
ERROR = "#B83B58"

ctk.set_appearance_mode("light")


class NetmonitorApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Netmonitor | Cellular Intelligence")
        self.geometry("1250x850")
        self.minsize(950, 650)
        self.configure(fg_color=BG)

        self.entries = {}
        self.result_labels = {}
        self.search_queue = Queue()
        self.adb_queue = Queue()

        init_db()

        self.create_header()
        self.create_footer()
        self.create_content()

        self.after(100, self.check_queue)

    # Верхняя панель

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.pack(
            fill="x",
            padx=30,
            pady=(22, 15)
        )

        logo = ctk.CTkLabel(
            header,
            text="N.",
            font=("Georgia", 32, "bold"),
            fg_color=PINK,
            text_color=WHITE,
            corner_radius=17,
            width=65,
            height=65
        )
        logo.pack(side="left", padx=(0, 18))

        title_frame = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        title_frame.pack(side="left")

        ctk.CTkLabel(
            title_frame,
            text="netmonitor.",
            font=("Georgia", 36, "bold"),
            text_color=TEXT
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="C E L L U L A R  I N T E L L I G E N C E",
            font=("Segoe UI", 11),
            text_color=MUTED
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="  VERSION 1.0  ",
            font=("Segoe UI", 11, "bold"),
            fg_color=LIGHT_PINK,
            text_color=PINK,
            corner_radius=10,
            height=32
        ).pack(side="right")

        ctk.CTkFrame(
            self,
            height=1,
            fg_color=BORDER
        ).pack(fill="x", padx=30)

    # Основная часть

    def create_content(self):

        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        content.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        content.grid_columnconfigure(0, weight=0)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)

        self.create_left_panel(content)
        self.create_right_panel(content)

    # Левая панель

    def create_left_panel(self, parent):

        left = ctk.CTkScrollableFrame(
            parent,
            width=300,
            fg_color=WHITE,
            corner_radius=22,
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=PINK
        )
        left.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 18)
        )

        ctk.CTkLabel(
            left,
            text="01 / SEARCH",
            font=("Segoe UI", 11, "bold"),
            text_color=PINK
        ).pack(
            anchor="w",
            padx=20,
            pady=(18, 0)
        )

        ctk.CTkLabel(
            left,
            text="Параметры сети",
            font=("Georgia", 23, "bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=20)

        ctk.CTkLabel(
            left,
            text="Введите идентификаторы соты",
            font=("Segoe UI", 12),
            text_color=MUTED
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        self.separator(left)

        ctk.CTkLabel(
            left,
            text="Тип мобильной сети",
            font=("Segoe UI", 12, "bold"),
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=20,
            pady=(12, 4)
        )

        self.radio_type = ctk.CTkOptionMenu(
            left,
            values=[
                "GSM",
                "UMTS",
                "LTE",
                "NR",
                "CDMA"
            ],
            height=40,
            corner_radius=10,
            fg_color=LIGHT_PINK,
            button_color=LIGHT_PINK,
            button_hover_color=BORDER,
            text_color=TEXT,
            dropdown_fg_color=WHITE,
            dropdown_hover_color=INPUT_BG,
            dropdown_text_color=TEXT,
            font=("Segoe UI", 13)
        )

        self.radio_type.set("LTE")

        self.radio_type.pack(
            fill="x",
            padx=20,
            pady=(0, 8)
        )

        self.create_field(
            left,
            "mcc",
            "MCC",
            "Код страны, например 250"
        )

        self.create_field(
            left,
            "mnc",
            "MNC",
            "Код оператора, например 01"
        )

        self.create_field(
            left,
            "lac",
            "LAC / TAC",
            "Код зоны"
        )

        self.create_field(
            left,
            "cid",
            "CID",
            "Идентификатор соты"
        )

        self.adb_button = ctk.CTkButton(
            left,
            text="Считать данные с телефона  ↓",
            height=40,
            corner_radius=11,
            fg_color=LIGHT_PINK,
            hover_color=BORDER,
            text_color=PINK,
            font=("Segoe UI", 12, "bold"),
            command=self.start_adb_import
        )
        self.adb_button.pack(
            fill="x",
            padx=20,
            pady=(12, 2)
        )

        self.search_button = ctk.CTkButton(
            left,
            text="Найти ячейку  →",
            height=45,
            corner_radius=12,
            fg_color=PINK,
            hover_color=HOVER,
            font=("Segoe UI", 14, "bold"),
            command=self.start_search
        )

        self.search_button.pack(
            fill="x",
            padx=20,
            pady=(14, 7)
        )

        self.clear_button = ctk.CTkButton(
            left,
            text="Сбросить параметры",
            height=36,
            corner_radius=10,
            fg_color="transparent",
            hover_color=INPUT_BG,
            text_color=PINK,
            font=("Segoe UI", 12),
            command=self.clear_fields
        )

        self.clear_button.pack(
            fill="x",
            padx=20,
            pady=(0, 16)
        )

    # Создание полей ввода

    def create_field(
        self,
        parent,
        name,
        label,
        placeholder,
        secret=False
    ):

        ctk.CTkLabel(
            parent,
            text=label,
            text_color=TEXT,
            font=("Segoe UI", 12, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(7, 3)
        )

        entry = ctk.CTkEntry(
            parent,
            placeholder_text=placeholder,
            height=39,
            corner_radius=10,
            fg_color=INPUT_BG,
            border_color=BORDER,
            border_width=1,
            text_color=TEXT,
            placeholder_text_color=MUTED,
            font=("Segoe UI", 13),
            show="*" if secret else ""
        )

        entry.pack(
            fill="x",
            padx=20,
            pady=(0, 3)
        )

        self.entries[name] = entry

    # Правая панель

    def create_right_panel(self, parent):

        right = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )
        right.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        right.grid_columnconfigure(0, weight=1)
        right.grid_rowconfigure(0, weight=1)

        map_card = ctk.CTkFrame(
            right,
            fg_color=WHITE,
            corner_radius=22
        )

        map_card.grid(
            row=0,
            column=0,
            sticky="nsew",
            pady=(0, 15)
        )

        map_header = ctk.CTkFrame(
            map_card,
            fg_color="transparent"
        )

        map_header.pack(
            fill="x",
            padx=20,
            pady=(12, 10)
        )

        ctk.CTkLabel(
            map_header,
            text="02 / LOCATION",
            text_color=PINK,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            map_header,
            text="Геолокация",
            font=("Georgia", 24, "bold"),
            text_color=TEXT
        ).pack(anchor="w")

        map_container = ctk.CTkFrame(
            map_card,
            fg_color=BG,
            corner_radius=16
        )

        map_container.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=(0, 12)
        )

        self.map_view = MapView(map_container)

        # Карточка результатов

        results = ctk.CTkFrame(
            right,
            fg_color=WHITE,
            corner_radius=22
        )

        results.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 15)
        )

        ctk.CTkLabel(
            results,
            text="03 / RESULTS",
            text_color=PINK,
            font=("Segoe UI", 11, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(12, 0)
        )

        ctk.CTkLabel(
            results,
            text="Результаты поиска",
            font=("Georgia", 23, "bold"),
            text_color=TEXT
        ).pack(anchor="w", padx=20)

        grid = ctk.CTkFrame(
            results,
            fg_color="transparent"
        )

        grid.pack(
            fill="x",
            padx=15,
            pady=8
        )

        grid.grid_columnconfigure(0, weight=1)
        grid.grid_columnconfigure(1, weight=1)

        self.create_result_card(
            grid, "latitude", "Широта", 0, 0
        )

        self.create_result_card(
            grid, "longitude", "Долгота", 0, 1
        )

        self.create_result_card(
            grid, "accuracy", "Оценка радиуса", 1, 0
        )

        self.create_result_card(
            grid, "source", "Источник данных", 1, 1
        )

        ctk.CTkLabel(
            results,
            text="Координаты имеют оценочный характер",
            font=("Segoe UI", 11),
            text_color=MUTED
        ).pack(pady=(0, 10))

        # История поиска

        history_button = ctk.CTkButton(
            right,
            text="История поиска     →",
            fg_color=LIGHT_PINK,
            hover_color=BORDER,
            text_color=PINK,
            corner_radius=12,
            height=43,
            font=("Segoe UI", 14, "bold"),
            command=self.show_history
        )

        history_button.grid(
            row=2,
            column=0,
            sticky="ew"
        )

    # Карточки результатов

    def create_result_card(
        self,
        parent,
        name,
        title,
        row,
        column
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color=INPUT_BG,
            corner_radius=12
        )

        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=5,
            pady=4
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 11),
            text_color=MUTED
        ).pack(
            anchor="w",
            padx=15,
            pady=(7, 0)
        )

        value = ctk.CTkLabel(
            card,
            text="—",
            font=("Segoe UI", 18, "bold"),
            text_color=TEXT
        )

        value.pack(
            anchor="w",
            padx=15,
            pady=(0, 7)
        )

        self.result_labels[name] = value

    # Нижняя панель

    def create_footer(self):

        footer = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        footer.pack(
            side="bottom",
            fill="x",
            padx=30,
            pady=(0, 12)
        )

        ctk.CTkLabel(
            footer,
            text="PYTHON  /  SQLITE  /  OPENSTREETMAP",
            font=("Segoe UI", 10),
            text_color=MUTED
        ).pack(side="left")

        self.status = ctk.CTkLabel(
            footer,
            text="●  Готово к поиску",
            font=("Segoe UI", 12, "bold"),
            text_color=PINK
        )

        self.status.pack(side="right")

    # Разделительная линия

    def separator(self, parent):

        ctk.CTkFrame(
            parent,
            height=1,
            fg_color=BORDER
        ).pack(
            fill="x",
            padx=20,
            pady=10
        )

    # Запуск поиска

    def start_search(self):

        try:
            cell = CellData(
                radio_type=self.radio_type.get(),
                mcc=int(self.entries["mcc"].get()),
                mnc=int(self.entries["mnc"].get()),
                lac=int(self.entries["lac"].get()),
                cid=int(self.entries["cid"].get())
            )

            if not cell.is_valid():
                raise ValueError



        except ValueError:

            # Очищаем предыдущие результаты

            for label in self.result_labels.values():
                label.configure(text="—")

            # Убираем старый маркер с карты

            self.map_view.clear()

            # Обновляем статус

            self.status.configure(

                text="● Некорректные данные",

                text_color=ERROR

            )

            messagebox.showerror(

                "Некорректные данные",

                "Проверьте правильность идентификаторов соты."

            )
            return



        self.search_button.configure(
            state="disabled",
            text="Выполняется поиск..."
        )

        self.clear_button.configure(state="disabled")

        for label in self.result_labels.values():
            label.configure(text="—")

        self.map_view.clear()

        self.status.configure(
            text="●  Поиск координат",
            text_color=PINK
        )

        Thread(
            target=self.search_worker,
            args=(cell,),
            daemon=True
        ).start()

    def search_worker(self, cell):

        try:
            location, source = search_cell(cell)

            self.search_queue.put(
                ("success", cell, location, source)
            )

        except Exception as error:

            self.search_queue.put(
                ("error", str(error))
            )

    def check_queue(self):

        try:
            result = self.search_queue.get_nowait()

            if result[0] == "success":
                self.show_result(
                    result[1],
                    result[2],
                    result[3]
                )
            else:
                self.show_error(result[1])

        except Empty:
            pass

        try:
            adb_result = self.adb_queue.get_nowait()
            if adb_result[0] == "success":
                self.apply_adb_data(adb_result[1])
            else:
                self.show_adb_error(adb_result[1])
        except Empty:
            pass

        finally:
            self.after(100, self.check_queue)

    # Получение параметров сети с Android через ADB

    def resolve_adb_path(self):
        # Ищем ADB рядом с проектом, на рабочем столе и в PATH Windows.
        project_dir = os.path.dirname(os.path.abspath(__file__))
        home = os.path.expanduser("~")

        candidates = [
            os.path.join(project_dir, "platform-tools", "adb.exe"),
            os.path.join(
                project_dir, "platform-tools-latest-windows",
                "platform-tools", "adb.exe"
            ),
            os.path.join(
                home, "OneDrive", "Desktop",
                "platform-tools-latest-windows", "platform-tools", "adb.exe"
            ),
            os.path.join(
                home, "Desktop",
                "platform-tools-latest-windows", "platform-tools", "adb.exe"
            ),
        ]

        for candidate in candidates:
            if os.path.isfile(candidate):
                return candidate

        return shutil.which("adb")

    def start_adb_import(self):
        self.adb_button.configure(
            state="disabled",
            text="Считываем экран телефона..."
        )
        self.status.configure(
            text="●  Подключение к HONOR через ADB",
            text_color=PINK
        )

        Thread(
            target=self.adb_worker,
            daemon=True
        ).start()

    def adb_worker(self):
        try:
            adb_path = self.resolve_adb_path()
            if not adb_path:
                raise ValueError(
                    "Не найден adb.exe. Проверьте папку platform-tools "
                    "или добавьте ADB в PATH Windows."
                )

            devices = subprocess.run(
                [adb_path, "devices"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=15
            )

            if devices.returncode != 0:
                details = (devices.stderr or devices.stdout).strip()[:300]
                raise ValueError(
                    "Не удалось запустить ADB. " + details
                )

            device_lines = [
                line.strip()
                for line in devices.stdout.splitlines()[1:]
                if line.strip()
            ]

            if any(line.endswith("unauthorized") for line in device_lines):
                raise ValueError(
                    "Телефон найден, но не разрешил отладку. "
                    "Разблокируйте HONOR и подтвердите запрос «Разрешить отладку по USB»."
                )

            if not any(re.search(r"\sdevice$", line) for line in device_lines):
                raise ValueError(
                    "Телефон не найден. Проверьте USB-кабель, включённую "
                    "отладку по USB и команду .\\adb devices."
                )

            # Сначала пробуем прочитать открытый экран NetMonster.
            # Это позволяет получить TAC/CID, которые HONOR может скрывать
            # в системном dumpsys telephony.registry.
            ui_dump = subprocess.run(
                [adb_path, "shell", "uiautomator", "dump", "--compressed", "/sdcard/netmonitor_ui.xml"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=25
            )
            if ui_dump.returncode != 0:
                ui_dump = subprocess.run(
                    [adb_path, "shell", "uiautomator", "dump", "/sdcard/netmonitor_ui.xml"],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=25
                )

            ui_xml = ""
            if ui_dump.returncode == 0:
                xml_result = subprocess.run(
                    [adb_path, "shell", "cat", "/sdcard/netmonitor_ui.xml"],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=15
                )
                ui_xml = xml_result.stdout if xml_result.returncode == 0 else ""
                subprocess.run(
                    [adb_path, "shell", "rm", "-f", "/sdcard/netmonitor_ui.xml"],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=10
                )

            ui_error = None
            if ui_xml:
                try:
                    from adb_utils import parse_netmonster_ui
                    cell_values = parse_netmonster_ui(ui_xml)
                    # Если экран NetMonster прочитан, используем только одну
                    # целостную карточку. Не смешиваем её с другой сотой из dumpsys.
                    self.adb_queue.put(("success", cell_values))
                    return
                except ValueError as error:
                    ui_error = str(error)
                    raise ValueError(ui_error)

            # Резервный вариант — системная информация Android используется
            # только если UIAutomator вообще не смог получить XML экрана.
            dump = subprocess.run(
                [adb_path, "shell", "dumpsys", "telephony.registry"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=25
            )

            system_values = None
            if dump.returncode == 0:
                try:
                    system_values = parse_adb_cell_info(dump.stdout)
                except ValueError:
                    system_values = None

            if system_values:
                self.adb_queue.put(("success", system_values))
                return

            raise ValueError(
                "Не удалось автоматически прочитать параметры соты.\n\n"
                "Откройте на HONOR приложение NetMonster → вкладка «Онлайн» "
                "и оставьте на экране карточку сети с MCC/MNC, TAC/LAC и CI/CID. "
                "Затем нажмите эту кнопку ещё раз.\n\n"
                "Если экран NetMonster уже открыт, пришлите скриншот его страницы «Онлайн»."
                + ("\n\n" + ui_error if ui_error else "")
            )

        except subprocess.TimeoutExpired:
            self.adb_queue.put((
                "error",
                "Телефон не ответил вовремя. Переподключите USB и повторите попытку."
            ))
        except Exception as error:
            self.adb_queue.put(("error", str(error)))

    def apply_adb_data(self, values):
        self.radio_type.set(values["radio_type"])

        field_names = {
            "mcc": "MCC",
            "mnc": "MNC",
            "lac": "LAC/TAC",
            "cid": "CID",
        }

        missing = []

        for key, label in field_names.items():
            entry = self.entries[key]
            entry.delete(0, "end")

            value = values.get(key)
            if value is None:
                missing.append(label)
            else:
                entry.insert(0, str(value))

        self.adb_button.configure(
            state="normal",
            text="Считать данные с телефона  ↓"
        )

        if missing:
            self.status.configure(
                text="●  Данные получены частично",
                text_color=PINK
            )
            messagebox.showwarning(
                "Данные получены частично",
                "HONOR передал не все параметры.\n\n"
                "Не найдены: " + ", ".join(missing) + ".\n\n"
                "Доступность идентификаторов зависит от версии Android "
                "и разрешений системы. Недостающие значения можно ввести вручную."
            )
        else:
            self.status.configure(
                text="●  Параметры получены с телефона",
                text_color=SUCCESS
            )
            messagebox.showinfo(
                "Готово",
                "Параметры сотовой ячейки получены с HONOR.\n"
                "Теперь нажмите «Найти ячейку», чтобы определить координаты."
            )

    def show_adb_error(self, message):
        self.adb_button.configure(
            state="normal",
            text="Считать данные с телефона  ↓"
        )
        self.status.configure(
            text="●  Не удалось получить данные с телефона",
            text_color=ERROR
        )
        messagebox.showwarning("Подключение к HONOR", message)

    # Отображение результата

    def show_result(self, cell, location, source):

        self.result_labels["latitude"].configure(
            text=f"{location.latitude:.6f}°"
        )

        self.result_labels["longitude"].configure(
            text=f"{location.longitude:.6f}°"
        )

        self.result_labels["accuracy"].configure(
            text=(
                f"{location.accuracy} м"
                if location.accuracy > 0
                else "Нет данных"
            )
        )

        self.result_labels["source"].configure(
            text=source,
            font=("Segoe UI", 14, "bold")
        )

        try:
            self.map_view.show_cell(cell, location)

            self.status.configure(
                text="●  Ячейка найдена",
                text_color=SUCCESS
            )

        except Exception as error:

            self.status.configure(
                text="●  Ошибка отображения карты",
                text_color=ERROR
            )

            messagebox.showwarning(
                "Карта",
                str(error)
            )

        finally:
            self.reset_buttons()

    # Обработка ошибок

    def show_error(self, message):

        self.status.configure(
            text="●  Ошибка поиска",
            text_color=ERROR
        )

        self.reset_buttons()

        messagebox.showerror(
            "Ошибка поиска",
            message
        )

    def reset_buttons(self):

        self.search_button.configure(
            state="normal",
            text="Найти ячейку  →"
        )

        self.clear_button.configure(state="normal")

    # Очистка полей

    def clear_fields(self):

        for entry in self.entries.values():
            entry.delete(0, "end")

        for label in self.result_labels.values():
            label.configure(text="—")

        self.map_view.clear()

        self.status.configure(
            text="●  Готово к поиску",
            text_color=PINK
        )

    # Окно истории

    def show_history(self):

        window = ctk.CTkToplevel(self)

        window.title("Netmonitor | История")
        window.geometry("800x550")
        window.configure(fg_color=BG)
        window.transient(self)

        ctk.CTkLabel(
            window,
            text="SEARCH ARCHIVE",
            font=("Segoe UI", 11, "bold"),
            text_color=PINK
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 0)
        )

        ctk.CTkLabel(
            window,
            text="История поиска",
            font=("Georgia", 30, "bold"),
            text_color=TEXT
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 15)
        )

        history = get_history()

        ctk.CTkLabel(
            window,
            text=f"Сохранено ячеек: {len(history)}",
            font=("Segoe UI", 13),
            text_color=MUTED
        ).pack(anchor="w", padx=25)

        scroll = ctk.CTkScrollableFrame(
            window,
            fg_color="transparent",
            scrollbar_button_color=BORDER,
            scrollbar_button_hover_color=PINK
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        if not history:

            ctk.CTkLabel(
                scroll,
                text="История пока пуста",
                font=("Georgia", 20),
                text_color=MUTED
            ).pack(pady=40)

        for record in history:

            (
                record_id,
                radio,
                mcc,
                mnc,
                lac,
                cid,
                latitude,
                longitude,
                accuracy,
                timestamp
            ) = record

            card = ctk.CTkFrame(
                scroll,
                fg_color=WHITE,
                corner_radius=16
            )

            card.pack(
                fill="x",
                pady=6
            )

            ctk.CTkLabel(
                card,
                text=f"{radio}  /  CID {cid}",
                font=("Georgia", 19, "bold"),
                text_color=PINK
            ).pack(
                anchor="w",
                padx=18,
                pady=(12, 3)
            )

            details = (
                f"MCC: {mcc}   |   MNC: {mnc}"
                f"   |   LAC/TAC: {lac}\n"
                f"Широта: {latitude:.6f}°"
                f"   |   Долгота: {longitude:.6f}°\n"
                f"Радиус: {accuracy} м"
                f"   |   {timestamp} UTC"
            )

            ctk.CTkLabel(
                card,
                text=details,
                font=("Segoe UI", 13),
                text_color=TEXT,
                justify="left"
            ).pack(
                anchor="w",
                padx=18,
                pady=(0, 12)
            )


if __name__ == "__main__":
    app = NetmonitorApp()
    app.mainloop()
