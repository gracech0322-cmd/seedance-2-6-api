# Seedance 2.6 API Guide & Examples for SeeGen AI

Build a text-to-video or image-to-video workflow with the [SeeGen AI API](https://seegen.ai/api-docs/?utm_source=git&utm_campaign=sd26). Both clips below were generated with **Seedance 2.6** (`sd2.6`). The Python, Node.js and cURL quickstart also supports Flash.

[Try the generator](https://seegen.ai/seedance-2-6/?utm_source=git&utm_campaign=sd26) · [Get an API key](https://seegen.ai/account/?utm_source=git&utm_campaign=sd26) · [API reference & pricing](https://seegen.ai/api-docs/?utm_source=git&utm_campaign=sd26)

## One station, two styles

### 01 · Platform Ambush — text to video

https://github.com/user-attachments/assets/b79504d9-701b-4810-bdb9-89fd23d9adfc

**Seedance 2.6 · 6s · 720p** · [Request JSON](examples/agent.json) · [Original MP4](media/agent.mp4)

The camera starts behind the agent and swings to the side as she dodges a punch. Watch how the passing train fills the background as the camera settles on her face. The prompt describes the camera’s path in relation to the action, without timestamps.

<details>
<summary>Read the original text-to-video prompt</summary>

A continuous cinematic tracking shot on a nearly empty European railway platform at night. A female intelligence agent with short dark hair and a charcoal trench coat walks briskly forward. The camera follows closely behind her at shoulder height.

A man in a black jacket approaches from the opposite direction and suddenly throws a punch. She instinctively slips sideways. The camera swings around them into a dynamic side view, maintaining clear spatial continuity.

She redirects his momentum and throws him onto the platform. The camera dips naturally with the movement, then rises into an intimate close-up of her face.

A silver train rushes past behind her, sending her hair and coat fluttering violently. She turns her head slightly, breathing heavily but remaining composed.

Grounded physical choreography, realistic body weight and momentum, authentic handheld cinematography, practical station lighting, muted colors, subtle 35mm film grain, natural skin texture, restrained cinematic contrast. Real-time action, one uninterrupted take, no slow motion, no exaggerated movements.

</details>

### 02 · Midnight Duel — image to video

https://github.com/user-attachments/assets/53a1208b-d6ba-4a4d-a079-f03a1980bd3c

**Seedance 2.6 · 10s · 720p** · [Request JSON](examples/duel.json) · [Original MP4](media/duel.mp4)

The opening image establishes the silver hair, red scarf and station lighting. The prompt divides the action into four beats, from the close-up to the final exchange.

[![Opening frame of the swordswoman beside a passing train](media/duel-input.jpg)](media/duel-input.jpg)

<details>
<summary>Read the original image-to-video prompt with timestamps</summary>

A spectacular Japanese anime action sequence set on an abandoned railway platform at midnight, under heavy rain. A high-speed train races past in the background, its illuminated windows creating streaks of light across the scene.

A beautiful young female swordswoman with long flowing silver-white hair, wearing a fitted black combat uniform and a crimson scarf, faces a mysterious black-haired male swordsman wearing a dark navy cloak. Both wield Japanese katanas.

0–2s: Extreme close-up of the female swordswoman's intense blue eyes. Raindrops slide down her face. Her hand tightens around the sword handle. Suddenly, she launches forward at explosive speed, sending water bursting beneath her feet.

2–5s: The camera tracks alongside her at ground level. The two swordsmen collide in the middle of the platform, exchanging a rapid series of powerful sword strikes and precise parries. Bright orange sparks explode with every blade collision. Their hair and clothing react violently to the movement.

5–8s: The camera rotates 180 degrees around the fighters as the woman ducks beneath a horizontal slash, pivots gracefully and delivers a powerful counterattack. A brilliant crescent-shaped blue energy trail follows her blade, splitting the falling rain and sending a massive wave of water across the platform.

8–10s: Both fighters dash past each other in a final lightning-fast exchange. A brief moment of complete silence. The woman slowly straightens her body, her crimson scarf flowing in the wind. Behind her, a metal pillar splits diagonally and collapses as the train disappears into the darkness.

Premium hand-drawn 2D Japanese theatrical anime, sophisticated character design, sharp expressive linework, detailed cel shading, fluid sakuga animation, dynamic perspective distortion, dramatic foreshortening, carefully timed impact frames, cinematic speed ramps, hand-drawn motion smears, realistic weight and momentum, deep midnight blues contrasted with vivid crimson and electric blue.

Powerful sword clashes, rushing wind, heavy rainfall, thunderous train sounds and an intense orchestral soundtrack. No dialogue, no subtitles, no watermark.

</details>

### Run the two examples

After [setting your API key](#quickstart), choose a command below. The request templates use the supplied prompts and match the clips’ duration and resolution. Each run generates a new take.

- **Platform Ambush** · Run `python3 generate.py --submit examples/agent.json` (384 credits).
- **Midnight Duel** · Upload [the opening image](media/duel-input.jpg) to SeeGen. Replace `REPLACE_IMAGE_URL` in [duel.json](examples/duel.json) with its approved asset URI or a publicly accessible image URL. Run `python3 generate.py --submit examples/duel.json` (640 credits).

## Try the API with 200 credits

New users can register on [SeeGen AI](https://seegen.ai/?utm_source=git&utm_campaign=sd26) and join its official Discord community to receive **200 trial credits**. Check your balance before submitting a job.

The [Flash quickstart](examples/flash.json) runs the same six-second agent prompt on `sd2.6-flash` for **156 credits** at the rates below. The shortest standard Seedance 2.6 text-to-video job costs **256 credits** (4 seconds at 720p). Choose Flash to stay within the trial balance.

## Quickstart

Download this repository and open a terminal in its root directory. In Bash, enter your API key at the hidden prompt. Keep the key on your server and out of Git, browser code and screenshots.

```bash
read -rsp "SeeGen API key: " SEEGEN_API_KEY
export SEEGEN_API_KEY
echo
curl -fsS -H "Authorization: Bearer $SEEGEN_API_KEY" https://seegen.ai/api/v1/account/credits
```

**Choose one** of the following methods. Each submission creates a separate billable job.

### Python 3.9+

```bash
python3 generate.py --submit examples/flash.json
```

### JavaScript · Node.js 20+

```bash
node generate.mjs --submit examples/flash.json
```

Both scripts print the task ID immediately, then check every five seconds for up to 120 attempts. On success they print the credit usage and video URL. Save the video before sharing the result.

### cURL

```bash
curl -fsS https://seegen.ai/api/v1/jobs/createTask \
  -H "Authorization: Bearer $SEEGEN_API_KEY" \
  -H "Content-Type: application/json" \
  --data-binary @examples/flash.json
```

Copy the returned `taskId` into the command below. Repeat this GET request every five seconds until the status is `COMPLETED` or `FAILED`.

```bash
TASK_ID='paste-task-id-here'
curl -fsSG https://seegen.ai/api/v1/jobs/queryTask \
  -H "Authorization: Bearer $SEEGEN_API_KEY" \
  --data-urlencode "taskId=$TASK_ID"
```

On success, open `output[0].url`. On failure, inspect `error`. If polling stops, resume the same job with `python3 generate.py --task-id YOUR_TASK_ID` or `node generate.mjs --task-id YOUR_TASK_ID`. A local timeout does not cancel a job.

## Seedance 2.6 vs. Seedance 2.6 Flash

| SeeGen model ID | Duration | Native output | Max references (images / videos / audio) |
|---|---|---|---|
| `sd2.6` | 4–30 s | 720p, 1080p, 4K | 30 / 10 / 10 |
| `sd2.6-flash` | 4–30 s | 720p, 1080p | 10 / 5 / 5 |

### API pricing in credits

Rates below apply to requests without video input. Check [live SeeGen pricing](https://seegen.ai/api-docs/?utm_source=git&utm_campaign=sd26) before running a batch.

| Model | 720p / second | 1080p / second | 4K / second | 5 s at 720p |
|---|---:|---:|---:|---:|
| Flash | 26 | 52 | — | 130 |
| Standard | 64 | 160 | 256 | 320 |

The six-second agent shot costs **960 credits** at standard 1080p. For native 4K, change `outputResolution` to `"4k"` in [agent.json](examples/agent.json). Six seconds cost **1,536 credits**. Keep `resolution` at `"1280x720"` for 16:9 framing. It controls the aspect ratio separately from output quality.

Video inputs use a different rate applied to both output and billable input seconds. Round each input clip up to whole seconds, sum them, then apply a minimum of two-thirds of output duration rounded up. For example, editing one 5-second clip at standard 720p costs 48 × (5 + 5) = **480 credits**.

## Work with your own media

Copy a template, replace every `REPLACE_` value, then pass the file to either script with `--submit`. These four templates use standard Seedance 2.6.

| Goal | Template | What to supply |
|---|---|---|
| Animate a photo | [Image to video](examples/duel.json) | One accessible image URL or approved asset URI. The image sets the opening frame. |
| Combine two references | [Multi-reference](examples/references.json) | The swordswoman in Image 1 and a platform in Image 2. Their order matches the prompt. |
| Change the coat to burgundy | [Video editing](examples/edit.json) | Upload the agent clip. The first video sets the output duration (4–30 s). |
| Follow the agent | [Video extension](examples/extend.json) | Use the agent clip as Video 1. The example requests five seconds of new footage. |

### Uploads and real-person references

Use media you have permission to process. Images and videos of real people require review before use.

1. Follow the [SeeGen Assets instructions](https://seegen.ai/api-docs/?utm_source=git&utm_campaign=sd26) to upload through `POST /api/v1/assets/upload`.
2. Check `GET /api/v1/assets/status` until the supplier status is `ACTIVE`. If a separate content review applies, proceed only when it permits use (`ALLOW` or `DISABLED`).
3. Copy the entire returned `asset://` URI into the template. Video inputs require uploaded assets. A public MP4 link, including the previous job’s output URL, cannot go directly into `videoUrls`.

### Reference controls

- Set `videoInputMode` to `"reference"` and choose an explicit aspect ratio. For vertical video use `"720x1280"`.
- Use `urls` for images, `videoUrls` for video assets and `audioUrls` for audio. Audio can be the only reference. Total video and total audio are each capped at 30 seconds per request.
- Omit `mode` for ordinary reference generation. Use `"edit"` to modify Video 1 or `"extend"` to continue one to three clips in sequence.
- Set `generateAudio` to `false` for silent output.

## Troubleshooting

| Symptom | Next step |
|---|---|
| Authentication fails | Check that the API key is exported in the same terminal as the script. |
| Insufficient credits | Check model, duration, output tier and video inputs. The trial example uses Flash at 720p. |
| An upload is rejected | Check the asset URI and both review statuses. Use an approved replacement if necessary. |
| Connection drops during submission | Check your SeeGen job history before retrying to avoid duplicate charges. |
| The video looks cropped | Check the opening frame’s aspect ratio in image mode or the explicit ratio in reference mode. |

For account-specific limits, current rates and full request schemas, see the [SeeGen API documentation](https://seegen.ai/api-docs/?utm_source=git&utm_campaign=sd26).
