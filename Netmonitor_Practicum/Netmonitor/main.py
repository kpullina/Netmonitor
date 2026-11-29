"""Запуск программы: python main.py."""

import argparse
from pathlib import Path

import cell_map
import gsm_si3
from core import Directory


ROOT = Path(__file__).resolve().parent

NOTE = (
    "Исторический справочник: Россия, Москва, Билайн (250/99), "
    "автор Hugh, CellTrack / afischer-online.de. "
    "Дата наблюдений неизвестна. "
    "Координаты в исходном CLF отсутствуют. "
    "Тип сети в исходных строках не указан."
)


def analyze_frame(directory, path, target=None):
    """Разобрать сообщение GSM SI3 и найти соту в локальной базе."""

    radio, mcc, mnc, area, cid = gsm_si3.read(path)
    key = radio, mcc, mnc, area, cid

    result = [
        (
            f"GSM · MCC={mcc} · MNC={mnc} · "
            f"LAC={area} · Cell ID={cid}"
        )
    ]

    rows = cell_map.matches(directory, key)
    addresses = cell_map.address_lookup()

    points = [
        (row, cell_map.position(row, addresses))
        for row in rows
    ]

    for row, position in points:
        if position:
            result.append(
                f"{position[0]:.6f}, {position[1]:.6f} · "
                f"{position[3]}"
            )

    if not any(position for _, position in points):
        result.append(
            "Координаты по полному ключу в локальных "
            "источниках отсутствуют."
        )

    if target:
        cell_map.render(
            directory,
            target,
            selected=rows,
        )

    return "\n".join(result)


def configure_styles(root, ttk):
    """Настроить розовое оформление программы."""

    root.configure(bg="#fff4f8")

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "TFrame",
        background="#fff4f8",
    )

    style.configure(
        "TLabel",
        background="#fff4f8",
        foreground="#5b2940",
        font=("Segoe UI", 10),
    )

    style.configure(
        "Title.TLabel",
        background="#fff4f8",
        foreground="#a83f6b",
        font=("Segoe UI", 22, "bold"),
    )

    style.configure(
        "Subtitle.TLabel",
        background="#fff4f8",
        foreground="#734258",
        font=("Segoe UI", 11),
    )

    style.configure(
        "Status.TLabel",
        background="#fff4f8",
        foreground="#a1486d",
        font=("Segoe UI", 9),
    )

    style.configure(
        "TButton",
        background="#e88bae",
        foreground="#ffffff",
        borderwidth=0,
        relief="flat",
        padding=(14, 8),
        font=("Segoe UI", 10, "bold"),
    )

    style.map(
        "TButton",
        background=[
            ("active", "#d96f99"),
            ("pressed", "#c95d89"),
            ("disabled", "#e7c5d2"),
        ],
        foreground=[
            ("disabled", "#fff8fb"),
        ],
    )

    style.configure(
        "TEntry",
        fieldbackground="#ffffff",
        foreground="#4f2638",
        bordercolor="#e6abc1",
        lightcolor="#e6abc1",
        darkcolor="#e6abc1",
        padding=7,
    )

    style.map(
        "TEntry",
        bordercolor=[
            ("focus", "#cf5f8c"),
        ],
        lightcolor=[
            ("focus", "#cf5f8c"),
        ],
        darkcolor=[
            ("focus", "#cf5f8c"),
        ],
    )

    style.configure(
        "Treeview",
        background="#fffafd",
        fieldbackground="#fffafd",
        foreground="#4f2638",
        rowheight=29,
        borderwidth=1,
        bordercolor="#edc3d2",
        font=("Segoe UI", 10),
    )

    style.map(
        "Treeview",
        background=[
            ("selected", "#dc789f"),
        ],
        foreground=[
            ("selected", "#ffffff"),
        ],
    )

    style.configure(
        "Treeview.Heading",
        background="#f1abc5",
        foreground="#58263b",
        relief="flat",
        padding=(7, 8),
        font=("Segoe UI", 10, "bold"),
    )

    style.map(
        "Treeview.Heading",
        background=[
            ("active", "#e994b5"),
        ],
    )

    style.configure(
        "Vertical.TScrollbar",
        background="#e9a5be",
        troughcolor="#fff4f8",
        bordercolor="#fff4f8",
        arrowcolor="#7c3955",
    )


