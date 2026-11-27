import re


def _extract_braced_block(text, opening_brace):
    """Возвращает содержимое блока в фигурных скобках и позицию после него."""
    depth = 0
    for index in range(opening_brace, len(text)):
        char = text[index]
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[opening_brace + 1:index], index + 1
    return text[opening_brace + 1:], len(text)


def _read_number(block, names):
    for name in names:
        match = re.search(
            rf"\b{re.escape(name)}\s*=\s*(-?\d+)\b",
            block,
            re.IGNORECASE
        )
        if match:
            value = int(match.group(1))
            if value not in (-1, 2147483646, 2147483647):
                return value
    return None


def parse_adb_cell_info(output):
    """
    Извлекает параметры текущей зарегистрированной ячейки из
    dumpsys telephony.registry.

    Android/HONOR может скрывать TAC и CID. В таком случае функция
    возвращает None для отсутствующих полей, не подставляя PCI/ARFCN
    или значения соседних ячеек вместо идентификаторов.
    """
    identity_pattern = re.compile(
        r"\bCellIdentity(Gsm|Wcdma|Lte|Nr)\s*:?\s*\{",
        re.IGNORECASE
    )
    cell_info_pattern = re.compile(
        r"\bCellInfo(Gsm|Wcdma|Lte|Nr)\s*:\s*\{",
        re.IGNORECASE
    )

    radio_names = {
        "gsm": "GSM",
        "wcdma": "UMTS",
        "lte": "LTE",
        "nr": "NR",
    }

    candidates = []

    for identity_match in identity_pattern.finditer(output):
        opening = output.find("{", identity_match.start())
        identity_block, _ = _extract_braced_block(output, opening)
        radio_key = identity_match.group(1).lower()

        parent_block = None
        parent_matches = list(
            cell_info_pattern.finditer(output, 0, identity_match.start())
        )
        for parent_match in reversed(parent_matches):
            parent_opening = output.find("{", parent_match.start())
            possible_parent, parent_end = _extract_braced_block(
                output, parent_opening
            )
            if parent_end > identity_match.start():
                parent_block = possible_parent
                break

        registered = None
        if parent_block is not None:
            registration_match = re.search(
                r"\bmRegistered\s*=\s*(YES|NO)\b",
                parent_block,
                re.IGNORECASE
            )
            if registration_match:
                registered = registration_match.group(1).upper() == "YES"

        values = {
            "mcc": _read_number(identity_block, ("mMcc", "mcc")),
            "mnc": _read_number(identity_block, ("mMnc", "mnc")),
            "lac": _read_number(
                identity_block, ("mTac", "mLac", "tac", "lac")
            ),
            "cid": _read_number(
                identity_block,
                ("mNci", "mCi", "mCid", "nci", "ci", "cid")
            ),
            "radio_type": radio_names[radio_key],
        }

        available_count = sum(
            values[field] is not None
            for field in ("mcc", "mnc", "lac", "cid")
        )
        registration_priority = (
            2 if registered is True
            else 0 if registered is False
            else 1
        )
        candidates.append(
            (registration_priority, available_count, values)
        )

    if not candidates:
        raise ValueError(
            "Android не передал блок CellIdentity. "
            "Проверьте подключение телефона и повторите попытку."
        )

    best_priority = max(item[0] for item in candidates)
    if best_priority == 0:
        raise ValueError(
            "Android показал только незарегистрированные соседние ячейки. "
            "Не удалось определить текущую обслуживающую соту."
        )

    selected = max(
        (item for item in candidates if item[0] == best_priority),
        key=lambda item: item[1]
    )[2]

    if selected["mcc"] is None and selected["mnc"] is None:
        raise ValueError(
            "Android обнаружил тип сети, но не передал MCC и MNC."
        )

    return selected



