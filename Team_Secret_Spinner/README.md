# Team Secret Spinner — standalone

Single-file export of the Team Secret Spinner: secret random pairing for a team, where nobody knows who got whom.

## How to use

Open `index.html` in any browser. No server, no internet, no dependencies. Data is saved in that browser's `localStorage`.

1. **Organiser** opens Organiser tools → **Set up round & create codes**. Pairings are generated with no self-pairing and no repeats, plus a private code per person.
2. Organiser sends each teammate **only their own code, privately** — never in a group chat.
3. Each person selects their own name, enters their code, spins, and privately sees their assigned teammate. Re-entering the same code shows the same assignment.
4. Organiser can see **who has spun** (never the pairings), copy the waiting names, and **reissue** a lost code (assignment unchanged).
5. Roster can be edited for the next round. **Start a fresh round** wipes pairings, codes and spin history.

Default team: Sujitha Ravoor, Mugi Jagadish, Abhinav Chunchu, Navyasree Kishore, Vulisetti Janaki Ramayyaa, Haripriya Kolukula, Royyy, Maruthi Varaprasad, Harikanth Bonda.

## ⚠️ Secrecy warning

In this standalone version, pairings and codes live in the **localStorage of the browser where the round was set up**. Anyone with access to that device/browser profile could inspect them, so secrecy depends entirely on device access — and everyone must spin on that same browser for codes to validate.

The Muse version keeps pairings server-side, hidden even from the organiser, and each person spins from their own device. Prefer the Muse version for a real secret round; use this file as an offline backup/demo on a device only the organiser controls.
