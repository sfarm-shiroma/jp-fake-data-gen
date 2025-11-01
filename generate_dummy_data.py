import os
import random
from datetime import datetime
from faker import Faker
import pykakasi
import csv

# Faker（日本語）と pykakasi 初期化
fake = Faker('ja_JP')
kks = pykakasi.kakasi()

# データ件数とメールアドレス重複防止セット
num_records = 10000
email_set = set()

# 出力ファイル名（件数とタイムスタンプ付き）
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
csv_file = f"dummy_data_{num_records}_{timestamp}.csv"

# メールドメイン生成用：プレフィックスとベースドメイン
prefixes = ['test', 'sample', 'invalid', 'demo', 'mock', 'dev', 'temp', 'null']
base_domains = ['example.com', 'example.net', 'example.org']

def generate_domain():
    prefix = random.choice(prefixes)
    base = random.choice(base_domains)
    return f"{prefix}.{base}"

def get_kana(name):
    result = kks.convert(name)
    kana = ''.join([item['kana'] for item in result])
    return kana

def get_katakana(name):
    return get_kana(name).translate(str.maketrans("ぁあぃいぅうぇえぉおかがきぎくぐけげこご"
                                                  "さざしじすずせぜそぞただちぢっつづてでとど"
                                                  "なにぬねのはばぱひびぴふぶぷへべぺほぼぽ"
                                                  "まみむめもやゃゆゅよょらりるれろわをん",
                                                  "ァアィイゥウェエォオカガキギクグケゲコゴ"
                                                  "サザシジスズセゼソゾタダチヂッツヅテデトド"
                                                  "ナニヌネノハバパヒビピフブプヘベペホボポ"
                                                  "マミムメモヤャユュヨョラリルレロワヲン"))

def make_email(name):
    last_name, first_name = name.split()
    last_romaji = ''.join([item['hepburn'] for item in kks.convert(last_name)])
    first_romaji = ''.join([item['hepburn'] for item in kks.convert(first_name)])
    domain = generate_domain()
    email = f"{first_romaji.lower()}.{last_romaji.lower()}@{domain}"
    return email

# CSVファイルに書き込み
with open(csv_file, 'w', newline='', encoding='utf-8-sig') as csvfile:
    fieldnames = ['名前', 'フリガナ', '住所', '電話番号', 'メールアドレス']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    count = 0
    while count < num_records:
        name = fake.name()
        kana = get_katakana(name)
        address = fake.address().replace('\n', ' ')
        phone = fake.phone_number()
        email = make_email(name)

        if email in email_set:
            continue

        email_set.add(email)

        writer.writerow({
            '名前': name,
            'フリガナ': kana,
            '住所': address,
            '電話番号': phone,
            'メールアドレス': email
        })
        count += 1

print(f"完了しました：重複のない {num_records} 件の {csv_file} を作成しました。")
