<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomRoleService — operations

Accessor: `client.custom_role_service` · Source: `akuity/apis/custom_role_service.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_role_service.custom_role_service_create_custom_role

- **Route**: `POST /api/v1/customroles`
- **Auth**: `basic_auth`
- **Signature**: `def custom_role_service_create_custom_role(body: AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityCustomroleV1CreateCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityCustomroleV1CreateCustomRoleResponse, CustomRoleServiceCreateCustomRoleErrorBody]`
- **Error**: `CustomRoleServiceCreateCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityCustomroleV1CreateCustomRoleRequest` | `akuity/models/akuity_customrole_v1_create_custom_role_request.py` |
| `AkuityCustomroleV1CreateCustomRoleRequestDict` | `akuity/models/akuity_customrole_v1_create_custom_role_request.py` |
| `AkuityCustomroleV1CreateCustomRoleResponse` | `akuity/models/akuity_customrole_v1_create_custom_role_response.py` |
| `CustomRoleServiceCreateCustomRoleErrorBody` | `akuity/errors/custom_role_service_create_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.custom_role_service.custom_role_service_delete_custom_role

- **Route**: `DELETE /api/v1/customroles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def custom_role_service_delete_custom_role(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CustomRoleServiceDeleteCustomRoleErrorBody]`
- **Error**: `CustomRoleServiceDeleteCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomRoleServiceDeleteCustomRoleErrorBody` | `akuity/errors/custom_role_service_delete_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.custom_role_service.custom_role_service_get_custom_role

- **Route**: `GET /api/v1/customroles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def custom_role_service_get_custom_role(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityCustomroleV1GetCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityCustomroleV1GetCustomRoleResponse, CustomRoleServiceGetCustomRoleErrorBody]`
- **Error**: `CustomRoleServiceGetCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityCustomroleV1GetCustomRoleResponse` | `akuity/models/akuity_customrole_v1_get_custom_role_response.py` |
| `CustomRoleServiceGetCustomRoleErrorBody` | `akuity/errors/custom_role_service_get_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.custom_role_service.custom_role_service_list_custom_roles

- **Route**: `GET /api/v1/customroles`
- **Auth**: `basic_auth`
- **Signature**: `def custom_role_service_list_custom_roles(*, organization_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `organization_id` — query `organizationId`
- **Returns (parsed)**: `AkuityCustomroleV1ListCustomRolesResponse`
- **Returns (raw)**: `ApiResult[AkuityCustomroleV1ListCustomRolesResponse, CustomRoleServiceListCustomRolesErrorBody]`
- **Error**: `CustomRoleServiceListCustomRolesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityCustomroleV1ListCustomRolesResponse` | `akuity/models/akuity_customrole_v1_list_custom_roles_response.py` |
| `CustomRoleServiceListCustomRolesErrorBody` | `akuity/errors/custom_role_service_list_custom_roles_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.custom_role_service.custom_role_service_update_custom_role

- **Route**: `PATCH /api/v1/customroles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def custom_role_service_update_custom_role(id_: str, body: AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityCustomroleV1UpdateCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityCustomroleV1UpdateCustomRoleResponse, CustomRoleServiceUpdateCustomRoleErrorBody]`
- **Error**: `CustomRoleServiceUpdateCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityCustomroleV1UpdateCustomRoleRequest` | `akuity/models/akuity_customrole_v1_update_custom_role_request.py` |
| `AkuityCustomroleV1UpdateCustomRoleRequestDict` | `akuity/models/akuity_customrole_v1_update_custom_role_request.py` |
| `AkuityCustomroleV1UpdateCustomRoleResponse` | `akuity/models/akuity_customrole_v1_update_custom_role_response.py` |
| `CustomRoleServiceUpdateCustomRoleErrorBody` | `akuity/errors/custom_role_service_update_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