def _xml_text_lines(xml_text):
    """Читает текстовые элементы экрана в порядке сверху вниз."""
    import xml.etree.ElementTree as ET

    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as error:
        raise ValueError(
            "Не удалось прочитать экран телефона через UIAutomator. "
            "Откройте NetMonster на телефоне и повторите попытку."
        ) from error

    items = []
    order = 0
    for node in root.iter('node'):
        values = (
            node.attrib.get('text') or '',
            node.attrib.get('content-desc') or '',
        )
        bounds = node.attrib.get('bounds', '')
        match = re.match(r"\[\s*(\d+)\s*,\s*(\d+)\s*\]", bounds)
        x = int(match.group(1)) if match else 0
        y = int(match.group(2)) if match else order
        for value in values:
            value = re.sub(r'\s+', ' ', value).strip()
            if value:
                items.append((y, x, order, value))
                order += 1

    # Сортировка по координатам важна: UIAutomator иногда отдаёт узлы
    # не в визуальном порядке, из-за чего MCC/MNC соседнего оператора
    # могли попадать в карточку текущей соты.
    items.sort(key=lambda item: (item[0], item[1], item[2]))
    lines = []
    last = None
    for _, _, _, value in items:
        if value != last:
            lines.append(value)
            last = value

    if not lines:
        raise ValueError(
            "На экране телефона не найден читаемый текст. "
            "Откройте NetMonster → Онлайн и оставьте видимыми параметры соты."
        )
    return lines


def _radio_from_line(line):
    """Определяет технологию по строке заголовка карточки сети."""
    if re.search(r'\b(?:LTE(?:-A)?|LTE-A)\b', line, re.IGNORECASE):
        return 'LTE', 4
    if re.search(r'\b(?:NR|5G)\b', line, re.IGNORECASE):
        return 'NR', 5
    if re.search(r'\b(?:HSPA|WCDMA|UMTS)\b', line, re.IGNORECASE):
        return 'UMTS', 3
    if re.search(r'\bGSM\b', line, re.IGNORECASE):
        return 'GSM', 2
    return None


def _find_radio_markers(lines):
    """Находит по одному технологическому заголовку на карточку."""
    markers = []
    for index, line in enumerate(lines):
        radio = _radio_from_line(line)
        if radio:
            markers.append((index, radio[0], radio[1]))

    # На некоторых версиях NetMonster название технологии и поколение
    # сети выводятся отдельными элементами. Добавляем поколение только
    # если подробного названия технологии в XML нет вообще.
    if not markers:
        generic = (
            (r'\b5G\b', 'NR', 5),
            (r'\b4G\b', 'LTE', 4),
            (r'\b3G\b', 'UMTS', 3),
            (r'\b2G\b', 'GSM', 2),
        )
        for index, line in enumerate(lines):
            for pattern, radio, priority in generic:
                if re.search(pattern, line, re.IGNORECASE):
                    markers.append((index, radio, priority))
                    break

    return markers


def _numeric_pair_in_header(lines):
    """Берёт последнюю пару MCC/MNC из заголовка одной карточки."""
    pairs = []
    for index, line in enumerate(lines):
        match = re.fullmatch(r'\s*(\d{3})\s+(\d{1,3})\s*', line)
        if match:
            pairs.append((int(match.group(1)), int(match.group(2))))

    if pairs:
        return pairs[-1]

    # В некоторых сборках MCC и MNC отображаются отдельными полями.
    def value_after(label):
        pattern = re.compile(rf'^\s*{label}\s*[:=]?\s*(\d+)\s*$', re.IGNORECASE)
        for idx, line in enumerate(lines):
            match = pattern.match(line)
            if match:
                return int(match.group(1))
            if re.fullmatch(rf'\s*{label}\s*[:=]?\s*', line, re.IGNORECASE):
                for following in lines[idx + 1:idx + 3]:
                    number = re.fullmatch(r'\s*(\d+)\s*', following)
                    if number:
                        return int(number.group(1))
        return None

    return value_after('MCC'), value_after('MNC')


