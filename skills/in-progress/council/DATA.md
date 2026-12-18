# Council page data

`data.json` fills `template.html`. Every user-facing text field is bilingual: `{"tr": "...", "en": "..."}`. Lens `full` holds the lens file's answer as paragraphs, in the question's language, under both keys.

```jsonc
{
  "meta": {
    "date": "2026-12-15",
    "lang": "tr",                    // language of the question: the page opens in it
    "mode": "independent",           // "simulated" when you wrote the lenses yourself
    "folder": "/tmp/council/2026-12-15-postgres-or-mongodb/",
    "critiques": 6,                  // 0 when the critique round was skipped
    "verifiedClaims": 2              // claims you checked yourself in the ruling
  },
  "question": {"tr": "...", "en": "..."},
  "options": [                       // every answer any lens gave, plus your combined one if new
    {"id": "pg", "label": {"tr": "Postgres", "en": "Postgres"}}
  ],
  "verdict": {
    "option": "pg",
    "answer":  {"tr": "...", "en": "..."},   // one line
    "summary": {"tr": "...", "en": "..."},   // two sentences at most
    "confidence": {"value": 0.75, "label": {"tr": "Orta-yüksek", "en": "Medium-high"}},
    "basis": [                               // facts the verdict stands on, each with its origin
      {"text": {"tr": "Ekip SQL biliyor", "en": "The team knows SQL"}, "from": {"tr": "sizden", "en": "from you"}}
    ],
    "flip": {"tr": "...", "en": "..."}       // which basis change flips the verdict, and to what
  },
  "lenses": [{
    "id": "cost", "color": "#2563eb",        // palette: #2563eb #ea580c #7c3aed #0d9488
    "name":  {"tr": "Maliyet", "en": "Cost"},
    "focus": {"tr": "...", "en": "..."},
    "choice": "pg",                          // an options[].id
    "answer":    {"tr": "...", "en": "..."},
    "strongest": {"tr": "...", "en": "..."},
    "weakness":  {"by": "speed", "text": {"tr": "...", "en": "..."}},  // the critique that landed hardest
    "full": {"tr": ["paragraph", "..."], "en": ["paragraph", "..."]},
    "received": [{"by": "speed", "plus": {"tr": "...", "en": "..."}, "minus": {"tr": "...", "en": "..."}}]
  }],
  "reasons": [{                              // three to five, strongest first
    "title":  {"tr": "...", "en": "..."},
    "detail": {"tr": "...", "en": "..."},
    "lenses": ["risk", "cost"],
    "sources": [1]                           // sources[].id
  }],
  "disputes": [{                             // [] when the critique round was skipped
    "topic": {"tr": "...", "en": "..."},
    "sides": [                               // exactly two
      {"lens": "speed", "claim": {"tr": "...", "en": "..."}, "result": "lost"},   // won | partial | lost
      {"lens": "risk",  "claim": {"tr": "...", "en": "..."}, "result": "won"}
    ],
    "ruling": {"tr": "...", "en": "..."}
  }],
  "sources": [                               // only sources that shaped the verdict
    {"id": 1, "title": "...", "url": "https://...", "verified": true}
  ]
}
```

When the critique round was skipped, set each lens's `weakness` to `null` and `received` to `[]`.
