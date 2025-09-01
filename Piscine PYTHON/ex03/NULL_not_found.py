def NULL_not_found(object: any) -> int:
    obj_type = type(object)
    if object is None:
        print(f"Nothing: {object} {obj_type}")
    elif obj_type is float and object != object:
        print(f"Cheese: {object} {obj_type}")
    elif object is False:
        print(f"Fake: {object} {obj_type}")
    elif object == 0 and obj_type is not bool:
        print(f"Zero: {object} {obj_type}")
    elif obj_type is str and not object:
        print(f"Empty: {obj_type}")
    else:
        print("Type not Found")
        return 1
    return 0