# Photo Text and Live Site Check

## Transcribe the text before you change a photo

- Open the source photo with `muse.read` before you enhance it or regenerate it.

- Write down every word on a sign or label exactly as it appears and count the letters in each word.

- Treat a cropped or unclear photo as a reason to ask for a clearer copy and never guess a missing letter.

- Keep the real photo as the reference and use it when a generated version adds or drops a letter.

## Compare the new image with the source

- Open the new image with `muse.read` and read its text letter by letter against the transcription.

- Discard a version that adds a letter or drops a letter or changes a word and return to the real photo.

- Show the user only a version whose text matches the source exactly.

- Tell the user in one short sentence what you changed and what you kept unchanged.

## Deploy and verify only the live URL

- Deploy the site and record the exact live URL you will show the user.

- Open that exact live URL with `browser.browse` and check the fix there.

- Never treat a local build folder or a test copy as proof that the live site is fixed.

- Show the user only after the live URL shows the fix and say which URL you checked.

## Available connectors

- [Vercel](/opt/hatch/connectors/vercel/CONNECTOR.md) for deploying a site and checking its deployments.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for a clearer photo when the text in the source is too small to read with confidence.

- Use the original photo unchanged when an enhancement keeps inventing text.