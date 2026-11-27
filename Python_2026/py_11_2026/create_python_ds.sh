```bash
#!/bin/bash

# Python Data Structures - 27 November 2026

FILES=(
    "py_20261127_built_in_list.py"
    "py_20261127_built_in_tuple.py"
    "py_20261127_built_in_set.py"
    "py_20261127_built_in_dict.py"
    "py_20261127_collections_namedtuple.py"
    "py_20261127_collections_deque.py"
    "py_20261127_collections_chainmap.py"
    "py_20261127_collections_counter.py"
    "py_20261127_collections_ordereddict.py"
    "py_20261127_collections_defaultdict.py"
    "py_20261127_collections_userdict.py"
    "py_20261127_collections_userlist.py"
    "py_20261127_collections_userstring.py"
)

for FILE in "${FILES[@]}"; do
    if [[ -e "$FILE" ]]; then
        echo "[SKIP] $FILE already exists"
    else
        cat > "$FILE" <<EOF
"""
File    : $FILE
Date    : 2026-11-27
Topic   : Python Data Structures
"""

EOF
        echo "[CREATED] $FILE"
    fi
done

echo
echo "Total files expected: ${#FILES[@]}"
echo "Total Python files: $(find . -maxdepth 1 -type f -name 'py_20261127_*.py' | wc -l)"
```


