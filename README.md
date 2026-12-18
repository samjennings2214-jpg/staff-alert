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

## Spoken announcements (custom sounds)
Each code can play a spoken announcement, e.g. "Attention. Lockdown. Lockdown. Lockdown.", instead of a siren.

1. **Make the audio.** Record it in Voice Memos or use a text-to-speech website. Save it as an **MP3 under 30 seconds and 500 KB**. Short and clear works best.
2. **Upload it to Pushover.** On pushover.net, find **Custom Sounds** on your dashboard, upload the file and give it a short name, e.g. `lockdown`.
3. **Use it in the app.** Go to **Settings → Alert codes**, tap the code, set **Sound** to **Custom sound (announcement)…** and type the same name. Tap **Save**.
4. **Test it.** Send the code with your phone on silent. With critical alerts on, it plays aloud. Emergency codes repeat it every 30 seconds until someone taps **Acknowledge**.

Custom sounds are uploaded to a Pushover account. Before relying on them for a whole group, test with one other staff member's phone. If they hear the normal Pushover sound instead of your announcement, upload the same files, with the same names, to their Pushover account too.

## Sending an alert
Tap a code, optionally add the location and details, then **press and hold** the colored button for about a second. The hold prevents accidental sends. Use **All Clear** when the situation is over.

## Tip about the home-screen icon
The logo you upload appears inside the app. For it to also be the home-screen icon, upload the logo **before** tapping **Add to Home Screen**. If iPhone still shows the default icon, replace the PNGs in the `icons` folder with your logo (180×180, 192×192 and 512×512) and upload them again to GitHub.
