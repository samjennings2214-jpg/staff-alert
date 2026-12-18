# Staff Alert: setup guide

The app does two things:

- **This app (free)** sits on staff home screens. You tap an alert code, hold the button, and it sends the alert.
- **Pushover (about $5 one-time per phone)** delivers the alert, and can ring as an iPhone critical alert even on silent.

The app never contacts 911 or any emergency service.

---

## Part 1: Set up Pushover (about 10 minutes)

### 1. Install Pushover on your iPhone
1. Open the App Store and install **Pushover Notifications** (by Pushover, LLC).
2. Open it and tap **Sign up** to create an account. Your 30-day free trial starts now.
3. When iPhone asks to allow notifications, tap **Allow**.

### 2. Turn on critical alerts (so emergencies ring through silent mode)
1. In the Pushover app, open **Settings**.
2. Turn on **Critical Alerts**. When iPhone asks for permission, tap **Allow**.
3. Check it under iPhone **Settings → Notifications → Pushover**: **Critical Alerts** should be on.

Codes set to **High** or **Emergency** in the alert app can then ring at full volume on silent and Do Not Disturb. **Emergency** codes repeat every 30 seconds, for up to 10 minutes, until someone taps **Acknowledge**.

### 3. Find your User Key
1. On a computer or in Safari, go to **pushover.net** and log in.
2. Your **User Key** is at the top right of the dashboard. It's about 30 letters and numbers. You'll need it next.

### 4. Create your Application (this gives you the API token)
1. On pushover.net, scroll down and click **Create an Application/API Token**.
2. **Name:** your organization's name, e.g. "Riverside Medical Center". It shows on every alert.
3. **Icon:** upload your logo. It appears next to each alert on staff phones.
4. Tick the terms box and click **Create Application**.
5. Copy the **API Token/Key** shown on the next page.

### 5. Create a Delivery Group (so one alert reaches every staff member)
1. Each staff member installs Pushover and signs up (steps 1 and 2), then sends you their **User Key** (step 3).
2. On pushover.net, go to **Groups** and click **Create a Group**. Give it a name, e.g. "All Staff".
3. Add each staff member's User Key to the group.
4. Copy the **Group Key**.

> To test with just yourself first, skip the group and use your own User Key.

### 6. Costs
- After the 30-day trial, each phone needs a **one-time Pushover license of about $5**. Each person can buy their own in the app.
- Your application can send **10,000 messages a month for free**, far more than an alert system needs.
- For a large organization that wants to pay for all staff centrally, Pushover offers **Pushover for Teams**, a paid monthly plan. It's optional.

---

## Part 2: Put the app online (free, with GitHub Pages)

The app must be online at an `https://` address so iPhones can add it to the home screen.

1. Create a free account at **github.com**.
2. Click **+ → New repository**. Name it e.g. `staff-alert`, set it to **Public**, and click **Create**.
3. Click **uploading an existing file** and drag in everything from this folder: `index.html`, `manifest.webmanifest`, `sw.js` and the `icons` folder. Then click **Commit changes**.
4. Go to **Settings → Pages**. Under **Branch**, choose `main` and `/ (root)`, then click **Save**.
5. After about a minute your app is at `https://YOUR-USERNAME.github.io/staff-alert/`.

> Your Pushover keys are **not** in these files. They're typed into the app and kept only on each phone.

---

## Part 3: Set up the app

### On your phone (the admin)
1. Open your app's link in **Safari**, tap **Share**, then **Add to Home Screen**.
2. Open it from the home screen and tap the **gear** icon.
3. **Organization:** set your name and subtitle, upload your logo and pick an accent color.
4. **This device:** type your name or role, e.g. "Front desk". It's added to alerts you send.
5. **Alert codes:** tap a code to edit it, or load a preset (**General workplace**, **Hospital (color codes)** or **Spa / wellness**). For each code you can change:
   - the name
   - the color
   - the staff instructions
   - the priority (Normal, High or Emergency)
   - the sound
6. **Pushover delivery:** paste the **API Token** (step 4) and the **Group Key** (step 5), then tap **Send test**.
7. **Settings lock:** set a PIN so staff can send alerts but can't change the setup.
8. Tap **Export** to save a setup file.

