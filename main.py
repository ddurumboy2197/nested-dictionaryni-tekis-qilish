def flatten(nested_dict):
    flat_dict = {}
    for key, value in nested_dict.items():
        if isinstance(value, dict):
            for subkey, subvalue in flatten(value).items():
                flat_dict[f"{key}.{subkey}"] = subvalue
        else:
            flat_dict[key] = value
    return flat_dict

nested_dict = {
    "a": 1,
    "b": 2,
    "c": {
        "d": 3,
        "e": 4,
        "f": {
            "g": 5,
            "h": 6
        }
    }
}

print(flatten(nested_dict))
```

Kodni ishlatish uchun quyidagilar qilishingiz mumkin:

1. `nested_dict` deb nomlangan dictionaryni yaratib, uni quyidagi shaklda to'ldiring:
   ```python
nested_dict = {
    "a": 1,
    "b": 2,
    "c": {
        "d": 3,
        "e": 4,
        "f": {
            "g": 5,
            "h": 6
        }
    }
}
```

2. `flatten` funksiyasini chaqiring:
   ```python
print(flatten(nested_dict))
```

Natijada quyidagilar chiqadi:
```python
{'a': 1, 'b': 2, 'c.d': 3, 'c.e': 4, 'c.f.g': 5, 'c.f.h': 6}