def _value_after_label(lines, labels):
    """Читает строгое поле вида LABEL 123 или LABEL / следующая строка 123."""
    label_pattern = '|'.join(re.escape(label) for label in labels)
    inline = re.compile(
        rf'^\s*(?:{label_pattern})\s*[:=]?\s*(\d+)\s*$',
        re.IGNORECASE
    )
    standalone = re.compile(rf'^\s*(?:{label_pattern})\s*[:=]?\s*$', re.IGNORECASE)

    for index, line in enumerate(lines):
        # Не считаем часть составной подписи eNb:CID самостоятельным CID.
        if re.search(r'\beNB\s*:\s*CID\b', line, re.IGNORECASE):
            continue
        match = inline.match(line)
        if match:
            return int(match.group(1))
        if standalone.match(line):
            for following in lines[index + 1:index + 4]:
                number = re.fullmatch(r'\s*(\d+)\s*', following)
                if number:
                    return int(number.group(1))
                # Не перескакиваем через следующее поле/подпись.
                if re.search(r'[A-Za-zА-Яа-я]', following):
                    break
    return None


def _parse_one_netmonster_card(header_lines, data_lines, radio_type, priority):
    mcc, mnc = _numeric_pair_in_header(header_lines)
    lac = _value_after_label(data_lines, ('TAC', 'LAC'))

    # Сначала ищем полный CI/CID. Не принимаем первый компонент eNb:CID
    # за полный идентификатор соты.
    cid = _value_after_label(data_lines, ('CI', 'CID', 'NCI'))
    if cid is None and radio_type == 'LTE':
        for line in data_lines:
            match = re.search(
                r'\beNB\s*:\s*CID\s*[:=]?\s*(\d+)\s*[:/]\s*(\d+)\b',
                line,
                re.IGNORECASE
            )
            if match:
                enb_id = int(match.group(1))
                local_cell_id = int(match.group(2))
                if 0 <= local_cell_id <= 255:
                    cid = enb_id * 256 + local_cell_id
                    break

    return {
        'radio_type': radio_type,
        'mcc': mcc,
        'mnc': mnc,
        'lac': lac,
        'cid': cid,
        '_priority': priority,
    }


def parse_netmonster_ui(xml_text):
    """Извлекает идентификаторы строго из одной карточки NetMonster.

    MCC/MNC берутся только из заголовка выбранной карточки, TAC/CID —
    только из её области данных. Значения разных операторов не смешиваются.
    """
    lines = _xml_text_lines(xml_text)
    markers = _find_radio_markers(lines)
    if not markers:
        raise ValueError(
            "Не найден заголовок с типом сети NetMonster. "
            "Откройте вкладку «Онлайн» и покажите карточку соты."
        )

    candidates = []
    for position, (marker_index, radio_type, priority) in enumerate(markers):
        previous_marker = markers[position - 1][0] if position else -1
        next_marker = markers[position + 1][0] if position + 1 < len(markers) else len(lines)

        # Заголовок текущего оператора находится после предыдущей карточки
        # и до строки с технологией. Данные соты — после строки технологии.
        header_lines = lines[previous_marker + 1:marker_index]
        data_lines = lines[marker_index + 1:next_marker]
        parsed = _parse_one_netmonster_card(
            header_lines, data_lines, radio_type, priority
        )
        completeness = sum(
            parsed[key] is not None for key in ('mcc', 'mnc', 'lac', 'cid')
        )
        candidates.append((priority, completeness, parsed))

    # Приоритет у LTE/NR, затем UMTS и GSM. Важно: если карточка LTE
    # неполная, не подменяем её полями GSM-карточки другого оператора.
    selected = max(candidates, key=lambda item: (item[0], item[1]))[2]
    selected.pop('_priority', None)

    missing = [
        label for key, label in (
            ('mcc', 'MCC'), ('mnc', 'MNC'), ('lac', 'TAC/LAC'), ('cid', 'CID/CI')
        ) if selected.get(key) is None
    ]
    if missing:
        raise ValueError(
            f"В карточке {selected['radio_type']} NetMonster не найдены: "
            + ', '.join(missing)
            + ". Данные соседнего оператора намеренно не подставлены."
        )

    return selected
