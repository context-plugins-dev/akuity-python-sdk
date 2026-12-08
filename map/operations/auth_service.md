<!-- Generated file — do not edit; regenerated with the SDK. -->

# AuthService — operations

Accessor: `client.auth_service` · Source: `akuity/apis/auth_service.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.auth_service.auth_service_get_device_code

- **Route**: `GET /api/v1/auth/device-code`
- **Auth**: `basic_auth`
- **Signature**: `def auth_service_get_device_code(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuityAuthV1GetDeviceCodeResponse`
- **Returns (raw)**: `ApiResult[AkuityAuthV1GetDeviceCodeResponse, AuthServiceGetDeviceCodeErrorBody]`
- **Error**: `AuthServiceGetDeviceCodeErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityAuthV1GetDeviceCodeResponse` | `akuity/models/akuity_auth_v1_get_device_code_response.py` |
| `AuthServiceGetDeviceCodeErrorBody` | `akuity/errors/auth_service_get_device_code_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.auth_service.auth_service_get_device_token

- **Route**: `POST /api/v1/auth/device-token`
- **Auth**: `basic_auth`
- **Signature**: `def auth_service_get_device_token(body: AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityAuthV1GetDeviceTokenResponse`
- **Returns (raw)**: `ApiResult[AkuityAuthV1GetDeviceTokenResponse, AuthServiceGetDeviceTokenErrorBody]`
- **Error**: `AuthServiceGetDeviceTokenErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityAuthV1GetDeviceTokenRequest` | `akuity/models/akuity_auth_v1_get_device_token_request.py` |
| `AkuityAuthV1GetDeviceTokenRequestDict` | `akuity/models/akuity_auth_v1_get_device_token_request.py` |
| `AkuityAuthV1GetDeviceTokenResponse` | `akuity/models/akuity_auth_v1_get_device_token_response.py` |
| `AuthServiceGetDeviceTokenErrorBody` | `akuity/errors/auth_service_get_device_token_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.auth_service.auth_service_get_oidc_provider_details

- **Route**: `GET /api/v1/oidc/provider-details`
- **Auth**: `basic_auth`
- **Signature**: `def auth_service_get_oidc_provider_details(*, discovery_url: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `discovery_url` — query `discoveryUrl`
- **Returns (parsed)**: `AkuityAuthV1GetOidcProviderDetailsResponse`
- **Returns (raw)**: `ApiResult[AkuityAuthV1GetOidcProviderDetailsResponse, AuthServiceGetOidcProviderDetailsErrorBody]`
- **Error**: `AuthServiceGetOidcProviderDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityAuthV1GetOidcProviderDetailsResponse` | `akuity/models/akuity_auth_v1_get_oidc_provider_details_response.py` |
| `AuthServiceGetOidcProviderDetailsErrorBody` | `akuity/errors/auth_service_get_oidc_provider_details_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.auth_service.auth_service_refresh_access_token

- **Route**: `POST /api/v1/auth/refresh-token`
- **Auth**: `basic_auth`
- **Signature**: `def auth_service_refresh_access_token(body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AuthServiceRefreshAccessTokenErrorBody]`
- **Error**: `AuthServiceRefreshAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthServiceRefreshAccessTokenErrorBody` | `akuity/errors/auth_service_refresh_access_token_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

