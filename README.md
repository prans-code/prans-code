<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/banner-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Prangon Sarwar. I ask a question, then build the thing that answers it. A climber on a line chart whose nine points are climbing holds, one for each project below.">
</picture>

I'm a marketing and data graduate of IBA, University of Dhaka. I like to build interesting stuff, and most of it starts with a question, uses public data and keeps itself up to date. Here are nine of those questions, one for each hold on the wall. Seven have something you can open right now.

<a href="https://www.linkedin.com/in/prangon-sarwar/"><img src="assets/badge-linkedin.svg" alt="LinkedIn"></a>
<a href="mailto:prangonsarwar@gmail.com"><img src="assets/badge-email.svg" alt="Email"></a>

<!-- PROJECTS:START (built by scripts/build_projects.py; edit projects.json, not this part) -->

## Dashboards that keep themselves up to date

<table>
<tr>
<td width="50%" valign="top">
<a href="https://bangladesh-lng-dependence.vercel.app/"><img src="assets/lng.png" width="100%" alt="Bangladesh LNG Ledger: in 2026, emergency gas cost Bangladesh Tk 670 extra for every person in the country, beside a map of the shipping routes"></a>
<h3>Bangladesh LNG Ledger</h3>
<b>What did the 2026 gas crisis cost each of us?</b><br>
About Tk 670 a person. Six models on public data follow Bangladesh's gas imports, from the price of each cargo to the subsidy and the trade link with the US. It began as my BBA internship report.
<br><br>
<a href="https://bangladesh-lng-dependence.vercel.app/"><b>Open the dashboard</b></a> · <a href="https://github.com/prans-code/bangladesh-lng-dependence">Code</a> &nbsp;<img src="https://img.shields.io/github/last-commit/prans-code/bangladesh-lng-dependence?label=updated&style=flat-square&labelColor=111210&color=4d7c0f" align="top" alt="When it was last updated"><br><sub>Python · Jupyter · new prices monthly</sub>
</td>
<td width="50%" valign="top">
<a href="https://spotify-social-listening-demo.vercel.app/"><img src="assets/sentiment.png" width="100%" alt="Public Sentiment Monitor: people are split about Spotify, 34% positive, 31% neutral and 35% negative"></a>
<h3>Public Sentiment Monitor</h3>
<b>Does the mood online follow real events?</b><br>
Collects public posts from Bluesky and YouTube about Spotify, Netflix and Apple Music, has an AI label how people feel, then flags the days when the talk jumps and the likely cause.
<br><br>
<a href="https://spotify-social-listening-demo.vercel.app/"><b>Open the dashboard</b></a> · <a href="https://github.com/prans-code/spotify-social-listening-demo">Code</a> &nbsp;<img src="https://img.shields.io/github/last-commit/prans-code/spotify-social-listening-demo?label=updated&style=flat-square&labelColor=111210&color=4d7c0f" align="top" alt="When it was last updated"><br><sub>Python · Gemini · new posts daily</sub>
</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://avatar3-boxoffice.vercel.app/"><img src="assets/film.png" width="100%" alt="Dashboard headline: I forecast Avatar 3&#x27;s opening before release. Then it opened."></a>
<h3>Film opening forecast</h3>
<b>Can you call a film's opening before release?</b><br>
I tried with Avatar: Fire and Ash. My main figures ran from $139M to $269M, and it opened at $89M. The page shows why I missed, and now forecasts upcoming films every Monday.
<br><br>
<a href="https://avatar3-boxoffice.vercel.app/"><b>Open the dashboard</b></a> · <a href="https://github.com/prans-code/avatar3-boxoffice">Code</a> &nbsp;<img src="https://img.shields.io/github/last-commit/prans-code/avatar3-boxoffice?label=updated&style=flat-square&labelColor=111210&color=4d7c0f" align="top" alt="When it was last updated"><br><sub>Python · LightGBM · new forecasts weekly</sub>
</td>
<td width="50%" valign="top">
<a href="https://la-crime-prediction-perceptron-mach.vercel.app/"><img src="assets/la-crime.png" width="100%" alt="Dashboard headline: can a simple model tell serious crime records from the rest?"></a>
<h3>LA crime records</h3>
<b>Can a simple model spot a serious crime record?</b><br>
Partly. On a million police records the simplest model scores 0.82 and the best 0.91, where 0.5 is a coin toss. The page also shows who the mistakes fall on, and what this data can't tell you.
<br><br>
<a href="https://la-crime-prediction-perceptron-mach.vercel.app/"><b>Open the dashboard</b></a> · <a href="https://github.com/prans-code/la-crime-prediction-perceptron-machine">Code</a> &nbsp;<img src="https://img.shields.io/github/last-commit/prans-code/la-crime-prediction-perceptron-machine?label=updated&style=flat-square&labelColor=111210&color=4d7c0f" align="top" alt="When it was last updated"><br><sub>Python · scikit-learn · TensorFlow · retrained weekly</sub>
</td>
</tr>
</table>

