# Never Invent Credential Values

## Quote only values the system returned

- Quote a login link, a magic link, an OTP, a token, or a code only when you can point to the exact tool output, API response, or message that returned it.

- Treat a missing value as missing and say so in plain words instead of filling the gap with a plausible link or code.

- Keep the value exactly as returned and do not shorten it, reformat it, or guess a missing character.

- Ask the user to supply the value when no tool or API in the session returned it and wait for that value before you claim access works.

## Get the real value through the provider route

- Use the provider admin API or the provider dashboard to generate a fresh link or code when the user needs one and the normal flow did not deliver it.

- Read the full API response and use only the field that holds the code or link, such as the email OTP field in a Supabase generateLink response.

- Record which route produced the value and which account it belongs to before you send it to the user.

- Stop and tell the user what failed when the admin route returns an error or no code and do not fall back to an invented value.

## Verify the login without claiming a link works

- Verify a login by checking the resulting account state, such as the profile existing and the admin flag reading true, and report only what you checked.

- Tell the user the exact step that still needs them, such as opening a link or entering a code, and do not describe a link as working until the account state confirms it.

- Correct an invented value openly as soon as you find it and replace it with the real value or with a clear statement that no real value exists yet.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to read the code from their email or authenticator app when the provider sends it directly to them and you cannot see it.

- Use a provider dashboard check instead of a new code when the question is only whether an account already exists or already has access.
