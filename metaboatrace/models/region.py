from enum import Enum


class Prefecture(Enum):
    HOKKAIDO = 1
    AOMORI = 2
    IWATE = 3
    MIYAGI = 4
    AKITA = 5
    YAMAGATA = 6
    FUKUSHIMA = 7
    IBARAKI = 8
    TOCHIGI = 9
    GUNMA = 10
    SAITAMA = 11
    CHIBA = 12
    TOKYO = 13
    KANAGAWA = 14
    NIIGATA = 15
    TOYAMA = 16
    ISHIKAWA = 17
    FUKUI = 18
    YAMANASHI = 19
    NAGANO = 20
    GIFU = 21
    SHIZUOKA = 22
    AICHI = 23
    MIE = 24
    SHIGA = 25
    KYOTO = 26
    OSAKA = 27
    HYOGO = 28
    NARA = 29
    WAKAYAMA = 30
    TOTTORI = 31
    SHIMANE = 32
    OKAYAMA = 33
    HIROSHIMA = 34
    YAMAGUCHI = 35
    TOKUSHIMA = 36
    KAGAWA = 37
    EHIME = 38
    KOCHI = 39
    FUKUOKA = 40
    SAGA = 41
    NAGASAKI = 42
    KUMAMOTO = 43
    OITA = 44
    MIYAZAKI = 45
    KAGOSHIMA = 46
    OKINAWA = 47


class Branch(Enum):
    GUNMA = 10
    SAITAMA = 11
    TOKYO = 13
    FUKUI = 18
    SHIZUOKA = 22
    AICHI = 23
    MIE = 24
    SHIGA = 25
    OSAKA = 27
    HYOGO = 28
    OKAYAMA = 33
    HIROSHIMA = 34
    YAMAGUCHI = 35
    TOKUSHIMA = 36
    KAGAWA = 37
    FUKUOKA = 40
    SAGA = 41
    NAGASAKI = 42


# 県名（漢字）から都道府県への対応。支部名は都道府県名と同じなので、支部の対応もここから導出する。
# 部分一致で先頭から順に照合するため、並び順を変えると結果が変わりうる（例: 「東京都」は「京都」も含む）。
_PREFECTURE_NAMES: dict[str, Prefecture] = {
    "北海道": Prefecture.HOKKAIDO,
    "青森": Prefecture.AOMORI,
    "岩手": Prefecture.IWATE,
    "宮城": Prefecture.MIYAGI,
    "秋田": Prefecture.AKITA,
    "山形": Prefecture.YAMAGATA,
    "福島": Prefecture.FUKUSHIMA,
    "茨城": Prefecture.IBARAKI,
    "栃木": Prefecture.TOCHIGI,
    "群馬": Prefecture.GUNMA,
    "埼玉": Prefecture.SAITAMA,
    "千葉": Prefecture.CHIBA,
    "東京": Prefecture.TOKYO,
    "神奈川": Prefecture.KANAGAWA,
    "新潟": Prefecture.NIIGATA,
    "富山": Prefecture.TOYAMA,
    "石川": Prefecture.ISHIKAWA,
    "福井": Prefecture.FUKUI,
    "山梨": Prefecture.YAMANASHI,
    "長野": Prefecture.NAGANO,
    "岐阜": Prefecture.GIFU,
    "静岡": Prefecture.SHIZUOKA,
    "愛知": Prefecture.AICHI,
    "三重": Prefecture.MIE,
    "滋賀": Prefecture.SHIGA,
    "京都": Prefecture.KYOTO,
    "大阪": Prefecture.OSAKA,
    "兵庫": Prefecture.HYOGO,
    "奈良": Prefecture.NARA,
    "和歌山": Prefecture.WAKAYAMA,
    "鳥取": Prefecture.TOTTORI,
    "島根": Prefecture.SHIMANE,
    "岡山": Prefecture.OKAYAMA,
    "広島": Prefecture.HIROSHIMA,
    "山口": Prefecture.YAMAGUCHI,
    "徳島": Prefecture.TOKUSHIMA,
    "香川": Prefecture.KAGAWA,
    "愛媛": Prefecture.EHIME,
    "高知": Prefecture.KOCHI,
    "福岡": Prefecture.FUKUOKA,
    "佐賀": Prefecture.SAGA,
    "長崎": Prefecture.NAGASAKI,
    "熊本": Prefecture.KUMAMOTO,
    "大分": Prefecture.OITA,
    "宮崎": Prefecture.MIYAZAKI,
    "鹿児島": Prefecture.KAGOSHIMA,
    "沖縄": Prefecture.OKINAWA,
}

_BRANCH_NAMES: dict[str, Branch] = {
    name: Branch[prefecture.name]
    for name, prefecture in _PREFECTURE_NAMES.items()
    if prefecture.name in Branch.__members__
}


def _find_by_name[T](members_by_name: dict[str, T], name: str) -> T:
    for member_name, member in members_by_name.items():
        if member_name in name:
            return member
    raise ValueError


class PrefectureFactory:
    @staticmethod
    def create(name: str) -> Prefecture:
        return _find_by_name(_PREFECTURE_NAMES, name)


class BranchFactory:
    @staticmethod
    def create(name: str) -> Branch:
        return _find_by_name(_BRANCH_NAMES, name)