## Apps and tools

<table>
<tr>
<td width="50%" valign="top">
<a href="https://send-iota-six.vercel.app"><img src="assets/send.png" width="100%" alt="Three screens of the Send app: the home screen, a week&#x27;s training plan and the hang timer"></a>
<h3>Send</h3>
<b>Should I climb hard today?</b><br>
A bouldering training app for the phone. A quick check-in scores how ready your body and fingers are, then plans your week. It also logs climbs and estimates a meal's macros from a photo. Works offline.
<br><br>
<a href="https://send-iota-six.vercel.app"><b>Open the app</b></a><br><sub>JavaScript · Supabase · Gemini</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/prans-code/glance"><img src="assets/glance.png" width="100%" alt="Drawing of Glance&#x27;s strip above a message box: usage so far, a choice of model size, and the reason for the pick"></a>
<h3>Glance</h3>
<b>Which AI model does this message need?</b><br>
My add-on for Claude Code. It says in plain words how much of your limit is used, picks a model for each message, tells you why, and learns when you disagree.
<br><br>
<a href="https://github.com/prans-code/glance"><b>See the code</b></a><br><sub>TypeScript · Claude Code</sub>
</td>
</tr>
</table>

## Made together

<table>
<tr>
<td colspan="2" valign="top">
<a href="https://github.com/rrraiyan/youtube-autopilot"><img src="assets/autopilot.png" width="100%" alt="Drawing of the steps: idea, script, voices, pictures, video, your OK"></a>
<h3>YouTube Autopilot</h3>
<b>Can one idea become a finished video?</b><br>
Give it a topic and it writes, voices, draws and edits a video with Shorts. My part is the engine for drama and comedy series with a fixed cast, and the dashboard that runs it all from a phone. Nothing is posted until a person approves it.
<br><br>
<a href="https://github.com/rrraiyan/youtube-autopilot"><b>See the code</b></a><br><sub>With <a href="https://github.com/rrraiyan">Raiyan Razi Rahman</a><br>Python · Cloudflare Workers</sub>
</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://tripmate-agent.onrender.com"><img src="assets/tripmate.png" width="100%" alt="TripMate&#x27;s start page: where are we going?"></a>
<h3>TripMate</h3>
<b>What would that trip really take?</b><br>
An AI travel agent with seven tools for visas, weather, flights, hotels, places and more. The budget is worked out in code, not guessed.
<br><br>
<a href="https://tripmate-agent.onrender.com"><b>Plan a trip</b></a> · <a href="https://github.com/rrraiyan/tripmate-agent">Code</a><br><sub>With Shahad Islam Mugdho and <a href="https://github.com/rrraiyan">Raiyan Razi Rahman</a><br>Node.js · LangChain · Gemini · takes a minute to wake up</sub>
</td>
<td width="50%" valign="top">
<a href="https://gre-practice-centre.vercel.app/"><img src="assets/gre.png" width="100%" alt="GRE Practice Centre home page with three practice tests, a randomized test and practice by topic"></a>
<h3>GRE Practice Centre</h3>
<b>Am I ready for the GRE?</b><br>
Free, full-length, timed tests in the current shorter format. The second section gets harder or easier with your score, as in the real exam.
<br><br>
<a href="https://gre-practice-centre.vercel.app/"><b>Take a test</b></a> · <a href="https://github.com/prans-code/gre-practice-centre">Code</a><br><sub>With <a href="https://github.com/rrraiyan">Raiyan Razi Rahman</a><br>JavaScript · Python · Supabase</sub>
</td>
</tr>
</table>

<!-- PROJECTS:END -->

## What I'm curious about

Computational social science, energy economics, forecasting and how to test it, and AI tools cheap enough to trust and check.

<sub>Python · JavaScript · Jupyter · GitHub Actions · Vercel · Cloudflare Workers · Supabase</sub>
