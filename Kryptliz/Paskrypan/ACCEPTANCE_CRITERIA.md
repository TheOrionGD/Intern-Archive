# Paskrypan - Acceptance Criteria

Current verification status is based on source inspection and manual browser checks. It does not represent a committed automated test suite.

## AC-01 - Landing Page

**Description:** Present Paskrypan features and launch the tool.

- **Preconditions:** `index.html` is opened by a browser or static server.
- **Positive scenario:** The logo, hero, three feature cards, and launch link render.
- **Expected output:** Selecting the launch link opens `src/app.html`.
- **Negative scenario:** A missing asset or stylesheet does not produce the designed layout.
- **Status:** Implemented; manually verified.

## AC-02 - Password Analysis

**Description:** Analyze password length and character diversity.

- **Preconditions:** `src/app.html` and `src/script.js` load successfully.
- **Positive scenarios:**
  - Empty input clears the strength bar and shows “Waiting for input...”.
  - `a1` produces a weak estimate.
  - A 16-character mixed-character value is evaluated by the implemented threshold model.
- **Expected output:** Strength label, entropy value, and crack-time text.
- **Edge cases:** No character class results in zero pool size and zero entropy.
- **Status:** Implemented; automated tests not present.

## AC-03 - Secure Password Generation

**Description:** Generate a password using Web Crypto.

- **Preconditions:** At least one category or an optional keyword is selected.
- **Input conditions:** Length between 12 and 64 from the range control.
- **Positive scenario:** A selected category is guaranteed in the generated value.
- **Negative scenario:** No category or keyword opens an alert and no password is generated.
- **Edge case:** Requested length below 12 is raised to 12.
- **Expected output:** A password placed in the input and session history.
- **Status:** Implemented; automated tests not present.

## AC-04 - Optional Keyword

**Description:** Use keyword-derived SHA-256 bytes to mix generated randomness.

- **Preconditions:** Keyword field contains text.
- **Positive scenario:** A hash is generated and mixed into random values.
- **Edge case:** A keyword longer than the requested length is hashed and does not need to be appended.
- **Status:** Implemented.

## AC-05 - HIBP Breach Lookup

**Description:** Detect a matching suffix in the HIBP range response.

- **Preconditions:** Password length is at least six and network access is available.
- **Positive scenario:** Matching SHA-1 suffix returns an occurrence count.
- **Expected output:** Visible warning with formatted occurrence count.
- **Negative scenarios:** No suffix match or API failure.
- **Expected handling:** No warning for no match; API failure is logged in the console.
- **Status:** Implemented; external response unverified in the repository.

## AC-06 - Copy and Visibility

**Description:** Copy or reveal the current password.

- **Preconditions:** Input contains a password.
- **Positive scenario:** Copy writes the text and temporarily shows “Copied!”.
- **Visibility scenario:** Eye control switches between password and text inputs.
- **Negative scenario:** Empty input leaves copy behavior without a result.
- **Status:** Implemented; browser permissions are unverified.

## AC-07 - Session History

**Description:** Retain only the latest five generated passwords.

- **Preconditions:** Password generation succeeds.
- **Positive scenario:** History shows the latest values, newest first.
- **Edge case:** More than five generated values removes the oldest.
- **Negative scenario:** Reload clears history.
- **Status:** Implemented.

## AC-08 - Responsive Layout

**Description:** Adapt landing and tool layouts to narrow viewports.

- **Preconditions:** Browser viewport is resized.
- **Expected behavior:** Landing collapses below 800 px; tool checkboxes collapse below 600 px.
- **Status:** Implemented in CSS; no automated viewport tests.

## AC-09 - Authentication and Authorization

**Description:** No account or role functionality is required.

- **Expected behavior:** The interface remains accessible to all visitors.
- **Status:** Implemented by omission.