### On staff phones
1. Install Pushover and turn on critical alerts (Part 1, steps 1 and 2) so they *receive* alerts.
2. If they should also be able to *send* alerts: open the app link in Safari, add it to the home screen, then go to **Settings → Import** and choose the setup file you exported.

> The setup file contains your API token. Share it only with trusted staff, privately (AirDrop or a direct message), never in a public place.

---

## Part 4: Spoken announcements

Each code can play a spoken announcement through the phone's speaker instead of a siren. It starts with a two-tone paging chime, like an overhead PA system, e.g. *"Attention all staff. Lockdown. Lockdown. Lockdown. Lock your doors…"*. With critical alerts on, it plays even on silent. Emergency codes repeat it every 30 seconds until someone taps **Acknowledge**.

The audio files are ready in the [`sounds`](sounds) folder, in two voices:

| Folder | Voice |
|---|---|
| [`sounds/female-voice`](sounds/female-voice) | Calm female voice |
| [`sounds/male-voice`](sounds/male-voice) | Calm male voice |

Pick **one** voice and use the same one for every code so staff learn to recognise it. Each file is an MP3 under 15 seconds and 200 KB, well inside Pushover's limits of 30 seconds and 500 KB.

### Step 1: Get the files onto the device you'll upload from
A computer is easiest.
1. Open this repository on GitHub and go to the `sounds` folder.
2. Click **female-voice.zip** or **male-voice.zip**, then click the **Download** button (the down arrow, top right).
3. Unzip it. You get one MP3 per code.

On an iPhone: tap the zip, tap **Download**, open it in the **Files** app and tap it once to unzip.

### Step 2: Upload each file to Pushover
1. Log in at **pushover.net** and open the **Custom Sounds** section of your dashboard.
2. Upload a file. For **Name**, type the file name **without** `.mp3`, exactly as in the table below. The names must match or the app can't find the sound.
3. Repeat for each code you use. You only need the files for codes in your preset, plus `announce`.

| File / Pushover name | Used by code |
|---|---|
| `lockdown` | Lockdown |
| `fire` | Fire Emergency |
| `hold` | Hold |
| `shelter` | Shelter in Place |
| `bomb` | Bomb Threat |
| `evacuate` | Evacuate |
| `medical` | Medical Emergency |
| `weather` | Severe Weather |
| `allclear` | All Clear |
| `codered` | Code Red |
| `codesilver` | Code Silver |
| `codeblack` | Code Black |
| `codegray` | Code Gray |
| `codepink` | Code Pink |
| `codeorange` | Code Orange |
| `codeblue` | Code Blue |
| `codetriage` | Code Triage |
| `guestmed` | Guest Medical (spa) |
| `pool` | Pool / Water (spa) |
| `staffassist` | Staff Assist (spa) |
| `disruptive` | Disruptive Guest (spa) |
| `suspicious` | Suspicious Person (spa) |
| `missing` | Missing Person (spa) |
| `heat` | Heat Emergency (spa) |
| `chemical` | Chemical / Gas Leak (spa) |
| `power` | Power Outage (spa) |
| `flood` | Water Leak / Flood (spa) |
| `activethreat` | Active Threat (spa) |
| `robbery` | Robbery (spa) |
| `allergic` | Allergic Reaction (spa) |
| `fallinjury` | Slip / Fall Injury (spa) |
| `earthquake` | Earthquake (spa) |
| `elevator` | Elevator Entrapment (spa) |
| `attention` | Quick sound: Attention |
| `guestcoming` | Quick sound: Guest on the way to your room |
| `patientcoming` | Quick sound: Patient on the way to your room |
| `roomready` | Quick sound: Room is ready |
| `alarmaware` | Quick sound: We are aware of the alarm |
| `falsealarm` | Quick sound: False alarm |
| `drillstart` | Quick sound: Drill about to begin. Also offered when you turn Drill mode on |
| `drillend` | Quick sound: Drill has ended. Also offered when you turn Drill mode off |
| `staffmeeting` | Announcement: Staff meeting |
| `runningbehind` | Announcement: Running behind |
| `frontdesk` | Announcement: Front desk help |
| `closingearly` | Announcement: Closing early |
| `cleanup` | Announcement: Cleanup needed |
| `shiftchange` | Announcement: Shift change |
| `test` | The Settings **Send test** button |
| `announce` | Announcements ("Attention please. A new announcement has been posted.") |

