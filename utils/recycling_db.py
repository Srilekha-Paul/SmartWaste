db = {
    'plastic': {
        'recyclable': True,
        'guidance': 'Rinse and clean the plastic. Check the recycling code on the item. Do not put plastic bags in curbside bins (use designated dropoff).',
        'example_center': {'name': 'Green Earth Recycling Hub', 'distance_km': 2.3}
    },
    'metal': {
        'recyclable': True,
        'guidance': 'Scrap metal should be cleaned of non-metal parts. Take to scrap yard or metal collection point.'
    },
    'glass': {
        'recyclable': True,
        'guidance': 'Rinse and separate by color if requested by local facility. Remove lids.'
    },
    'paper': {
        'recyclable': True,
        'guidance': 'Keep paper dry and stacked; avoid greasy or food-soiled paper.'
    },
    'organic': {
        'recyclable': False,
        'guidance': 'Compost organic waste where possible. Use municipal organic waste service.'
    },
    'other': {
        'recyclable': False,
        'guidance': 'Follow local hazardous waste guidance.'
    }
}

def get_disposal_info(label):
    return db.get(label, db['other'])
