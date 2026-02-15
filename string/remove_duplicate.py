def remove_duplicate(value: [list, str]):

    if not isinstance(value, (str, list)) :
        return "invalid request"

    empty_str = ""
    empty_list = []
    lov = len(value)

    for i in range(lov):
        if isinstance(value, str):
            if value[i] not in empty_str:
                empty_str += value[i]
            else:
                continue
        elif isinstance(value, list):
            if value[i] not in empty_list:
                empty_list.append(value[i])
            else:
                continue
        else:
            return "Unknown"

    return empty_list if isinstance(value, list) else empty_str

print(remove_duplicate("harrr"))