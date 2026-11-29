"""Decode the fixed identity fields of a GSM RR System Information Type 3 block."""
from pathlib import Path

def decode(block):
    if len(block) == 23 and block[0] == 0x49:
        block = block[1:]
    if len(block) != 22 or block[:2] != b'\x06\x1b':
        raise ValueError('Нужен полный блок GSM SI3: 22 байта с 06 1B или 23 байта с 49 06 1B.')
    first, second, third = block[4:7]
    country = (first & 15, first >> 4, second & 15)
    network = (third & 15, third >> 4)
    if second >> 4 != 15:
        network += (second >> 4,)
    if max(country + network) > 9:
        raise ValueError('Недопустимая BCD-цифра в PLMN.')
    return ('G', ''.join(map(str,country)), ''.join(map(str,network)),
            int.from_bytes(block[7:9], 'big'), int.from_bytes(block[2:4], 'big'))

def read(path):
    try:
        return decode(bytes.fromhex(Path(path).read_text('utf-8-sig')))
    except ValueError as exc:
        raise ValueError(f'{Path(path).name}: {exc}') from exc
