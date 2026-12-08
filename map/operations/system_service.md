<!-- Generated file — do not edit; regenerated with the SDK. -->

# SystemService — operations

Accessor: `client.system_service` · Source: `akuity/apis/system_service.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.system_service.system_service_get_agent_version

- **Route**: `GET /api/v1/system/agent/version`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_agent_version(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetAgentVersionResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetAgentVersionResponse, SystemServiceGetAgentVersionErrorBody]`
- **Error**: `SystemServiceGetAgentVersionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetAgentVersionResponse` | `akuity/models/akuity_system_v1_get_agent_version_response.py` |
| `SystemServiceGetAgentVersionErrorBody` | `akuity/errors/system_service_get_agent_version_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_get_announcement

- **Route**: `GET /api/v1/announcement`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_announcement(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetAnnouncementResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetAnnouncementResponse, SystemServiceGetAnnouncementErrorBody]`
- **Error**: `SystemServiceGetAnnouncementErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetAnnouncementResponse` | `akuity/models/akuity_system_v1_get_announcement_response.py` |
| `SystemServiceGetAnnouncementErrorBody` | `akuity/errors/system_service_get_announcement_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_get_argo_cd_agent_size_spec

- **Route**: `GET /api/v1/system/cd/agent-size-spec`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_argo_cd_agent_size_spec(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetArgoCdAgentSizeSpecResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetArgoCdAgentSizeSpecResponse, SystemServiceGetArgoCdAgentSizeSpecErrorBody]`
- **Error**: `SystemServiceGetArgoCdAgentSizeSpecErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetArgoCdAgentSizeSpecResponse` | `akuity/models/akuity_system_v1_get_argo_cd_agent_size_spec_response.py` |
| `SystemServiceGetArgoCdAgentSizeSpecErrorBody` | `akuity/errors/system_service_get_argo_cd_agent_size_spec_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_get_kargo_agent_size_spec

- **Route**: `GET /api/v1/system/kargo/agent-size-spec`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_kargo_agent_size_spec(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetKargoAgentSizeSpecResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetKargoAgentSizeSpecResponse, SystemServiceGetKargoAgentSizeSpecErrorBody]`
- **Error**: `SystemServiceGetKargoAgentSizeSpecErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetKargoAgentSizeSpecResponse` | `akuity/models/akuity_system_v1_get_kargo_agent_size_spec_response.py` |
| `SystemServiceGetKargoAgentSizeSpecErrorBody` | `akuity/errors/system_service_get_kargo_agent_size_spec_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_get_settings

- **Route**: `GET /api/v1/system/settings`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_settings(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetSettingsResponse, SystemServiceGetSettingsErrorBody]`
- **Error**: `SystemServiceGetSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetSettingsResponse` | `akuity/models/akuity_system_v1_get_settings_response.py` |
| `SystemServiceGetSettingsErrorBody` | `akuity/errors/system_service_get_settings_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_get_status

- **Route**: `GET /api/v1/system/status`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetStatusResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetStatusResponse, SystemServiceGetStatusErrorBody]`
- **Error**: `SystemServiceGetStatusErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetStatusResponse` | `akuity/models/akuity_system_v1_get_status_response.py` |
| `SystemServiceGetStatusErrorBody` | `akuity/errors/system_service_get_status_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_get_version

- **Route**: `GET /api/v1/system/version`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_get_version(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1GetVersionResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1GetVersionResponse, SystemServiceGetVersionErrorBody]`
- **Error**: `SystemServiceGetVersionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1GetVersionResponse` | `akuity/models/akuity_system_v1_get_version_response.py` |
| `SystemServiceGetVersionErrorBody` | `akuity/errors/system_service_get_version_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_agent_versions

- **Route**: `GET /api/v1/system/agent/versions`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_agent_versions(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListAgentVersionsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListAgentVersionsResponse, SystemServiceListAgentVersionsErrorBody]`
- **Error**: `SystemServiceListAgentVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListAgentVersionsResponse` | `akuity/models/akuity_system_v1_list_agent_versions_response.py` |
| `SystemServiceListAgentVersionsErrorBody` | `akuity/errors/system_service_list_agent_versions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_argo_cd_extensions

- **Route**: `GET /api/v1/system/cd/extensions`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_argo_cd_extensions(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListArgoCdExtensionsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListArgoCdExtensionsResponse, SystemServiceListArgoCdExtensionsErrorBody]`
- **Error**: `SystemServiceListArgoCdExtensionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListArgoCdExtensionsResponse` | `akuity/models/akuity_system_v1_list_argo_cd_extensions_response.py` |
| `SystemServiceListArgoCdExtensionsErrorBody` | `akuity/errors/system_service_list_argo_cd_extensions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_argo_cd_image_upadter_versions

- **Route**: `GET /api/v1/system/image-updater/versions`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_argo_cd_image_upadter_versions(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListArgoCdImageUpadterVersionsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListArgoCdImageUpadterVersionsResponse, SystemServiceListArgoCdImageUpadterVersionsErrorBody]`
- **Error**: `SystemServiceListArgoCdImageUpadterVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListArgoCdImageUpadterVersionsResponse` | `akuity/models/akuity_system_v1_list_argo_cd_image_upadter_versions_response.py` |
| `SystemServiceListArgoCdImageUpadterVersionsErrorBody` | `akuity/errors/system_service_list_argo_cd_image_upadter_versions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_argo_cd_versions

- **Route**: `GET /api/v1/system/cd/versions`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_argo_cd_versions(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListArgoCdVersionsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListArgoCdVersionsResponse, SystemServiceListArgoCdVersionsErrorBody]`
- **Error**: `SystemServiceListArgoCdVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListArgoCdVersionsResponse` | `akuity/models/akuity_system_v1_list_argo_cd_versions_response.py` |
| `SystemServiceListArgoCdVersionsErrorBody` | `akuity/errors/system_service_list_argo_cd_versions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_kargo_versions

- **Route**: `GET /api/v1/system/kargo/versions`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_kargo_versions(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListKargoVersionsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListKargoVersionsResponse, SystemServiceListKargoVersionsErrorBody]`
- **Error**: `SystemServiceListKargoVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListKargoVersionsResponse` | `akuity/models/akuity_system_v1_list_kargo_versions_response.py` |
| `SystemServiceListKargoVersionsErrorBody` | `akuity/errors/system_service_list_kargo_versions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_valid_email_events

- **Route**: `GET /api/v1/system/email/valid-events`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_valid_email_events(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListValidEmailEventsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListValidEmailEventsResponse, SystemServiceListValidEmailEventsErrorBody]`
- **Error**: `SystemServiceListValidEmailEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListValidEmailEventsResponse` | `akuity/models/akuity_system_v1_list_valid_email_events_response.py` |
| `SystemServiceListValidEmailEventsErrorBody` | `akuity/errors/system_service_list_valid_email_events_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.system_service.system_service_list_valid_webhook_events

- **Route**: `GET /api/v1/system/webhook/valid-events`
- **Auth**: `basic_auth`
- **Signature**: `def system_service_list_valid_webhook_events(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuitySystemV1ListValidWebhookEventsResponse`
- **Returns (raw)**: `ApiResult[AkuitySystemV1ListValidWebhookEventsResponse, SystemServiceListValidWebhookEventsErrorBody]`
- **Error**: `SystemServiceListValidWebhookEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuitySystemV1ListValidWebhookEventsResponse` | `akuity/models/akuity_system_v1_list_valid_webhook_events_response.py` |
| `SystemServiceListValidWebhookEventsErrorBody` | `akuity/errors/system_service_list_valid_webhook_events_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

