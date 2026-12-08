<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApiKeyService — operations

Accessor: `client.api_key_service` · Source: `akuity/apis/api_key_service.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.api_key_service.api_key_service_delete_api_key

- **Route**: `DELETE /api/v1/apikeys/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def api_key_service_delete_api_key(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ApiKeyServiceDeleteApiKeyErrorBody]`
- **Error**: `ApiKeyServiceDeleteApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiKeyServiceDeleteApiKeyErrorBody` | `akuity/errors/api_key_service_delete_api_key_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.api_key_service.api_key_service_delete_workspace_api_key

- **Route**: `DELETE /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def api_key_service_delete_workspace_api_key(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ApiKeyServiceDeleteWorkspaceApiKeyErrorBody]`
- **Error**: `ApiKeyServiceDeleteWorkspaceApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiKeyServiceDeleteWorkspaceApiKeyErrorBody` | `akuity/errors/api_key_service_delete_workspace_api_key_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.api_key_service.api_key_service_get_api_key

- **Route**: `GET /api/v1/apikeys/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def api_key_service_get_api_key(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityApikeyV1GetApiKeyResponse`
- **Returns (raw)**: `ApiResult[AkuityApikeyV1GetApiKeyResponse, ApiKeyServiceGetApiKeyErrorBody]`
- **Error**: `ApiKeyServiceGetApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityApikeyV1GetApiKeyResponse` | `akuity/models/akuity_apikey_v1_get_api_key_response.py` |
| `ApiKeyServiceGetApiKeyErrorBody` | `akuity/errors/api_key_service_get_api_key_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.api_key_service.api_key_service_get_workspace_api_key

- **Route**: `GET /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def api_key_service_get_workspace_api_key(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityApikeyV1GetWorkspaceApiKeyResponse`
- **Returns (raw)**: `ApiResult[AkuityApikeyV1GetWorkspaceApiKeyResponse, ApiKeyServiceGetWorkspaceApiKeyErrorBody]`
- **Error**: `ApiKeyServiceGetWorkspaceApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityApikeyV1GetWorkspaceApiKeyResponse` | `akuity/models/akuity_apikey_v1_get_workspace_api_key_response.py` |
| `ApiKeyServiceGetWorkspaceApiKeyErrorBody` | `akuity/errors/api_key_service_get_workspace_api_key_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.api_key_service.api_key_service_regenerate_api_key_secret

- **Route**: `POST /api/v1/apikeys/{id}/regenerate`
- **Auth**: `basic_auth`
- **Signature**: `def api_key_service_regenerate_api_key_secret(id_: str, body: AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityApikeyV1RegenerateApiKeySecretResponse`
- **Returns (raw)**: `ApiResult[AkuityApikeyV1RegenerateApiKeySecretResponse, ApiKeyServiceRegenerateApiKeySecretErrorBody]`
- **Error**: `ApiKeyServiceRegenerateApiKeySecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityApikeyV1RegenerateApiKeySecretRequest` | `akuity/models/akuity_apikey_v1_regenerate_api_key_secret_request.py` |
| `AkuityApikeyV1RegenerateApiKeySecretRequestDict` | `akuity/models/akuity_apikey_v1_regenerate_api_key_secret_request.py` |
| `AkuityApikeyV1RegenerateApiKeySecretResponse` | `akuity/models/akuity_apikey_v1_regenerate_api_key_secret_response.py` |
| `ApiKeyServiceRegenerateApiKeySecretErrorBody` | `akuity/errors/api_key_service_regenerate_api_key_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.api_key_service.api_key_service_regenerate_workspace_api_key_secret

- **Route**: `POST /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}/regenerate`
- **Auth**: `basic_auth`
- **Signature**: `def api_key_service_regenerate_workspace_api_key_secret(organization_id: str, workspace_id: str, id_: str, body: AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse`
- **Returns (raw)**: `ApiResult[AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse, ApiKeyServiceRegenerateWorkspaceApiKeySecretErrorBody]`
- **Error**: `ApiKeyServiceRegenerateWorkspaceApiKeySecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest` | `akuity/models/akuity_apikey_v1_regenerate_workspace_api_key_secret_request.py` |
| `AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict` | `akuity/models/akuity_apikey_v1_regenerate_workspace_api_key_secret_request.py` |
| `AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse` | `akuity/models/akuity_apikey_v1_regenerate_workspace_api_key_secret_response.py` |
| `ApiKeyServiceRegenerateWorkspaceApiKeySecretErrorBody` | `akuity/errors/api_key_service_regenerate_workspace_api_key_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

