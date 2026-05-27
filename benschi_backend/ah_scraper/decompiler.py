import os
import json
import base64
import gzip
import nbtlib
import io
import numpy as np

def decode_hypixel_item(data_string):
    decoded_bytes = base64.b64decode(data_string)
    decompressed_data = gzip.decompress(decoded_bytes)
    return nbtlib.File.from_fileobj(io.BytesIO(decompressed_data))

def nbt_to_dict(nbt_obj):
    if isinstance(nbt_obj, dict) or hasattr(nbt_obj, 'keys'):
        return {k: nbt_to_dict(v) for k, v in nbt_obj.items()}
    elif isinstance(nbt_obj, list) or hasattr(nbt_obj, 'append'):
        return [nbt_to_dict(v) for v in nbt_obj]
    elif isinstance(nbt_obj, np.ndarray):
        return nbt_obj.tolist()
    else:
        unpacked = nbt_obj.unpack() if hasattr(nbt_obj, 'unpack') else nbt_obj
        if isinstance(unpacked, np.ndarray):
            return unpacked.tolist()
        return unpacked

FOLDER_PATH = "./static/files/json/hypixel/auctions"
OUTPUT_FILE = "./extra_attributes.json"

if not os.path.exists(FOLDER_PATH):
    exit()

json_files = sorted([f for f in os.listdir(FOLDER_PATH) if f.endswith('.json')])

if not json_files:
    exit()

all_extra_attributes = []

for file_name in json_files:
    file_path = os.path.join(FOLDER_PATH, file_name)

    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            response = json.load(f)
        except json.JSONDecodeError:
            continue

    if response.get("success"):
        auctions = response.get("auctions", [])

        for index, item in enumerate(auctions):
            try:
                nbt_data = decode_hypixel_item(item['item_bytes'])
                extra_attributes_nbt = nbt_data["i"][0]["tag"]["ExtraAttributes"]

                clean_attributes = nbt_to_dict(extra_attributes_nbt)
                clean_attributes["_item_name"] = item['item_name']
                clean_attributes["_auction_id"] = item.get('uuid')

                all_extra_attributes.append(clean_attributes)
            except Exception:
                continue

with open(OUTPUT_FILE, 'w', encoding='utf-8') as out_f:
    json.dump(all_extra_attributes, out_f, indent=4)