**Which files for which preset:**
- General workplace: lockdown, fire, hold, shelter, bomb, evacuate, medical, weather, allclear, announce
- Hospital: codered, codesilver, lockdown, codeblack, codegray, codepink, codeorange, shelter, hold, codeblue, codetriage, allclear, announce
- Spa: lockdown, activethreat, fire, evacuate, missing, earthquake, shelter, hold, bomb, chemical, robbery, guestmed, allergic, fallinjury, heat, pool, staffassist, disruptive, suspicious, elevator, weather, power, flood, allclear, announce
- Quick sounds and announcements (any preset): attention, guestcoming, patientcoming, roomready, alarmaware, falsealarm, drillstart, drillend, staffmeeting, runningbehind, frontdesk, closingearly, cleanup, shiftchange, test

### Step 3: Switch the app to spoken sounds
1. Open the app, tap the **gear** icon, then go to **Spoken announcements**.
2. Tap **Use spoken sounds**. Every code with a matching file switches over, and announcements switch to `announce`.
3. To go back, tap **Use built-in sounds**.

For a code you created yourself:
1. Make or record an MP3 and upload it to Pushover with a name, e.g. `gas_leak`.
2. In the app, open the code, set **Sound** to **Custom sound (announcement)…** and type `gas_leak`.

### Step 4: Test it
1. Put your phone on **silent**.
2. Send **All Clear**. It's harmless and plays `allclear`.
3. You should hear the chime and the voice. If you hear the normal Pushover sound instead, the Pushover name doesn't match the table above.
4. Test once with another staff member's phone too. If they hear the normal sound and you hear the announcement, upload the same files, with the same names, to their Pushover account as well.

### Making it sound like a real person
The included files use a modern, natural-sounding computer voice. It's much more natural than a typical robot voice, but a careful listener may still tell. To make it sound fully human:

- **Best: record a real staff member.** Pick someone with a calm, clear voice.
  1. Have them read the scripts in [`sounds/SCRIPTS.md`](sounds/SCRIPTS.md) into the iPhone **Voice Memos** app, in a quiet room, holding the phone about 6 inches from their mouth.
  2. Speak slowly and evenly, with a short pause after "Attention all staff."
  3. Share each memo to a computer and convert it to MP3. Free sites like CloudConvert work.
  4. Upload them to Pushover with the same names.
- **Very realistic voice services:** paid text-to-speech services such as ElevenLabs produce voices that are very hard to tell from a person. Paste in the scripts from `SCRIPTS.md`, download the MP3s and upload them the same way. Check the service's terms for workplace use.
- **To regenerate the included voices with different wording,** see [`tools/voice`](tools/voice). It needs a computer with Python.

---

## Spa codes
The **Spa / wellness** preset has 17 codes plus All Clear, with the most serious first:

| Code | Priority | When to use it |
|---|---|---|
| Lockdown | Emergency | Threat inside or near the building |
| Fire Emergency | Emergency | Fire or smoke |
| Evacuate | Emergency | Everyone must leave now |
| Missing Person | Emergency | A guest or child can't be found |
| Shelter in Place | Emergency | Hazard outside |
| Hold | High | Stay put, keep halls clear |
| Bomb Threat | Emergency | Threat received or suspicious item |
| Chemical / Gas Leak | Emergency | Chemical smell or spill, e.g. pool chemicals |
| Guest Medical | High | A guest needs first aid |
| Heat Emergency | High | Guest overheated in a sauna or steam room |
| Pool / Water | High | Incident in the pool or hydrotherapy |
| Staff Assist | High | **Discreet** call for help, e.g. a therapist uncomfortable with a guest |
| Disruptive Guest | High | Aggressive or unwelcome person |
| Suspicious Person | High | Someone acting suspiciously |
| Severe Weather | High | Storm or tornado warning |
| Power Outage | High | Lights or power out |
| Water Leak / Flood | High | Leak or flooding |