def gui(directory):
    """Запустить графический интерфейс."""

    import tkinter as tk
    import webbrowser
    from tkinter import filedialog
    from tkinter import messagebox
    from tkinter import ttk

    root = tk.Tk()
    root.title("Netmonitor • автономный справочник сот")
    root.geometry("1180x760")
    root.minsize(850, 620)

    configure_styles(root, ttk)

    top = ttk.Frame(root, padding=18)
    top.pack(fill="x")

    ttk.Label(
        top,
        text="NETMONITOR / OFFLINE",
        style="Title.TLabel",
    ).pack(anchor="w")

    ttk.Label(
        top,
        text="MCC · MNC · LAC/TAC · Cell ID",
        style="Subtitle.TLabel",
    ).pack(anchor="w", pady=6)

    ttk.Label(
        top,
        text=(
            "Локальный справочник и декодирование сообщений GSM. "
            "Нажмите на строку, чтобы посмотреть сведения о соте."
        ),
        style="Status.TLabel",
    ).pack(anchor="w")

    controls = ttk.Frame(
        root,
        padding=(18, 0, 18, 10),
    )
    controls.pack(fill="x")

    query = tk.StringVar()
    mcc_filter = tk.StringVar()
    mnc_filter = tk.StringVar()
    status = tk.StringVar()

    page = [0]
    displayed_rows = {}

    fields = [
        (
            "Адрес или LAC / Cell ID",
            query,
            39,
        ),
        (
            "MCC",
            mcc_filter,
            7,
        ),
        (
            "MNC",
            mnc_filter,
            7,
        ),
    ]

    def submit_search(event=None):
        refresh(reset=True)

    for label, variable, width in fields:
        ttk.Label(
            controls,
            text=label,
        ).pack(
            side="left",
            padx=(0, 6),
        )

        entry = ttk.Entry(
            controls,
            textvariable=variable,
            width=width,
        )
        entry.pack(
            side="left",
            padx=(0, 12),
        )
        entry.bind(
            "<Return>",
            submit_search,
        )

    ttk.Button(
        controls,
        text="Найти",
        command=lambda: refresh(reset=True),
    ).pack(side="left")

    table_frame = ttk.Frame(
        root,
        padding=(18, 4, 18, 10),
    )
    table_frame.pack(
        fill="both",
        expand=True,
    )

    columns = (
        "mcc",
        "mnc",
        "area",
        "cid",
        "radio",
        "description",
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        selectmode="browse",
    )

    headings = [
        ("mcc", "MCC", 60),
        ("mnc", "MNC", 60),
        ("area", "LAC / TAC", 100),
        ("cid", "Cell ID", 110),
        ("radio", "Сеть", 65),
        ("description", "Описание / адрес", 550),
    ]

    for key, label, width in headings:
        tree.heading(
            key,
            text=label,
        )
        tree.column(
            key,
            width=width,
            stretch=(key == "description"),
        )

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview,
    )

    tree.configure(
        yscrollcommand=scrollbar.set,
    )

    tree.pack(
        side="left",
        fill="both",
        expand=True,
    )

    scrollbar.pack(
        side="right",
        fill="y",
    )

    detail = tk.Text(
        root,
        height=8,
        wrap="word",
        bg="#fffafd",
        fg="#55263b",
        selectbackground="#dc789f",
        selectforeground="#ffffff",
        insertbackground="#a83f6b",
        highlightthickness=1,
        highlightbackground="#edc3d2",
        highlightcolor="#cf5f8c",
        font=("Segoe UI", 10),
        relief="flat",
        padx=14,
        pady=10,
    )

    detail.pack(
        fill="x",
        padx=18,
    )

    detail.configure(
        state="disabled",
    )

    bottom = ttk.Frame(
        root,
        padding=18,
    )
    bottom.pack(fill="x")

    addresses = cell_map.address_lookup()

    def set_detail_text(text):
        detail.configure(state="normal")
        detail.delete("1.0", "end")
        detail.insert("1.0", text)
        detail.configure(state="disabled")

    def show_details(event=None):
        selection = tree.selection()

        if not selection:
            return

        row = displayed_rows[selection[0]]
        position = cell_map.position(
            row,
            addresses,
        )

        if position is None:
            coordinates = "не определены"
        else:
            coordinates = (
                f"{position[0]:.6f}, "
                f"{position[1]:.6f} · "
                f"{position[3]}"
            )

        network_name = {
            "G": "GSM",
            "W": "UMTS",
            "L": "LTE",
            "N": "5G NR",
            "?": "не указана",
        }.get(
            row["radio"],
            row["radio"],
        )

        text = (
            f"MCC={row['mcc']}    "
            f"MNC={row['mnc']}    "
            f"LAC/TAC={row['area']} "
            f"(0x{row['area']:X})    "
            f"Cell ID={row['cid']} "
            f"(0x{row['cid']:X})\n\n"
            f"Тип сети: {network_name}\n"
            f"Описание: {row['description']}\n"
            f"Координаты: {coordinates}\n\n"
            f"Источник: {row['name']}, "
            f"строка {row['line']}\n"
            f"{row['note']}\n\n"
            f"Исходная строка: {row['raw']}\n"
            f"SHA-256: {row['sha256']}"
        )

        set_detail_text(text)

    def refresh(reset=False):
        if reset:
            page[0] = 0

        tree.delete(
            *tree.get_children()
        )
        displayed_rows.clear()

        total = directory.count(
            query.get(),
            mcc_filter.get(),
            mnc_filter.get(),
        )

        offset = page[0] * 500

        rows = directory.search(
            query.get(),
            mcc_filter.get(),
            mnc_filter.get(),
            offset=offset,
        )

        for row in rows:
            key = str(row["id"])
            displayed_rows[key] = row

            network_name = {
                "G": "GSM",
                "W": "UMTS",
                "L": "LTE",
                "N": "NR",
                "?": "?",
            }.get(
                row["radio"],
                row["radio"],
            )

            tree.insert(
                "",
                "end",
                iid=key,
                values=(
                    row["mcc"],
                    row["mnc"],
                    row["area"],
                    row["cid"],
                    network_name,
                    row["description"],
                ),
            )

        status.set(
            f"Найдено: {total}  •  "
            f"Страница: {page[0] + 1}  •  "
            f"Всего в базе: {directory.count()}"
        )

        if displayed_rows:
            first_key = next(
                iter(displayed_rows)
            )
            tree.selection_set(first_key)
            tree.focus(first_key)
            tree.see(first_key)
            show_details()
        else:
            set_detail_text(
                "Подходящих записей не найдено.\n\n"
                "Измени поисковый запрос или импортируй "
                "другой справочник."
            )

    def turn_page(delta):
        total = directory.count(
            query.get(),
            mcc_filter.get(),
            mnc_filter.get(),
        )

        last_page = max(
            0,
            (total - 1) // 500,
        )

        page[0] = max(
            0,
            min(
                last_page,
                page[0] + delta,
            ),
        )

        refresh()

    def import_file():
        path = filedialog.askopenfilename(
            title="Открыть справочник сот",
            filetypes=[
                (
                    "Справочники сот",
                    "*.clf *.csv",
                ),
                (
                    "Все файлы",
                    "*",
                ),
            ],
        )

        if not path:
            return

        try:
            imported = directory.import_file(path)
            refresh(reset=True)

            if imported:
                message = (
                    f"Добавлено записей: {imported}."
                )
            else:
                message = (
                    "Этот файл уже был импортирован."
                )

            messagebox.showinfo(
                "Импорт завершён",
                message,
            )

        except (ValueError, OSError) as error:
            messagebox.showerror(
                "Импорт отменён",
                str(error),
            )

    def export_file():
        path = filedialog.asksaveasfilename(
            title="Сохранить результат",
            defaultextension=".csv",
            filetypes=[
                (
                    "CSV",
                    "*.csv",
                ),
            ],
        )

        if not path:
            return

        try:
            exported = directory.export(
                path,
                query.get(),
                mcc_filter.get(),
                mnc_filter.get(),
            )

            messagebox.showinfo(
                "Экспорт завершён",
                f"Сохранено записей: {exported}",
            )

        except OSError as error:
            messagebox.showerror(
                "Ошибка экспорта",
                str(error),
            )

    def open_map():
        try:
            cell_map.show(
                directory,
                (
                    query.get(),
                    mcc_filter.get(),
                    mnc_filter.get(),
                ),
            )

        except OSError as error:
            messagebox.showerror(
                "Ошибка карты",
                str(error),
            )

    def open_gsm_frame():
        path = filedialog.askopenfilename(
            initialdir=ROOT / "examples",
            title="Открыть сообщение GSM SI3",
            filetypes=[
                (
                    "Сообщение GSM SI3",
                    "*.si3",
                ),
                (
                    "Все файлы",
                    "*",
                ),
            ],
        )

        if not path:
            return

        try:
            target = ROOT / "frame_map.html"

            result = analyze_frame(
                directory,
                path,
                target,
            )

            messagebox.showinfo(
                "Идентификаторы из GSM SI3",
                result,
            )

            key = gsm_si3.read(path)

            if cell_map.matches(
                directory,
                key,
            ):
                webbrowser.open(
                    target.as_uri()
                )

        except (ValueError, OSError) as error:
            messagebox.showerror(
                "Ошибка сообщения GSM",
                str(error),
            )

    buttons = [
        (
            "Карта",
            open_map,
        ),
        (
            "GSM SI3",
            open_gsm_frame,
        ),
        (
            "Импорт файла",
            import_file,
        ),
        (
            "Экспорт результата",
            export_file,
        ),
        (
            "←",
            lambda: turn_page(-1),
        ),
        (
            "→",
            lambda: turn_page(1),
        ),
    ]

    for label, command in buttons:
        ttk.Button(
            bottom,
            text=label,
            command=command,
        ).pack(
            side="left",
            padx=(0, 8),
        )

    ttk.Label(
        bottom,
        textvariable=status,
        style="Status.TLabel",
    ).pack(side="right")

    tree.bind(
        "<<TreeviewSelect>>",
        show_details,
    )

    refresh()
    root.mainloop()


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Автономный справочник и анализатор "
            "идентификаторов сот"
        )
    )

    parser.add_argument(
        "--db",
        default=str(ROOT / "cells.sqlite3"),
        help="Путь к базе SQLite",
    )

    parser.add_argument(
        "--stats",
        action="store_true",
        help="Показать количество записей",
    )

    parser.add_argument(
        "--search",
        help="Найти записи по адресу, LAC/TAC или Cell ID",
    )

    parser.add_argument(
        "--import-file",
        help="Импортировать CLF или CSV",
    )

    parser.add_argument(
        "--export",
        help="Экспортировать результат поиска в CSV",
    )

    parser.add_argument(
        "--map-file",
        help="Создать автономную HTML-карту",
    )

    input_group = parser.add_mutually_exclusive_group()

    input_group.add_argument(
        "--si3",
        help="Разобрать сообщение GSM SI3",
    )

    input_group.add_argument(
        "--response-json",
        help="Разобрать сохранённый JSON-ответ",
    )

    args = parser.parse_args()

    directory = Directory(args.db)

    directory.import_file(
        ROOT / "data" / "25099.clf",
        NOTE,
    )

    directory.import_file(
        ROOT / "data" / "yartsevo.csv",
        cell_map.DOCUMENT,
    )

    if args.import_file:
        imported = directory.import_file(
            args.import_file
        )
        print(
            "Добавлено:",
            imported,
        )

    if args.si3:
        try:
            print(
                analyze_frame(
                    directory,
                    args.si3,
                    args.map_file,
                )
            )

        except (ValueError, OSError) as error:
            parser.exit(
                2,
                str(error) + "\n",
            )

    elif args.response_json:
        import response_file

        try:
            rows = response_file.read(
                args.response_json
            )

            for row in rows:
                print(
                    row["mcc"],
                    row["mnc"],
                    row["area"],
                    row["cid"],
                    row["lat"],
                    row["lon"],
                )

            print(
                "Записей:",
                len(rows),
            )

            if args.map_file:
                cell_map.render(
                    directory,
                    args.map_file,
                    selected=rows,
                )

        except (OSError, ValueError) as error:
            parser.exit(
                2,
                str(error) + "\n",
            )

    elif args.map_file:
        count = cell_map.render(
            directory,
            args.map_file,
            (
                args.search or "",
                "",
                "",
            ),
        )

        print(
            "Сот на карте:",
            count,
        )

    if args.stats:
        print(
            "Записей:",
            directory.count(),
        )

    if args.search is not None:
        rows = directory.search(
            args.search
        )

        for row in rows:
            print(
                row["mcc"],
                row["mnc"],
                row["area"],
                row["cid"],
                row["description"],
                sep=" | ",
            )

    if args.export:
        exported = directory.export(
            args.export,
            args.search or "",
        )

        print(
            "Экспортировано:",
            exported,
        )

    command_mode = any(
        (
            args.stats,
            args.search is not None,
            args.import_file,
            args.export,
            args.map_file,
            args.si3,
            args.response_json,
        )
    )

    if not command_mode:
        gui(directory)

    directory.db.close()


if __name__ == "__main__":
    main()