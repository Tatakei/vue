import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()

def serialize_item(item: dict) -> dict:
    return {
        "material": item.get('material'),
        "item_name": item.get('name'),
        "item_rarity": item.get('tier'),
        "item_category": item.get('category'),
        "item_id": item.get('id'),
        "item_stats": item.get('stats'),
        "item_npc_sp": item.get('npc_sell_price'),
        "item_soulbound": item.get('soulbound'),
        "item_rarity_salvageable": item.get('rarity_salvageable'),
        "item_can_auction": item.get('can_auction'),
        "item_requirements": item.get('requirements'),
        "item_gemstone_slots": item.get('gemstone_slots'),
        "item_museum_data": item.get('museum_data'),
        "item_components": item.get('components'),
        "item_can_place": item.get('can_place'),
        "item_unstackable": item.get('unstackable'),
        "item_upgrade_costs": item.get('upgrade_costs'),
        "item_salvageable_from_recipe": item.get('item_salvageable_from_recipe'),
        "item_glowing": item.get('glowing'),
        "item_can_have_attributes": item.get('can_have_attributes'),
        "item_serializable": item.get('serializable'),
        "item_furniture": item.get('furniture'),
        "item_ability_damage_scaling": item.get('ability_damage_scaling'),
        "item_specific": item.get('item_specific'),
        "item_gear_score": item.get('gear_score'),
        "item_is_dungeon": item.get('dungeon_item'),
        "item_tiered_stats": item.get('tiered_stats'),
        "item_mining_fortune": item.get('MINING_FORTUNE'),
    }

class Hypixel:
    class Item:
        @staticmethod
        def fetch_all():
            req = requests.get(os.getenv('API__ITEMS'))

            data = req.json()

            return data

        @staticmethod
        def read():
            try:
                response = requests.get(os.getenv('API__ITEMS'))
                response.raise_for_status()

                data = response.json()

                if data.get('success'):
                    items_list = data.get('items', [])

                    serialized_items = []
                    for item in items_list:
                        cleaned_item = serialize_item(item)
                        serialized_items.append(cleaned_item)

                    return serialized_items
            except requests.exceptions.RequestException as e:
                print(f"An Error occured: {e}")

# all_items = json.dumps(Hypixel.Item.fetch_all(), indent=4)

print(json.dumps(Hypixel.Item.read(), indent=4))
