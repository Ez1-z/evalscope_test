import os
import csv
import json

def csv_to_jsonl(csv_path, jsonl_path):
    """将单个 CSV 文件转换为 JSONL 文件"""
    with open(csv_path, mode='r', encoding='utf-8') as csvfile, \
         open(jsonl_path, mode='w', encoding='utf-8') as jsonlfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            jsonlfile.write(json.dumps(row, ensure_ascii=False) + '\n')

def batch_convert_csv_to_jsonl(input_dir, output_dir):
    """批量将目录下的所有 CSV 文件转换为 JSONL"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for filename in os.listdir(input_dir):
        if filename.endswith('.csv'):
            csv_path = os.path.join(input_dir, filename)
            jsonl_filename = filename.replace('.csv', '.jsonl')
            jsonl_path = os.path.join(output_dir, jsonl_filename)
            print(f'转换中: {csv_path} → {jsonl_path}')
            csv_to_jsonl(csv_path, jsonl_path)
            print(f'完成: {jsonl_filename}')

# 调用示例
input_dir = 'csvData'       # 原始 CSV 文件目录
output_dir = 'jsonlData'    # 转换后的 JSONL 文件目录
batch_convert_csv_to_jsonl(input_dir, output_dir)