To load them, go to **Settings → Alert codes → Load a preset**, choose **Spa / wellness** and tap **Load**. Then tap **Use spoken sounds** again if you use them. If you uploaded sounds before this update, also upload the 8 new files to Pushover: staffassist, disruptive, suspicious, missing, heat, chemical, power and flood.

## Quick sounds
Short spoken messages that play out loud on staff phones. Tap **Quick sounds** on the home screen.

1. **Send to:** choose **Everyone**, or one person from your staff directory.
2. Optionally type a **room or note**, e.g. "Room 3".
3. Tap a sound, then tap it **again** to send. The double tap prevents accidental sends.

The built-in sounds are:
- Attention
- Guest on the way to your room
- Patient on the way to your room
- Room is ready
- We are aware of the alarm
- False alarm
- Drill about to begin
- Drill has ended

When you turn **Drill mode** on or off, the app offers to send "Drill about to begin" or "Drill has ended" for you.

**To send to one person:**
1. In **Settings → Staff directory**, add one line per person: `Name | their Pushover User Key`. They find their key in the Pushover app or on pushover.net.
2. They then appear under **Send to**.

**To add your own quick sound:**
1. Make an MP3 and upload it to Pushover with a name, e.g. `towels`.
2. In **Settings → Quick sounds**, add a line: `Need towels | towels | Please bring fresh towels to the location. | 0`. The last number is the priority: 0 for normal, 1 for high, which plays even on silent if critical alerts are on.

Quick sounds always use their own spoken sound, so upload those MP3s to Pushover first.

## Managing an active alert

**Live banner.** After you send an alert, a banner at the top of the home screen shows:
- the alert and how long it has been active, e.g. "Active for 12 min"
- where it is
- two buttons: **Send update** and **Send All Clear**

**Acknowledgement tracking.** For Emergency codes, the banner shows "Waiting for someone to tap Acknowledge…". It changes to **"✓ Acknowledged by Jamie at 2:15 PM"** when a staff member taps Acknowledge in Pushover. Names come from the **Staff directory** in Settings; anyone not listed shows as their device name. Pushover only reports the **first** person who acknowledges. The app checks every 15 seconds while it's open.

**Send update.** Sends a follow-up about the active alert to everyone, e.g. "Person has left the building." Tap a ready-made update or type your own. Updates are High priority and don't repeat.

**Incident report.** After you send All Clear, a short form opens:
- what happened
- was anyone hurt
- actions taken
- follow-up needed

It's saved in **History** with the alert's time, place and who acknowledged it. Tap **Skip** to leave it. You can also add a report any time with **History → + Report**, and turn the automatic form off in Settings.

## History, reports and drills
Tap the **clock** icon on the home screen.

- **Drill tracker:** every High and Emergency code with the date it was last drilled. It shows **DUE** if a code hasn't been drilled in 90 days. Drills count when sent with **Drill mode** on.
- **Incident reports:** all saved reports, newest first.
- **Alerts and messages:** everything sent from this phone.
- **Export log (spreadsheet):** downloads everything as a `.csv` file that opens in Excel, Numbers or Google Sheets. Use it for your records or insurance.

History is stored **on each phone**. Export it regularly from the main sending phone.

## Home screen options
In **Settings → Home screen**:

- **Code layout:** **Grid** shows two columns of large tiles. **List** shows one row per code, which fits more codes on screen.
- **Arrange codes:** **My order** follows your order in Settings. **By urgency** groups codes under **Emergency**, **Urgent** and **Routine** headings.
- **3-second cancel:** after you hold Send, the button counts down "Sending in 3…" and the Cancel button becomes **Stop, don't send**. Tapping it means nothing goes out. This is on by default. All Clear always sends immediately.
- **Setup checklist:** a card on the home screen showing what's left to set up, e.g. "Send a test alert" or "Set a Settings PIN". Tap an item to go to Settings. It disappears when everything is done, or tap **Hide**.

**Code icons.** Every code has an emoji icon (🔒 Lockdown, 🔥 Fire, 🤝 Staff Assist and so on) so staff can spot it fast. To change one, open the code in Settings and type a different emoji in **Icon**.

