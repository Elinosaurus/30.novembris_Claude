# 30-novembris-claude

Mācību projekts RTU LLP kursam (30. novembra nodarbība). Šajā nodarbībā mācāmies strādāt ar Claude Code un Python.

## Prasības

- Python 3.9 vai jaunāks
- [uv](https://docs.astral.sh/uv/) projekta pārvaldībai

## Saturs

| Fails | Apraksts |
|-------|----------|
| `sveiki.py` | Pajautā lietotāja vārdu un sveic latviski |
| `src/_30_novembris_claude/` | Python pakotne ar komandu `30-novembris-claude` |
| `CLAUDE.md` | Norādījumi Claude Code darbam ar šo projektu |

## Palaišana

Sveiciena programma:

```bash
python3 sveiki.py
```

Piemērs:

```
Kā tevi sauc? Anna
Sveiki, Anna! Prieks tevi redzēt!
```

Ja vārdu neievada, programma sveic "draugs".

Pakotnes komanda:

```bash
uv run 30-novembris-claude
```

## Vides mainīgie

Slepenos datus (piemēram, API atslēgas) glabā failā `.env`. Šis fails ir norādīts `.gitignore`, tāpēc tas netiek iekļauts Git repozitorijā.
