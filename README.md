# Todoist for household chores, and DopaHome as an alternative

Todoist is a flexible task manager. For chores, that flexibility means a blank project and a lot of decisions. This repository gives you a chore project ready to import, then an honest comparison with DopaHome, the chore app we are building.

- [todoist-chores.csv](todoist-chores.csv): 18 small chores in four sections, ready to import
- [chores.csv](chores.csv) and [make_todoist_csv.py](make_todoist_csv.py): change the list, then rebuild the import file
- Full comparison: [DopaHome vs Todoist](https://www.do-pami.com/dopami-vs-todoist)

## Import the chores into Todoist

1. Download [todoist-chores.csv](todoist-chores.csv).
2. In Todoist on the web, create a **new, empty project**. An import cannot be undone, but a project can be deleted.
3. Open the three-dot menu, then **Import & export**, then **Import from CSV**.
4. Choose the file.

You get one section per room, repeating dates, and an energy label on each chore: `@low`, `@medium` or `@high`. The format follows [Todoist's own CSV guide](https://www.todoist.com/help/articles/import-or-export-a-project-as-a-csv-file-in-todoist-YC8YvN).

### Make it yours

```sh
python make_todoist_csv.py --energy low
python make_todoist_csv.py --rooms kitchen "living room"
```

Python 3.9 or later, no dependencies.

### Tips if you have ADHD

- **Import the low-energy chores only** at first, because many chores can be due from day one. Add more when the list feels boring, not before.
- **Filter by energy.** The query `(today | overdue) & @low` shows what you can do on a bad day.
- **Overdue is not a debt.** Reschedule everything to today, do one, and move on.
- **Edit the rhythm.** The numbers in `chores.csv` are starting points, not standards of cleanliness.

## Todoist or DopaHome?

| | Todoist | DopaHome |
| --- | --- | --- |
| Built for | Work, projects and life admin | Household chores, room by room |
| Setup | You design the system, or import one as above | Starts from your rooms |
| Choosing what to do | Lists, labels, priorities and filters | Suggests one mission for your energy, time and room |
| Rewards | Task completion and productivity tracking | XP, levels and trophies for home progress |
| Availability | Available now | **Closed beta**, no public download |

**Choose Todoist** if chores are a small part of a bigger system, you like building your own workflow, or you need something today.

**Consider DopaHome** if chores are the recurring problem, you share a home, and another list is one more thing to avoid.

## Status of DopaHome

DopaHome is in closed beta and is not on the App Store or Google Play. Testers are picked from a short application on [our free Discord](https://www.do-pami.com/community/). In the meantime, the [room chore generator](https://www.do-pami.com/room-chore-generator) works in your browser without an account.

## About

Written by the [Dopami](https://www.do-pami.com/) team. We make DopaHome, so we are not neutral. This project is not affiliated with Todoist or Doist. If something here is out of date or unfair to Todoist, open an issue.

See also: [Habitica for household chores](https://github.com/do-pami/dopami-alternative-habitica) and [ADHD cleaning checklists](https://github.com/do-pami/adhd-cleaning-checklists).