**Message preview.** When sending an alert, tap **Preview what staff will receive** to see the exact title and message, including your location and details, before you hold Send.

**Recent activity.** The last three things sent from this phone appear at the bottom of the home screen. Tap one to open History.

## Pinned codes and search
- **Pin:** in **Settings → Alert codes**, tap a code and tick **Pin to the top of the home screen**. Pinned codes appear in their own section at the top, e.g. Staff Assist or Lockdown.
- **Search:** when you have more than 10 codes, a search box appears above them. Type "fire" or "guest" to filter.

## Siri and Shortcuts
Open an alert with your voice, or from a Home Screen or Action button shortcut.

1. In the app, go to **Settings → Siri & Shortcuts** and tap **Copy link** next to a code, e.g. Lockdown.
2. Open the **Shortcuts** app, tap **+**, then **Add Action**, search for **Open URLs** and paste the link.
3. Name the shortcut, e.g. "Lockdown", and tap **Done**.
4. Say **"Hey Siri, Lockdown"**. The app opens with Lockdown ready, and you still **hold the button** to send. Siri never sends an alert on its own.

There are also links to open **Send announcement** and **Quick sounds** directly.

## Other features

**Quick locations.** When sending an alert, tap a location button instead of typing. Edit the list in **Settings → Quick locations**, one per line, e.g. "Treatment room 1", "Treatment room 2", "Couples suite".

**Quick announcement messages.** In **Send announcement**, tap a ready-made message to fill it in, then edit it if needed. Edit the list in **Settings → Quick announcement messages**, one per line, as `Title | Message`.

**Drill mode.** Turn this on in Settings for practice drills. Every alert is titled "DRILL" and starts with "THIS IS A DRILL", and a yellow bar on the home screen reminds you it's on. Turn it off when the drill is over.

**Active alert banner.** After you send an alert, a colored banner at the top of the home screen shows what is active, when you sent it and where. It has a **Send All Clear** button. The banner only appears on the phone that sent the alert. Tap ✕ to dismiss it.

**All Clear stops repeating alerts.** Emergency-priority alerts repeat every 30 seconds until acknowledged. Sending **All Clear** now also tells Pushover to stop any emergency alerts that are still repeating, on every phone.


Use this for non-emergency messages to all staff, e.g. "Staff meeting moved to 3pm."

1. On the home screen, tap **Send announcement**.
2. Type a **Title** (e.g. "Staff meeting moved") and the **Message**.
3. Choose a **Priority**:
   - **Normal:** a regular notification. Use this for most announcements.
   - **High:** gets through quiet hours and can ring as a critical alert. Use this for urgent but non-emergency messages.
   - **Emergency:** repeats until acknowledged. Use the alert codes for real emergencies instead.
4. Press and hold the button until it fills.

Staff receive *"Your Organization: Staff meeting moved"* with your message. If spoken sounds are on, they also hear *"Attention please. A new announcement has been posted."*

## Sending an alert
1. Tap a code. The screen shows the step-by-step instructions staff will receive.
2. Type the **Location** (e.g. "Lobby", "Room 204"). Responders need this.
3. Add **Details** if useful (e.g. "Person in a red jacket heading east").
4. **Press and hold** the colored button for about a second until it fills. Letting go early cancels it, so pocket taps can't send alerts.
5. When the situation is over, send **All Clear**.

The app never contacts 911 or any emergency service. Call emergency services yourself when needed.

## Getting the new step-by-step instructions
Each code now comes with detailed numbered steps. If you set up the app before this update, your phone still has the shorter versions. To get the new ones:
1. Go to **Settings → Alert codes → Load a preset**, choose your preset and tap **Load**. This replaces your codes, so redo any custom changes afterwards.
2. Tap **Use spoken sounds** again if you use them.
3. **Export** the setup again and re-import it on staff phones.

You can edit any instruction: tap the code in Settings and change **Staff instructions**. Put each step on its own line.

## Tip about the home-screen icon
The logo you upload appears inside the app. For it to also be the home-screen icon, upload the logo **before** tapping **Add to Home Screen**. If iPhone still shows the default icon, replace the PNGs in the `icons` folder with your logo (180×180, 192×192 and 512×512) and upload them again to GitHub.
