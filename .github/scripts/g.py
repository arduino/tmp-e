# SPDX-FileCopyrightText: Copyright (C) Arduino s.r.l. and/or its affiliated companies
#
# SPDX-License-Identifier: MPL-2.0

from __future__ import annotations

import json
import sys

from c import D

items = []
for path in sorted(D.glob("*/*/m.yaml")):
    entry = dict(line.split(": ", 1) for line in path.read_text(encoding="utf-8").splitlines() if ": " in line)
    if entry.get("id") != f"{path.parent.parent.name}:{path.parent.name}":
        sys.exit(f"::error::{path}: id")
    items.append(entry)
print(json.dumps({"items": items}, indent=2))
