# from django import template

# register = template.Library()

# @register.filter(name ='cards')
# def cards(list_data, card_size):
#     if not list_data:
#         return []

#     cards = []
#     i = 0

#     for data in list_data:
#         cards.append(data)
#         i += 1
#         if i == card_size:
#             yield cards
#             i = 0
#             cards = []

#     if cards:
#         yield cards


from django import template

register = template.Library()

@register.filter
def cards(items, size):
    if items is None:
        return []   # 🔥 prevents this crash

    try:
        size = int(size)
    except (TypeError, ValueError):
        return []

    items = list(items)  # convert QuerySet safely

    return [items[i:i + size] for i in range(0, len(items), size)]
