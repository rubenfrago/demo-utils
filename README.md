# demo-utils

A small collection of Python utility functions.

## Functions

- `clamp(value, min_val, max_val)` — constrain a number to a range
- `chunk(lst, size)` — split a list into fixed-size chunks
- `slugify(text)` — convert a string to a URL-friendly slug

## Usage

```python
from utils import clamp, chunk, slugify

clamp(15, 0, 10)        # 10
chunk([1,2,3,4,5], 2)   # [[1,2],[3,4],[5]]
slugify("Hello World")  # "hello-world"
```

## Running tests

```
python -m pytest
```
