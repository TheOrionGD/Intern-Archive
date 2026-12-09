# Paskrypan - API Documentation

## API Overview

Paskrypan has no application-owned backend API. The only HTTP integration is the external Have I Been Pwned Pwned Passwords range endpoint.

Related implementation: [src/script.js](src/script.js).

## Base URL

```text
https://api.pwnedpasswords.com
```

## API Versioning

No application API version exists. The Pwned Passwords range endpoint is accessed directly.

## Authentication

No authentication is implemented in Paskrypan.

The HIBP endpoint call does not include an API key in the repository.

## Endpoint

### Get Hash-Range Suffixes

```http
GET /range/{sha1Prefix}
```

## Path Parameters

| Parameter | Required | Type | Description |
|---|---|---|---|
| `sha1Prefix` | Yes | String | First five uppercase hexadecimal characters of the password SHA-1 hash |

## Request Headers

No custom request headers are set by `script.js`. The browser creates standard fetch headers.

## Request Body

No request body is used.

## Response

The endpoint returns plain text. Each non-empty line has the following format:

```text
{40-character-remaining-SHA1-suffix}:{occurrence-count}
```

Paskrypan compares the returned suffix against the remaining local SHA-1 suffix.

## Status Codes

| Status | Verified handling |
|---|---|
| 200 | Parse response text and search for the suffix |
| Non-200 | Throw `API Error`; catch logs to the console |
| Network failure | Catch and log to the browser console |

The repository does not define a custom error response format.

## Validation

The password check runs only when the input length is at least six characters. The SHA-1 hash is split into:

- Prefix: characters 1–5
- Suffix: characters 6–40

## Authorization

No authorization is implemented.

## Rate Limits

No rate-limit handling or published limit configuration is implemented in the repository.

## Example Request

For a password whose SHA-1 hash starts with `5BAA6`, the application sends:

```text
https://api.pwnedpasswords.com/range/5BAA6
```

This example is illustrative of the implementation and does not claim a real password or hash value.

## Example Response Handling

```text
751E...:42
FFE2...:9
```

If Paskrypan's remaining suffix equals a returned first field, it displays:

```text
Warning! This password has been seen 42 times in data breaches.
```

The exact count is returned by HIBP and formatted with `toLocaleString()`.

## Webhooks

No webhooks are implemented.
