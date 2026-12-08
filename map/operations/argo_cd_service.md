<!-- Generated file — do not edit; regenerated with the SDK. -->

# ArgoCdService — operations

Accessor: `client.argo_cd_service` · Source: `akuity/apis/argo_cd_service.py` · 155 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.argo_cd_service.argo_cd_service_addon_marketplace_install

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_addon_marketplace_install(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1AddonMarketplaceInstallResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1AddonMarketplaceInstallResponse, ArgoCdServiceAddonMarketplaceInstallErrorBody]`
- **Error**: `ArgoCdServiceAddonMarketplaceInstallErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1AddonMarketplaceInstallRequest` | `akuity/models/akuity_argocd_v1_addon_marketplace_install_request.py` |
| `AkuityArgocdV1AddonMarketplaceInstallRequestDict` | `akuity/models/akuity_argocd_v1_addon_marketplace_install_request.py` |
| `AkuityArgocdV1AddonMarketplaceInstallResponse` | `akuity/models/akuity_argocd_v1_addon_marketplace_install_response.py` |
| `ArgoCdServiceAddonMarketplaceInstallErrorBody` | `akuity/errors/argo_cd_service_addon_marketplace_install_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_addon_marketplace_install_1

- **Route**: `POST /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_addon_marketplace_install_1(organization_id: str, instance_id: str, body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1AddonMarketplaceInstallResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1AddonMarketplaceInstallResponse, ArgoCdServiceAddonMarketplaceInstall1ErrorBody]`
- **Error**: `ArgoCdServiceAddonMarketplaceInstall1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1AddonMarketplaceInstallRequest` | `akuity/models/akuity_argocd_v1_addon_marketplace_install_request.py` |
| `AkuityArgocdV1AddonMarketplaceInstallRequestDict` | `akuity/models/akuity_argocd_v1_addon_marketplace_install_request.py` |
| `AkuityArgocdV1AddonMarketplaceInstallResponse` | `akuity/models/akuity_argocd_v1_addon_marketplace_install_response.py` |
| `ArgoCdServiceAddonMarketplaceInstall1ErrorBody` | `akuity/errors/argo_cd_service_addon_marketplace_install1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_apply_instance

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{id}/apply`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_apply_instance(organization_id: str, id_: str, body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceApplyInstanceErrorBody]`
- **Error**: `ArgoCdServiceApplyInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ApplyInstanceRequest` | `akuity/models/akuity_argocd_v1_apply_instance_request.py` |
| `AkuityArgocdV1ApplyInstanceRequestDict` | `akuity/models/akuity_argocd_v1_apply_instance_request.py` |
| `ArgoCdServiceApplyInstanceErrorBody` | `akuity/errors/argo_cd_service_apply_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_apply_instance_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/apply`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_apply_instance_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceApplyInstance1ErrorBody]`
- **Error**: `ArgoCdServiceApplyInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ApplyInstanceRequest` | `akuity/models/akuity_argocd_v1_apply_instance_request.py` |
| `AkuityArgocdV1ApplyInstanceRequestDict` | `akuity/models/akuity_argocd_v1_apply_instance_request.py` |
| `ArgoCdServiceApplyInstance1ErrorBody` | `akuity/errors/argo_cd_service_apply_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_clear_addon_status_source_history

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}/clear-operation-history`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_clear_addon_status_source_history(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1ClearAddonStatusSourceHistoryResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ClearAddonStatusSourceHistoryResponse, ArgoCdServiceClearAddonStatusSourceHistoryErrorBody]`
- **Error**: `ArgoCdServiceClearAddonStatusSourceHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ClearAddonStatusSourceHistoryRequest` | `akuity/models/akuity_argocd_v1_clear_addon_status_source_history_request.py` |
| `AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict` | `akuity/models/akuity_argocd_v1_clear_addon_status_source_history_request.py` |
| `AkuityArgocdV1ClearAddonStatusSourceHistoryResponse` | `akuity/models/akuity_argocd_v1_clear_addon_status_source_history_response.py` |
| `ArgoCdServiceClearAddonStatusSourceHistoryErrorBody` | `akuity/errors/argo_cd_service_clear_addon_status_source_history_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_clear_addon_status_source_history_1

- **Route**: `PATCH /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}/clear-operation-history`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_clear_addon_status_source_history_1(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1ClearAddonStatusSourceHistoryResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ClearAddonStatusSourceHistoryResponse, ArgoCdServiceClearAddonStatusSourceHistory1ErrorBody]`
- **Error**: `ArgoCdServiceClearAddonStatusSourceHistory1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ClearAddonStatusSourceHistoryRequest` | `akuity/models/akuity_argocd_v1_clear_addon_status_source_history_request.py` |
| `AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict` | `akuity/models/akuity_argocd_v1_clear_addon_status_source_history_request.py` |
| `AkuityArgocdV1ClearAddonStatusSourceHistoryResponse` | `akuity/models/akuity_argocd_v1_clear_addon_status_source_history_response.py` |
| `ArgoCdServiceClearAddonStatusSourceHistory1ErrorBody` | `akuity/errors/argo_cd_service_clear_addon_status_source_history1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance(organization_id: str, body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceResponse, ArgoCdServiceCreateInstanceErrorBody]`
- **Error**: `ArgoCdServiceCreateInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceRequest` | `akuity/models/akuity_argocd_v1_create_instance_request.py` |
| `AkuityArgocdV1CreateInstanceRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_request.py` |
| `AkuityArgocdV1CreateInstanceResponse` | `akuity/models/akuity_argocd_v1_create_instance_response.py` |
| `ArgoCdServiceCreateInstanceErrorBody` | `akuity/errors/argo_cd_service_create_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance_addon_repo

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance_addon_repo(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceAddonRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceAddonRepoResponse, ArgoCdServiceCreateInstanceAddonRepoErrorBody]`
- **Error**: `ArgoCdServiceCreateInstanceAddonRepoErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceAddonRepoRequest` | `akuity/models/akuity_argocd_v1_create_instance_addon_repo_request.py` |
| `AkuityArgocdV1CreateInstanceAddonRepoRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_addon_repo_request.py` |
| `AkuityArgocdV1CreateInstanceAddonRepoResponse` | `akuity/models/akuity_argocd_v1_create_instance_addon_repo_response.py` |
| `ArgoCdServiceCreateInstanceAddonRepoErrorBody` | `akuity/errors/argo_cd_service_create_instance_addon_repo_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance_addon_repo_1

- **Route**: `POST /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance_addon_repo_1(organization_id: str, instance_id: str, body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceAddonRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceAddonRepoResponse, ArgoCdServiceCreateInstanceAddonRepo1ErrorBody]`
- **Error**: `ArgoCdServiceCreateInstanceAddonRepo1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceAddonRepoRequest` | `akuity/models/akuity_argocd_v1_create_instance_addon_repo_request.py` |
| `AkuityArgocdV1CreateInstanceAddonRepoRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_addon_repo_request.py` |
| `AkuityArgocdV1CreateInstanceAddonRepoResponse` | `akuity/models/akuity_argocd_v1_create_instance_addon_repo_response.py` |
| `ArgoCdServiceCreateInstanceAddonRepo1ErrorBody` | `akuity/errors/argo_cd_service_create_instance_addon_repo1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance_cluster

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance_cluster(organization_id: str, instance_id: str, body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceClusterResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceClusterResponse, ArgoCdServiceCreateInstanceClusterErrorBody]`
- **Error**: `ArgoCdServiceCreateInstanceClusterErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceClusterRequest` | `akuity/models/akuity_argocd_v1_create_instance_cluster_request.py` |
| `AkuityArgocdV1CreateInstanceClusterRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_cluster_request.py` |
| `AkuityArgocdV1CreateInstanceClusterResponse` | `akuity/models/akuity_argocd_v1_create_instance_cluster_response.py` |
| `ArgoCdServiceCreateInstanceClusterErrorBody` | `akuity/errors/argo_cd_service_create_instance_cluster_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance_cluster_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance_cluster_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceClusterResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceClusterResponse, ArgoCdServiceCreateInstanceCluster1ErrorBody]`
- **Error**: `ArgoCdServiceCreateInstanceCluster1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceClusterRequest` | `akuity/models/akuity_argocd_v1_create_instance_cluster_request.py` |
| `AkuityArgocdV1CreateInstanceClusterRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_cluster_request.py` |
| `AkuityArgocdV1CreateInstanceClusterResponse` | `akuity/models/akuity_argocd_v1_create_instance_cluster_response.py` |
| `ArgoCdServiceCreateInstanceCluster1ErrorBody` | `akuity/errors/argo_cd_service_create_instance_cluster1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance_repo

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance_repo(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceRepoResponse, ArgoCdServiceCreateInstanceRepoErrorBody]`
- **Error**: `ArgoCdServiceCreateInstanceRepoErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceRepoRequest` | `akuity/models/akuity_argocd_v1_create_instance_repo_request.py` |
| `AkuityArgocdV1CreateInstanceRepoRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_repo_request.py` |
| `AkuityArgocdV1CreateInstanceRepoResponse` | `akuity/models/akuity_argocd_v1_create_instance_repo_response.py` |
| `ArgoCdServiceCreateInstanceRepoErrorBody` | `akuity/errors/argo_cd_service_create_instance_repo_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_instance_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_instance_1(organization_id: str, workspace_id: str, body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1CreateInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1CreateInstanceResponse, ArgoCdServiceCreateInstance1ErrorBody]`
- **Error**: `ArgoCdServiceCreateInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateInstanceRequest` | `akuity/models/akuity_argocd_v1_create_instance_request.py` |
| `AkuityArgocdV1CreateInstanceRequestDict` | `akuity/models/akuity_argocd_v1_create_instance_request.py` |
| `AkuityArgocdV1CreateInstanceResponse` | `akuity/models/akuity_argocd_v1_create_instance_response.py` |
| `ArgoCdServiceCreateInstance1ErrorBody` | `akuity/errors/argo_cd_service_create_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_create_managed_secret

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_create_managed_secret(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceCreateManagedSecretErrorBody]`
- **Error**: `ArgoCdServiceCreateManagedSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1CreateManagedSecretRequest` | `akuity/models/akuity_argocd_v1_create_managed_secret_request.py` |
| `AkuityArgocdV1CreateManagedSecretRequestDict` | `akuity/models/akuity_argocd_v1_create_managed_secret_request.py` |
| `ArgoCdServiceCreateManagedSecretErrorBody` | `akuity/errors/argo_cd_service_create_managed_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_addon_marketplace_install

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_addon_marketplace_install(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteAddonMarketplaceInstallErrorBody]`
- **Error**: `ArgoCdServiceDeleteAddonMarketplaceInstallErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteAddonMarketplaceInstallErrorBody` | `akuity/errors/argo_cd_service_delete_addon_marketplace_install_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_addon_marketplace_install_1

- **Route**: `DELETE /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_addon_marketplace_install_1(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody]`
- **Error**: `ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody` | `akuity/errors/argo_cd_service_delete_addon_marketplace_install1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance

- **Route**: `DELETE /api/v1/orgs/{organization_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceErrorBody` | `akuity/errors/argo_cd_service_delete_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_account

- **Route**: `DELETE /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_account(organization_id: str, instance_id: str, name: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `name`
- **Params**: `organization_id` — path · `instance_id` — path · `name` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAccountErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAccountErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAccountErrorBody` | `akuity/errors/argo_cd_service_delete_instance_account_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_account_1

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_account_1(organization_id: str, workspace_id: str, instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAccount1ErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAccount1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAccount1ErrorBody` | `akuity/errors/argo_cd_service_delete_instance_account1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_addon

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_addon(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, instance_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `instance_name` — query `instanceName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAddonErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAddonErrorBody` | `akuity/errors/argo_cd_service_delete_instance_addon_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_addon_repo

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_addon_repo(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonRepoErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAddonRepoErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAddonRepoErrorBody` | `akuity/errors/argo_cd_service_delete_instance_addon_repo_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_addon_repo_1

- **Route**: `DELETE /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_addon_repo_1(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonRepo1ErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAddonRepo1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAddonRepo1ErrorBody` | `akuity/errors/argo_cd_service_delete_instance_addon_repo1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_addon_1

- **Route**: `DELETE /api/v1/orgs/{organization_id}/argocd/instances/{instance_name}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_addon_1(organization_id: str, instance_name: str, id_: str, *, workspace_id: str | None = None, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_name`, `id_`
- **Params**: `organization_id` — path · `instance_name` — path · `id_` — path `id` · `workspace_id` — query `workspaceId` · `instance_id` — query `instanceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddon1ErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAddon1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAddon1ErrorBody` | `akuity/errors/argo_cd_service_delete_instance_addon1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_addon_2

- **Route**: `DELETE /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_addon_2(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, instance_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId` · `instance_name` — query `instanceName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddon2ErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceAddon2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceAddon2ErrorBody` | `akuity/errors/argo_cd_service_delete_instance_addon2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_cluster

- **Route**: `DELETE /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_cluster(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceClusterErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceClusterErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceClusterErrorBody` | `akuity/errors/argo_cd_service_delete_instance_cluster_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_cluster_1

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_cluster_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceCluster1ErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstanceCluster1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstanceCluster1ErrorBody` | `akuity/errors/argo_cd_service_delete_instance_cluster1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_instance_1

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_instance_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteInstance1ErrorBody]`
- **Error**: `ArgoCdServiceDeleteInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteInstance1ErrorBody` | `akuity/errors/argo_cd_service_delete_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_delete_managed_secret

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_delete_managed_secret(organization_id: str, workspace_id: str, instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceDeleteManagedSecretErrorBody]`
- **Error**: `ArgoCdServiceDeleteManagedSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceDeleteManagedSecretErrorBody` | `akuity/errors/argo_cd_service_delete_managed_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_export_instance

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/export`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_export_instance(organization_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `id_type` — query `idType` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1ExportInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ExportInstanceResponse, ArgoCdServiceExportInstanceErrorBody]`
- **Error**: `ArgoCdServiceExportInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1ExportInstanceResponse` | `akuity/models/akuity_argocd_v1_export_instance_response.py` |
| `ArgoCdServiceExportInstanceErrorBody` | `akuity/errors/argo_cd_service_export_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_export_instance_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/export`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_export_instance_1(organization_id: str, workspace_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `id_type` — query `idType`
- **Returns (parsed)**: `AkuityArgocdV1ExportInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ExportInstanceResponse, ArgoCdServiceExportInstance1ErrorBody]`
- **Error**: `ArgoCdServiceExportInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1ExportInstanceResponse` | `akuity/models/akuity_argocd_v1_export_instance_response.py` |
| `ArgoCdServiceExportInstance1ErrorBody` | `akuity/errors/argo_cd_service_export_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_ai_assistant_usage_stats

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/ai-assistant-usage-stats`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_ai_assistant_usage_stats(organization_id: str, body: AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1GetAiAssistantUsageStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetAiAssistantUsageStatsResponse, ArgoCdServiceGetAiAssistantUsageStatsErrorBody]`
- **Error**: `ArgoCdServiceGetAiAssistantUsageStatsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetAiAssistantUsageStatsRequest` | `akuity/models/akuity_argocd_v1_get_ai_assistant_usage_stats_request.py` |
| `AkuityArgocdV1GetAiAssistantUsageStatsRequestDict` | `akuity/models/akuity_argocd_v1_get_ai_assistant_usage_stats_request.py` |
| `AkuityArgocdV1GetAiAssistantUsageStatsResponse` | `akuity/models/akuity_argocd_v1_get_ai_assistant_usage_stats_response.py` |
| `ArgoCdServiceGetAiAssistantUsageStatsErrorBody` | `akuity/errors/argo_cd_service_get_ai_assistant_usage_stats_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_cluster_api_server_ca_data

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/utils/cluster-ca-data`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_cluster_api_server_ca_data(organization_id: str, *, instance_id: str | None = None, cluster_name: str | None = None, server: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_name` — query `clusterName` · `server` — query · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetClusterApiServerCaDataResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetClusterApiServerCaDataResponse, ArgoCdServiceGetClusterApiServerCaDataErrorBody]`
- **Error**: `ArgoCdServiceGetClusterApiServerCaDataErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetClusterApiServerCaDataResponse` | `akuity/models/akuity_argocd_v1_get_cluster_api_server_ca_data_response.py` |
| `ArgoCdServiceGetClusterApiServerCaDataErrorBody` | `akuity/errors/argo_cd_service_get_cluster_api_server_ca_data_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_cluster_api_server_ca_data_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/utils/cluster-ca-data`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_cluster_api_server_ca_data_1(organization_id: str, workspace_id: str, *, instance_id: str | None = None, cluster_name: str | None = None, server: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — query `instanceId` · `cluster_name` — query `clusterName` · `server` — query
- **Returns (parsed)**: `AkuityArgocdV1GetClusterApiServerCaDataResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetClusterApiServerCaDataResponse, ArgoCdServiceGetClusterApiServerCaData1ErrorBody]`
- **Error**: `ArgoCdServiceGetClusterApiServerCaData1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetClusterApiServerCaDataResponse` | `akuity/models/akuity_argocd_v1_get_cluster_api_server_ca_data_response.py` |
| `ArgoCdServiceGetClusterApiServerCaData1ErrorBody` | `akuity/errors/argo_cd_service_get_cluster_api_server_ca_data1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance(organization_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `id_type` — query `idType` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstanceErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceResponse` | `akuity/models/akuity_argocd_v1_get_instance_response.py` |
| `ArgoCdServiceGetInstanceErrorBody` | `akuity/errors/argo_cd_service_get_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_addon

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_addon(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, instance_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `instance_name` — query `instanceName`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddonErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAddonErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_get_instance_addon_response.py` |
| `ArgoCdServiceGetInstanceAddonErrorBody` | `akuity/errors/argo_cd_service_get_instance_addon_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_addon_repo

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_addon_repo(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAddonRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAddonRepoResponse, ArgoCdServiceGetInstanceAddonRepoErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAddonRepoErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAddonRepoResponse` | `akuity/models/akuity_argocd_v1_get_instance_addon_repo_response.py` |
| `ArgoCdServiceGetInstanceAddonRepoErrorBody` | `akuity/errors/argo_cd_service_get_instance_addon_repo_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_addon_repo_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_addon_repo_1(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAddonRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAddonRepoResponse, ArgoCdServiceGetInstanceAddonRepo1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAddonRepo1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAddonRepoResponse` | `akuity/models/akuity_argocd_v1_get_instance_addon_repo_response.py` |
| `ArgoCdServiceGetInstanceAddonRepo1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_addon_repo1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_addon_1

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_name}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_addon_1(organization_id: str, instance_name: str, id_: str, *, workspace_id: str | None = None, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_name`, `id_`
- **Params**: `organization_id` — path · `instance_name` — path · `id_` — path `id` · `workspace_id` — query `workspaceId` · `instance_id` — query `instanceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddon1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAddon1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_get_instance_addon_response.py` |
| `ArgoCdServiceGetInstanceAddon1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_addon1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_addon_2

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_addon_2(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, instance_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId` · `instance_name` — query `instanceName`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddon2ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAddon2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_get_instance_addon_response.py` |
| `ArgoCdServiceGetInstanceAddon2ErrorBody` | `akuity/errors/argo_cd_service_get_instance_addon2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_appset_secret

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/appset/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_appset_secret(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAppsetSecretResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAppsetSecretResponse, ArgoCdServiceGetInstanceAppsetSecretErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAppsetSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAppsetSecretResponse` | `akuity/models/akuity_argocd_v1_get_instance_appset_secret_response.py` |
| `ArgoCdServiceGetInstanceAppsetSecretErrorBody` | `akuity/errors/argo_cd_service_get_instance_appset_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_appset_secret_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/appset/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_appset_secret_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceAppsetSecretResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceAppsetSecretResponse, ArgoCdServiceGetInstanceAppsetSecret1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceAppsetSecret1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceAppsetSecretResponse` | `akuity/models/akuity_argocd_v1_get_instance_appset_secret_response.py` |
| `ArgoCdServiceGetInstanceAppsetSecret1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_appset_secret1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_css

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/css`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_css(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceCssResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceCssResponse, ArgoCdServiceGetInstanceCssErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceCssErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceCssResponse` | `akuity/models/akuity_argocd_v1_get_instance_css_response.py` |
| `ArgoCdServiceGetInstanceCssErrorBody` | `akuity/errors/argo_cd_service_get_instance_css_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_css_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/css`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_css_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceCssResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceCssResponse, ArgoCdServiceGetInstanceCss1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceCss1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceCssResponse` | `akuity/models/akuity_argocd_v1_get_instance_css_response.py` |
| `ArgoCdServiceGetInstanceCss1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_css1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster(organization_id: str, instance_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `id_type` — query `idType` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceClusterResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceClusterResponse, ArgoCdServiceGetInstanceClusterErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceClusterResponse` | `akuity/models/akuity_argocd_v1_get_instance_cluster_response.py` |
| `ArgoCdServiceGetInstanceClusterErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_command

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/command`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_command(organization_id: str, instance_id: str, id_: str, *, location_origin: str | None = None, offline: bool | None = None, type_: str | None = None, skip_namespace: bool | None = None, command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `location_origin` — query `locationOrigin` · `offline` — query · `type_` — query `type` · `skip_namespace` — query `skipNamespace` · `command_for` — query `commandFor` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceClusterCommandResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceClusterCommandResponse, ArgoCdServiceGetInstanceClusterCommandErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterCommandErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ClusterCommandForOrStr` | `akuity/models/enums/akuity_argocd_v1_cluster_command_for.py` |
| `AkuityArgocdV1GetInstanceClusterCommandResponse` | `akuity/models/akuity_argocd_v1_get_instance_cluster_command_response.py` |
| `ArgoCdServiceGetInstanceClusterCommandErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_command_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_command_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/command`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_command_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, location_origin: str | None = None, offline: bool | None = None, type_: str | None = None, skip_namespace: bool | None = None, command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `location_origin` — query `locationOrigin` · `offline` — query · `type_` — query `type` · `skip_namespace` — query `skipNamespace` · `command_for` — query `commandFor`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceClusterCommandResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceClusterCommandResponse, ArgoCdServiceGetInstanceClusterCommand1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterCommand1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ClusterCommandForOrStr` | `akuity/models/enums/akuity_argocd_v1_cluster_command_for.py` |
| `AkuityArgocdV1GetInstanceClusterCommandResponse` | `akuity/models/akuity_argocd_v1_get_instance_cluster_command_response.py` |
| `ArgoCdServiceGetInstanceClusterCommand1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_command1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_info

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/info`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_info(organization_id: str, instance_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `id_type` — query `idType` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceClusterInfoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceClusterInfoResponse, ArgoCdServiceGetInstanceClusterInfoErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterInfoErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceClusterInfoResponse` | `akuity/models/akuity_argocd_v1_get_instance_cluster_info_response.py` |
| `ArgoCdServiceGetInstanceClusterInfoErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_info_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_info_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/info`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_info_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `id_type` — query `idType`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceClusterInfoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceClusterInfoResponse, ArgoCdServiceGetInstanceClusterInfo1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterInfo1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceClusterInfoResponse` | `akuity/models/akuity_argocd_v1_get_instance_cluster_info_response.py` |
| `ArgoCdServiceGetInstanceClusterInfo1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_info1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_manifests

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/manifests`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_manifests(organization_id: str, instance_id: str, id_: str, *, offline_installation: bool | None = None, skip_namespace: bool | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `offline_installation` — query `offlineInstallation` · `skip_namespace` — query `skipNamespace` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ArgoCdServiceGetInstanceClusterManifestsErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterManifestsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceGetInstanceClusterManifestsErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_manifests_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_manifests_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/manifests`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_manifests_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, offline_installation: bool | None = None, skip_namespace: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `offline_installation` — query `offlineInstallation` · `skip_namespace` — query `skipNamespace`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ArgoCdServiceGetInstanceClusterManifests1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceClusterManifests1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ArgoCdServiceGetInstanceClusterManifests1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster_manifests1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_cluster_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_cluster_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `id_type` — query `idType`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceClusterResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceClusterResponse, ArgoCdServiceGetInstanceCluster1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceCluster1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceClusterResponse` | `akuity/models/akuity_argocd_v1_get_instance_cluster_response.py` |
| `ArgoCdServiceGetInstanceCluster1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_cluster1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_config_management_plugins

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/config-management-plugins`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_config_management_plugins(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceConfigManagementPluginsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceConfigManagementPluginsResponse, ArgoCdServiceGetInstanceConfigManagementPluginsErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceConfigManagementPluginsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceConfigManagementPluginsResponse` | `akuity/models/akuity_argocd_v1_get_instance_config_management_plugins_response.py` |
| `ArgoCdServiceGetInstanceConfigManagementPluginsErrorBody` | `akuity/errors/argo_cd_service_get_instance_config_management_plugins_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_config_management_plugins_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/config-management-plugins`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_config_management_plugins_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceConfigManagementPluginsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceConfigManagementPluginsResponse, ArgoCdServiceGetInstanceConfigManagementPlugins1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceConfigManagementPlugins1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceConfigManagementPluginsResponse` | `akuity/models/akuity_argocd_v1_get_instance_config_management_plugins_response.py` |
| `ArgoCdServiceGetInstanceConfigManagementPlugins1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_config_management_plugins1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_image_updater_settings

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_image_updater_settings(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse, ArgoCdServiceGetInstanceImageUpdaterSettingsErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceImageUpdaterSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse` | `akuity/models/akuity_argocd_v1_get_instance_image_updater_settings_response.py` |
| `ArgoCdServiceGetInstanceImageUpdaterSettingsErrorBody` | `akuity/errors/argo_cd_service_get_instance_image_updater_settings_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_image_updater_settings_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_image_updater_settings_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse, ArgoCdServiceGetInstanceImageUpdaterSettings1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceImageUpdaterSettings1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse` | `akuity/models/akuity_argocd_v1_get_instance_image_updater_settings_response.py` |
| `ArgoCdServiceGetInstanceImageUpdaterSettings1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_image_updater_settings1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_notification_catalog

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications/catalog`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_notification_catalog(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceNotificationCatalogResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceNotificationCatalogResponse, ArgoCdServiceGetInstanceNotificationCatalogErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceNotificationCatalogErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceNotificationCatalogResponse` | `akuity/models/akuity_argocd_v1_get_instance_notification_catalog_response.py` |
| `ArgoCdServiceGetInstanceNotificationCatalogErrorBody` | `akuity/errors/argo_cd_service_get_instance_notification_catalog_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_notification_catalog_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications/catalog`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_notification_catalog_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceNotificationCatalogResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceNotificationCatalogResponse, ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceNotificationCatalogResponse` | `akuity/models/akuity_argocd_v1_get_instance_notification_catalog_response.py` |
| `ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_notification_catalog1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_notification_settings

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_notification_settings(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceNotificationSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettingsErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceNotificationSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceNotificationSettingsResponse` | `akuity/models/akuity_argocd_v1_get_instance_notification_settings_response.py` |
| `ArgoCdServiceGetInstanceNotificationSettingsErrorBody` | `akuity/errors/argo_cd_service_get_instance_notification_settings_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_notification_settings_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_notification_settings_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceNotificationSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettings1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceNotificationSettings1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceNotificationSettingsResponse` | `akuity/models/akuity_argocd_v1_get_instance_notification_settings_response.py` |
| `ArgoCdServiceGetInstanceNotificationSettings1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_notification_settings1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_notification_settings_2

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}/notifications`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_notification_settings_2(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceNotificationSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettings2ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceNotificationSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceNotificationSettingsResponse` | `akuity/models/akuity_argocd_v1_get_instance_notification_settings_response.py` |
| `ArgoCdServiceGetInstanceNotificationSettings2ErrorBody` | `akuity/errors/argo_cd_service_get_instance_notification_settings2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_resource_customizations

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{id}/resource-customizations`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_resource_customizations(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceResourceCustomizationsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceResourceCustomizationsResponse, ArgoCdServiceGetInstanceResourceCustomizationsErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceResourceCustomizationsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceResourceCustomizationsResponse` | `akuity/models/akuity_argocd_v1_get_instance_resource_customizations_response.py` |
| `ArgoCdServiceGetInstanceResourceCustomizationsErrorBody` | `akuity/errors/argo_cd_service_get_instance_resource_customizations_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_resource_customizations_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/resource-customizations`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_resource_customizations_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceResourceCustomizationsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceResourceCustomizationsResponse, ArgoCdServiceGetInstanceResourceCustomizations1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstanceResourceCustomizations1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetInstanceResourceCustomizationsResponse` | `akuity/models/akuity_argocd_v1_get_instance_resource_customizations_response.py` |
| `ArgoCdServiceGetInstanceResourceCustomizations1ErrorBody` | `akuity/errors/argo_cd_service_get_instance_resource_customizations1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_1(organization_id: str, workspace_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `id_type` — query `idType`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstance1ErrorBody]`
- **Error**: `ArgoCdServiceGetInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceResponse` | `akuity/models/akuity_argocd_v1_get_instance_response.py` |
| `ArgoCdServiceGetInstance1ErrorBody` | `akuity/errors/argo_cd_service_get_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_instance_2

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_instance_2(organization_id: str, id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `id_type` — query `idType` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1GetInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstance2ErrorBody]`
- **Error**: `ArgoCdServiceGetInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityArgocdV1GetInstanceResponse` | `akuity/models/akuity_argocd_v1_get_instance_response.py` |
| `ArgoCdServiceGetInstance2ErrorBody` | `akuity/errors/argo_cd_service_get_instance2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_sync_operations_events

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/sync-operations-events`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_sync_operations_events(organization_id: str, body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1GetSyncOperationsEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetSyncOperationsEventsResponse, ArgoCdServiceGetSyncOperationsEventsErrorBody]`
- **Error**: `ArgoCdServiceGetSyncOperationsEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetSyncOperationsEventsRequest` | `akuity/models/akuity_argocd_v1_get_sync_operations_events_request.py` |
| `AkuityArgocdV1GetSyncOperationsEventsRequestDict` | `akuity/models/akuity_argocd_v1_get_sync_operations_events_request.py` |
| `AkuityArgocdV1GetSyncOperationsEventsResponse` | `akuity/models/akuity_argocd_v1_get_sync_operations_events_response.py` |
| `ArgoCdServiceGetSyncOperationsEventsErrorBody` | `akuity/errors/argo_cd_service_get_sync_operations_events_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_sync_operations_events_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/sync-operations-events`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_sync_operations_events_1(organization_id: str, body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1GetSyncOperationsEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetSyncOperationsEventsResponse, ArgoCdServiceGetSyncOperationsEvents1ErrorBody]`
- **Error**: `ArgoCdServiceGetSyncOperationsEvents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetSyncOperationsEventsRequest` | `akuity/models/akuity_argocd_v1_get_sync_operations_events_request.py` |
| `AkuityArgocdV1GetSyncOperationsEventsRequestDict` | `akuity/models/akuity_argocd_v1_get_sync_operations_events_request.py` |
| `AkuityArgocdV1GetSyncOperationsEventsResponse` | `akuity/models/akuity_argocd_v1_get_sync_operations_events_response.py` |
| `ArgoCdServiceGetSyncOperationsEvents1ErrorBody` | `akuity/errors/argo_cd_service_get_sync_operations_events1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_sync_operations_stats

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/sync-operations-stats`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_sync_operations_stats(organization_id: str, body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1GetSyncOperationsStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetSyncOperationsStatsResponse, ArgoCdServiceGetSyncOperationsStatsErrorBody]`
- **Error**: `ArgoCdServiceGetSyncOperationsStatsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetSyncOperationsStatsRequest` | `akuity/models/akuity_argocd_v1_get_sync_operations_stats_request.py` |
| `AkuityArgocdV1GetSyncOperationsStatsRequestDict` | `akuity/models/akuity_argocd_v1_get_sync_operations_stats_request.py` |
| `AkuityArgocdV1GetSyncOperationsStatsResponse` | `akuity/models/akuity_argocd_v1_get_sync_operations_stats_response.py` |
| `ArgoCdServiceGetSyncOperationsStatsErrorBody` | `akuity/errors/argo_cd_service_get_sync_operations_stats_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_get_sync_operations_stats_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/sync-operations-stats`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_get_sync_operations_stats_1(organization_id: str, body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1GetSyncOperationsStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1GetSyncOperationsStatsResponse, ArgoCdServiceGetSyncOperationsStats1ErrorBody]`
- **Error**: `ArgoCdServiceGetSyncOperationsStats1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1GetSyncOperationsStatsRequest` | `akuity/models/akuity_argocd_v1_get_sync_operations_stats_request.py` |
| `AkuityArgocdV1GetSyncOperationsStatsRequestDict` | `akuity/models/akuity_argocd_v1_get_sync_operations_stats_request.py` |
| `AkuityArgocdV1GetSyncOperationsStatsResponse` | `akuity/models/akuity_argocd_v1_get_sync_operations_stats_response.py` |
| `ArgoCdServiceGetSyncOperationsStats1ErrorBody` | `akuity/errors/argo_cd_service_get_sync_operations_stats1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_addon_marketplace_installs

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/list-addon-marketplace-installs`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_addon_marketplace_installs(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1ListAddonMarketplaceInstallsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListAddonMarketplaceInstallsResponse, ArgoCdServiceListAddonMarketplaceInstallsErrorBody]`
- **Error**: `ArgoCdServiceListAddonMarketplaceInstallsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListAddonMarketplaceInstallsRequest` | `akuity/models/akuity_argocd_v1_list_addon_marketplace_installs_request.py` |
| `AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict` | `akuity/models/akuity_argocd_v1_list_addon_marketplace_installs_request.py` |
| `AkuityArgocdV1ListAddonMarketplaceInstallsResponse` | `akuity/models/akuity_argocd_v1_list_addon_marketplace_installs_response.py` |
| `ArgoCdServiceListAddonMarketplaceInstallsErrorBody` | `akuity/errors/argo_cd_service_list_addon_marketplace_installs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_addon_marketplace_installs_1

- **Route**: `POST /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/list-addon-marketplace-installs`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_addon_marketplace_installs_1(organization_id: str, instance_id: str, body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1ListAddonMarketplaceInstallsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListAddonMarketplaceInstallsResponse, ArgoCdServiceListAddonMarketplaceInstalls1ErrorBody]`
- **Error**: `ArgoCdServiceListAddonMarketplaceInstalls1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListAddonMarketplaceInstallsRequest` | `akuity/models/akuity_argocd_v1_list_addon_marketplace_installs_request.py` |
| `AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict` | `akuity/models/akuity_argocd_v1_list_addon_marketplace_installs_request.py` |
| `AkuityArgocdV1ListAddonMarketplaceInstallsResponse` | `akuity/models/akuity_argocd_v1_list_addon_marketplace_installs_response.py` |
| `ArgoCdServiceListAddonMarketplaceInstalls1ErrorBody` | `akuity/errors/argo_cd_service_list_addon_marketplace_installs1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_accounts

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_accounts(organization_id: str, instance_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAccountsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAccountsResponse, ArgoCdServiceListInstanceAccountsErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAccountsResponse` | `akuity/models/akuity_argocd_v1_list_instance_accounts_response.py` |
| `ArgoCdServiceListInstanceAccountsErrorBody` | `akuity/errors/argo_cd_service_list_instance_accounts_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_accounts_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_accounts_1(organization_id: str, workspace_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAccountsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAccountsResponse, ArgoCdServiceListInstanceAccounts1ErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAccounts1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAccountsResponse` | `akuity/models/akuity_argocd_v1_list_instance_accounts_response.py` |
| `ArgoCdServiceListInstanceAccounts1ErrorBody` | `akuity/errors/argo_cd_service_list_instance_accounts1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_addon_errors

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-errors/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_addon_errors(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAddonErrorsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAddonErrorsResponse, ArgoCdServiceListInstanceAddonErrorsErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAddonErrorsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAddonErrorsResponse` | `akuity/models/akuity_argocd_v1_list_instance_addon_errors_response.py` |
| `ArgoCdServiceListInstanceAddonErrorsErrorBody` | `akuity/errors/argo_cd_service_list_instance_addon_errors_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_addon_errors_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-errors/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_addon_errors_1(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId` · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAddonErrorsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAddonErrorsResponse, ArgoCdServiceListInstanceAddonErrors1ErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAddonErrors1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAddonErrorsResponse` | `akuity/models/akuity_argocd_v1_list_instance_addon_errors_response.py` |
| `ArgoCdServiceListInstanceAddonErrors1ErrorBody` | `akuity/errors/argo_cd_service_list_instance_addon_errors1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_addon_repos

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_addon_repos(organization_id: str, workspace_id: str, instance_id: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAddonReposResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAddonReposResponse, ArgoCdServiceListInstanceAddonReposErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAddonReposErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAddonReposResponse` | `akuity/models/akuity_argocd_v1_list_instance_addon_repos_response.py` |
| `ArgoCdServiceListInstanceAddonReposErrorBody` | `akuity/errors/argo_cd_service_list_instance_addon_repos_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_addon_repos_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_addon_repos_1(organization_id: str, instance_id: str, *, workspace_id: str | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId` · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAddonReposResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAddonReposResponse, ArgoCdServiceListInstanceAddonRepos1ErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAddonRepos1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAddonReposResponse` | `akuity/models/akuity_argocd_v1_list_instance_addon_repos_response.py` |
| `ArgoCdServiceListInstanceAddonRepos1ErrorBody` | `akuity/errors/argo_cd_service_list_instance_addon_repos1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_addons

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_addons(organization_id: str, workspace_id: str, instance_id: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAddonsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAddonsResponse, ArgoCdServiceListInstanceAddonsErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAddonsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAddonsResponse` | `akuity/models/akuity_argocd_v1_list_instance_addons_response.py` |
| `ArgoCdServiceListInstanceAddonsErrorBody` | `akuity/errors/argo_cd_service_list_instance_addons_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_addons_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_addons_1(organization_id: str, instance_id: str, *, workspace_id: str | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId` · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceAddonsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceAddonsResponse, ArgoCdServiceListInstanceAddons1ErrorBody]`
- **Error**: `ArgoCdServiceListInstanceAddons1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceAddonsResponse` | `akuity/models/akuity_argocd_v1_list_instance_addons_response.py` |
| `ArgoCdServiceListInstanceAddons1ErrorBody` | `akuity/errors/argo_cd_service_list_instance_addons1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_clusters

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_clusters(organization_id: str, instance_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceClustersResponse, ArgoCdServiceListInstanceClustersErrorBody]`
- **Error**: `ArgoCdServiceListInstanceClustersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceClustersResponse` | `akuity/models/akuity_argocd_v1_list_instance_clusters_response.py` |
| `ArgoCdServiceListInstanceClustersErrorBody` | `akuity/errors/argo_cd_service_list_instance_clusters_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_clusters_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_clusters_1(organization_id: str, workspace_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceClustersResponse, ArgoCdServiceListInstanceClusters1ErrorBody]`
- **Error**: `ArgoCdServiceListInstanceClusters1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceClustersResponse` | `akuity/models/akuity_argocd_v1_list_instance_clusters_response.py` |
| `ArgoCdServiceListInstanceClusters1ErrorBody` | `akuity/errors/argo_cd_service_list_instance_clusters1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_managed_secrets

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_managed_secrets(organization_id: str, workspace_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceManagedSecretsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceManagedSecretsResponse, ArgoCdServiceListInstanceManagedSecretsErrorBody]`
- **Error**: `ArgoCdServiceListInstanceManagedSecretsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceManagedSecretsResponse` | `akuity/models/akuity_argocd_v1_list_instance_managed_secrets_response.py` |
| `ArgoCdServiceListInstanceManagedSecretsErrorBody` | `akuity/errors/argo_cd_service_list_instance_managed_secrets_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_repos

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_repos(organization_id: str, workspace_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceReposResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceReposResponse, ArgoCdServiceListInstanceReposErrorBody]`
- **Error**: `ArgoCdServiceListInstanceReposErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceReposResponse` | `akuity/models/akuity_argocd_v1_list_instance_repos_response.py` |
| `ArgoCdServiceListInstanceReposErrorBody` | `akuity/errors/argo_cd_service_list_instance_repos_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instance_versions

- **Route**: `GET /api/v1/argocd/versions`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instance_versions(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuityArgocdV1ListInstanceVersionsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstanceVersionsResponse, ArgoCdServiceListInstanceVersionsErrorBody]`
- **Error**: `ArgoCdServiceListInstanceVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstanceVersionsResponse` | `akuity/models/akuity_argocd_v1_list_instance_versions_response.py` |
| `ArgoCdServiceListInstanceVersionsErrorBody` | `akuity/errors/argo_cd_service_list_instance_versions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instances

- **Route**: `GET /api/v1/orgs/{organization_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instances(organization_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1ListInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstancesErrorBody]`
- **Error**: `ArgoCdServiceListInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstancesResponse` | `akuity/models/akuity_argocd_v1_list_instances_response.py` |
| `ArgoCdServiceListInstancesErrorBody` | `akuity/errors/argo_cd_service_list_instances_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instances_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instances_1(organization_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path
- **Returns (parsed)**: `AkuityArgocdV1ListInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstances1ErrorBody]`
- **Error**: `ArgoCdServiceListInstances1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstancesResponse` | `akuity/models/akuity_argocd_v1_list_instances_response.py` |
| `ArgoCdServiceListInstances1ErrorBody` | `akuity/errors/argo_cd_service_list_instances1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_list_instances_2

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_list_instances_2(organization_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1ListInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstances2ErrorBody]`
- **Error**: `ArgoCdServiceListInstances2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1ListInstancesResponse` | `akuity/models/akuity_argocd_v1_list_instances_response.py` |
| `ArgoCdServiceListInstances2ErrorBody` | `akuity/errors/argo_cd_service_list_instances2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance

- **Route**: `PATCH /api/v1/orgs/{organization_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance(organization_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1PatchInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstanceErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceResponse` | `akuity/models/akuity_argocd_v1_patch_instance_response.py` |
| `ArgoCdServicePatchInstanceErrorBody` | `akuity/errors/argo_cd_service_patch_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_addon

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_addon(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1PatchInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1PatchInstanceAddonResponse, ArgoCdServicePatchInstanceAddonErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceAddonErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_patch_instance_addon_response.py` |
| `ArgoCdServicePatchInstanceAddonErrorBody` | `akuity/errors/argo_cd_service_patch_instance_addon_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_addon_1

- **Route**: `PATCH /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_addon_1(organization_id: str, instance_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1PatchInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1PatchInstanceAddonResponse, ArgoCdServicePatchInstanceAddon1ErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceAddon1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_patch_instance_addon_response.py` |
| `ArgoCdServicePatchInstanceAddon1ErrorBody` | `akuity/errors/argo_cd_service_patch_instance_addon1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_appset_secret

- **Route**: `PATCH /api/v1/orgs/{organization_id}/argocd/instances/{id}/appset/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_appset_secret(organization_id: str, id_: str, body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceAppsetSecretErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceAppsetSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceAppsetSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_appset_secret_request.py` |
| `AkuityArgocdV1PatchInstanceAppsetSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_appset_secret_request.py` |
| `ArgoCdServicePatchInstanceAppsetSecretErrorBody` | `akuity/errors/argo_cd_service_patch_instance_appset_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_appset_secret_1

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/appset/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_appset_secret_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceAppsetSecret1ErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceAppsetSecret1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceAppsetSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_appset_secret_request.py` |
| `AkuityArgocdV1PatchInstanceAppsetSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_appset_secret_request.py` |
| `ArgoCdServicePatchInstanceAppsetSecret1ErrorBody` | `akuity/errors/argo_cd_service_patch_instance_appset_secret1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_image_updater_secret

- **Route**: `PATCH /api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_image_updater_secret(organization_id: str, id_: str, body: AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceImageUpdaterSecretErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceImageUpdaterSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_image_updater_secret_request.py` |
| `AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_image_updater_secret_request.py` |
| `ArgoCdServicePatchInstanceImageUpdaterSecretErrorBody` | `akuity/errors/argo_cd_service_patch_instance_image_updater_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_image_updater_secret_1

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_image_updater_secret_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_image_updater_secret_request.py` |
| `AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_image_updater_secret_request.py` |
| `ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody` | `akuity/errors/argo_cd_service_patch_instance_image_updater_secret1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_notification_secret

- **Route**: `PATCH /api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_notification_secret(organization_id: str, id_: str, body: AkuityArgocdV1PatchInstanceNotificationSecretRequest | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceNotificationSecretErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceNotificationSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceNotificationSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_notification_secret_request.py` |
| `AkuityArgocdV1PatchInstanceNotificationSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_notification_secret_request.py` |
| `ArgoCdServicePatchInstanceNotificationSecretErrorBody` | `akuity/errors/argo_cd_service_patch_instance_notification_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_notification_secret_1

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_notification_secret_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1PatchInstanceNotificationSecretRequest | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceNotificationSecret1ErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceNotificationSecret1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceNotificationSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_notification_secret_request.py` |
| `AkuityArgocdV1PatchInstanceNotificationSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_notification_secret_request.py` |
| `ArgoCdServicePatchInstanceNotificationSecret1ErrorBody` | `akuity/errors/argo_cd_service_patch_instance_notification_secret1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_secret

- **Route**: `PATCH /api/v1/orgs/{organization_id}/argocd/instances/{id}/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_secret(organization_id: str, id_: str, body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceSecretErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_secret_request.py` |
| `AkuityArgocdV1PatchInstanceSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_secret_request.py` |
| `ArgoCdServicePatchInstanceSecretErrorBody` | `akuity/errors/argo_cd_service_patch_instance_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_secret_1

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/secret`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_secret_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchInstanceSecret1ErrorBody]`
- **Error**: `ArgoCdServicePatchInstanceSecret1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceSecretRequest` | `akuity/models/akuity_argocd_v1_patch_instance_secret_request.py` |
| `AkuityArgocdV1PatchInstanceSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_instance_secret_request.py` |
| `ArgoCdServicePatchInstanceSecret1ErrorBody` | `akuity/errors/argo_cd_service_patch_instance_secret1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_1

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_1(organization_id: str, workspace_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1PatchInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstance1ErrorBody]`
- **Error**: `ArgoCdServicePatchInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceResponse` | `akuity/models/akuity_argocd_v1_patch_instance_response.py` |
| `ArgoCdServicePatchInstance1ErrorBody` | `akuity/errors/argo_cd_service_patch_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_instance_2

- **Route**: `PATCH /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_instance_2(organization_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1PatchInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstance2ErrorBody]`
- **Error**: `ArgoCdServicePatchInstance2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchInstanceResponse` | `akuity/models/akuity_argocd_v1_patch_instance_response.py` |
| `ArgoCdServicePatchInstance2ErrorBody` | `akuity/errors/argo_cd_service_patch_instance2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_patch_managed_secret

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_patch_managed_secret(organization_id: str, workspace_id: str, instance_id: str, name: str, body: AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServicePatchManagedSecretErrorBody]`
- **Error**: `ArgoCdServicePatchManagedSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1PatchManagedSecretRequest` | `akuity/models/akuity_argocd_v1_patch_managed_secret_request.py` |
| `AkuityArgocdV1PatchManagedSecretRequestDict` | `akuity/models/akuity_argocd_v1_patch_managed_secret_request.py` |
| `ArgoCdServicePatchManagedSecretErrorBody` | `akuity/errors/argo_cd_service_patch_managed_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_refresh_instance_addon

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}/refresh`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_refresh_instance_addon(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RefreshInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RefreshInstanceAddonResponse, ArgoCdServiceRefreshInstanceAddonErrorBody]`
- **Error**: `ArgoCdServiceRefreshInstanceAddonErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RefreshInstanceAddonRequest` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonRequestDict` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_response.py` |
| `ArgoCdServiceRefreshInstanceAddonErrorBody` | `akuity/errors/argo_cd_service_refresh_instance_addon_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_refresh_instance_addon_repo

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}/refresh`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_refresh_instance_addon_repo(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RefreshInstanceAddonRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RefreshInstanceAddonRepoResponse, ArgoCdServiceRefreshInstanceAddonRepoErrorBody]`
- **Error**: `ArgoCdServiceRefreshInstanceAddonRepoErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RefreshInstanceAddonRepoRequest` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_repo_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonRepoRequestDict` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_repo_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonRepoResponse` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_repo_response.py` |
| `ArgoCdServiceRefreshInstanceAddonRepoErrorBody` | `akuity/errors/argo_cd_service_refresh_instance_addon_repo_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_refresh_instance_addon_repo_1

- **Route**: `POST /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}/refresh`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_refresh_instance_addon_repo_1(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RefreshInstanceAddonRepoResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RefreshInstanceAddonRepoResponse, ArgoCdServiceRefreshInstanceAddonRepo1ErrorBody]`
- **Error**: `ArgoCdServiceRefreshInstanceAddonRepo1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RefreshInstanceAddonRepoRequest` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_repo_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonRepoRequestDict` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_repo_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonRepoResponse` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_repo_response.py` |
| `ArgoCdServiceRefreshInstanceAddonRepo1ErrorBody` | `akuity/errors/argo_cd_service_refresh_instance_addon_repo1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_refresh_instance_addon_1

- **Route**: `POST /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}/refresh`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_refresh_instance_addon_1(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RefreshInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RefreshInstanceAddonResponse, ArgoCdServiceRefreshInstanceAddon1ErrorBody]`
- **Error**: `ArgoCdServiceRefreshInstanceAddon1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RefreshInstanceAddonRequest` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonRequestDict` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_request.py` |
| `AkuityArgocdV1RefreshInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_refresh_instance_addon_response.py` |
| `ArgoCdServiceRefreshInstanceAddon1ErrorBody` | `akuity/errors/argo_cd_service_refresh_instance_addon1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_regenerate_instance_account_password

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}/regenerate-password`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_regenerate_instance_account_password(organization_id: str, instance_id: str, name: str, body: AkuityArgocdV1RegenerateInstanceAccountPasswordRequest | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RegenerateInstanceAccountPasswordResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RegenerateInstanceAccountPasswordResponse, ArgoCdServiceRegenerateInstanceAccountPasswordErrorBody]`
- **Error**: `ArgoCdServiceRegenerateInstanceAccountPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RegenerateInstanceAccountPasswordRequest` | `akuity/models/akuity_argocd_v1_regenerate_instance_account_password_request.py` |
| `AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict` | `akuity/models/akuity_argocd_v1_regenerate_instance_account_password_request.py` |
| `AkuityArgocdV1RegenerateInstanceAccountPasswordResponse` | `akuity/models/akuity_argocd_v1_regenerate_instance_account_password_response.py` |
| `ArgoCdServiceRegenerateInstanceAccountPasswordErrorBody` | `akuity/errors/argo_cd_service_regenerate_instance_account_password_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_regenerate_instance_account_password_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}/regenerate-password`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_regenerate_instance_account_password_1(organization_id: str, workspace_id: str, instance_id: str, name: str, body: AkuityArgocdV1RegenerateInstanceAccountPasswordRequest | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RegenerateInstanceAccountPasswordResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RegenerateInstanceAccountPasswordResponse, ArgoCdServiceRegenerateInstanceAccountPassword1ErrorBody]`
- **Error**: `ArgoCdServiceRegenerateInstanceAccountPassword1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RegenerateInstanceAccountPasswordRequest` | `akuity/models/akuity_argocd_v1_regenerate_instance_account_password_request.py` |
| `AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict` | `akuity/models/akuity_argocd_v1_regenerate_instance_account_password_request.py` |
| `AkuityArgocdV1RegenerateInstanceAccountPasswordResponse` | `akuity/models/akuity_argocd_v1_regenerate_instance_account_password_response.py` |
| `ArgoCdServiceRegenerateInstanceAccountPassword1ErrorBody` | `akuity/errors/argo_cd_service_regenerate_instance_account_password1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_regenerate_manifests

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/regenerate-manifests`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_regenerate_manifests(organization_id: str, instance_id: str, body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RegenerateManifestsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RegenerateManifestsResponse, ArgoCdServiceRegenerateManifestsErrorBody]`
- **Error**: `ArgoCdServiceRegenerateManifestsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RegenerateManifestsRequest` | `akuity/models/akuity_argocd_v1_regenerate_manifests_request.py` |
| `AkuityArgocdV1RegenerateManifestsRequestDict` | `akuity/models/akuity_argocd_v1_regenerate_manifests_request.py` |
| `AkuityArgocdV1RegenerateManifestsResponse` | `akuity/models/akuity_argocd_v1_regenerate_manifests_response.py` |
| `ArgoCdServiceRegenerateManifestsErrorBody` | `akuity/errors/argo_cd_service_regenerate_manifests_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_regenerate_manifests_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/regenerate-manifests`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_regenerate_manifests_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RegenerateManifestsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RegenerateManifestsResponse, ArgoCdServiceRegenerateManifests1ErrorBody]`
- **Error**: `ArgoCdServiceRegenerateManifests1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RegenerateManifestsRequest` | `akuity/models/akuity_argocd_v1_regenerate_manifests_request.py` |
| `AkuityArgocdV1RegenerateManifestsRequestDict` | `akuity/models/akuity_argocd_v1_regenerate_manifests_request.py` |
| `AkuityArgocdV1RegenerateManifestsResponse` | `akuity/models/akuity_argocd_v1_regenerate_manifests_response.py` |
| `ArgoCdServiceRegenerateManifests1ErrorBody` | `akuity/errors/argo_cd_service_regenerate_manifests1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_rotate_instance_cluster_credentials

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/rotate-credentials`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_rotate_instance_cluster_credentials(organization_id: str, instance_id: str, body: AkuityArgocdV1RotateInstanceClusterCredentialsRequest | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RotateInstanceClusterCredentialsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RotateInstanceClusterCredentialsResponse, ArgoCdServiceRotateInstanceClusterCredentialsErrorBody]`
- **Error**: `ArgoCdServiceRotateInstanceClusterCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RotateInstanceClusterCredentialsRequest` | `akuity/models/akuity_argocd_v1_rotate_instance_cluster_credentials_request.py` |
| `AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict` | `akuity/models/akuity_argocd_v1_rotate_instance_cluster_credentials_request.py` |
| `AkuityArgocdV1RotateInstanceClusterCredentialsResponse` | `akuity/models/akuity_argocd_v1_rotate_instance_cluster_credentials_response.py` |
| `ArgoCdServiceRotateInstanceClusterCredentialsErrorBody` | `akuity/errors/argo_cd_service_rotate_instance_cluster_credentials_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_rotate_instance_cluster_credentials_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/rotate-credentials`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_rotate_instance_cluster_credentials_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1RotateInstanceClusterCredentialsRequest | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1RotateInstanceClusterCredentialsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1RotateInstanceClusterCredentialsResponse, ArgoCdServiceRotateInstanceClusterCredentials1ErrorBody]`
- **Error**: `ArgoCdServiceRotateInstanceClusterCredentials1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1RotateInstanceClusterCredentialsRequest` | `akuity/models/akuity_argocd_v1_rotate_instance_cluster_credentials_request.py` |
| `AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict` | `akuity/models/akuity_argocd_v1_rotate_instance_cluster_credentials_request.py` |
| `AkuityArgocdV1RotateInstanceClusterCredentialsResponse` | `akuity/models/akuity_argocd_v1_rotate_instance_cluster_credentials_response.py` |
| `ArgoCdServiceRotateInstanceClusterCredentials1ErrorBody` | `akuity/errors/argo_cd_service_rotate_instance_cluster_credentials1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_set_cluster_maintenance_mode

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/set-maintenance-mode`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_set_cluster_maintenance_mode(organization_id: str, instance_id: str, body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceSetClusterMaintenanceModeErrorBody]`
- **Error**: `ArgoCdServiceSetClusterMaintenanceModeErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1SetClusterMaintenanceModeRequest` | `akuity/models/akuity_argocd_v1_set_cluster_maintenance_mode_request.py` |
| `AkuityArgocdV1SetClusterMaintenanceModeRequestDict` | `akuity/models/akuity_argocd_v1_set_cluster_maintenance_mode_request.py` |
| `ArgoCdServiceSetClusterMaintenanceModeErrorBody` | `akuity/errors/argo_cd_service_set_cluster_maintenance_mode_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_set_cluster_maintenance_mode_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/set-maintenance-mode`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_set_cluster_maintenance_mode_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceSetClusterMaintenanceMode1ErrorBody]`
- **Error**: `ArgoCdServiceSetClusterMaintenanceMode1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1SetClusterMaintenanceModeRequest` | `akuity/models/akuity_argocd_v1_set_cluster_maintenance_mode_request.py` |
| `AkuityArgocdV1SetClusterMaintenanceModeRequestDict` | `akuity/models/akuity_argocd_v1_set_cluster_maintenance_mode_request.py` |
| `ArgoCdServiceSetClusterMaintenanceMode1ErrorBody` | `akuity/errors/argo_cd_service_set_cluster_maintenance_mode1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_addon_marketplace_install

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_addon_marketplace_install(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateAddonMarketplaceInstallResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateAddonMarketplaceInstallResponse, ArgoCdServiceUpdateAddonMarketplaceInstallErrorBody]`
- **Error**: `ArgoCdServiceUpdateAddonMarketplaceInstallErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateAddonMarketplaceInstallRequest` | `akuity/models/akuity_argocd_v1_update_addon_marketplace_install_request.py` |
| `AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict` | `akuity/models/akuity_argocd_v1_update_addon_marketplace_install_request.py` |
| `AkuityArgocdV1UpdateAddonMarketplaceInstallResponse` | `akuity/models/akuity_argocd_v1_update_addon_marketplace_install_response.py` |
| `ArgoCdServiceUpdateAddonMarketplaceInstallErrorBody` | `akuity/errors/argo_cd_service_update_addon_marketplace_install_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_addon_marketplace_install_1

- **Route**: `POST /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_addon_marketplace_install_1(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateAddonMarketplaceInstallResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateAddonMarketplaceInstallResponse, ArgoCdServiceUpdateAddonMarketplaceInstall1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateAddonMarketplaceInstall1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateAddonMarketplaceInstallRequest` | `akuity/models/akuity_argocd_v1_update_addon_marketplace_install_request.py` |
| `AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict` | `akuity/models/akuity_argocd_v1_update_addon_marketplace_install_request.py` |
| `AkuityArgocdV1UpdateAddonMarketplaceInstallResponse` | `akuity/models/akuity_argocd_v1_update_addon_marketplace_install_response.py` |
| `ArgoCdServiceUpdateAddonMarketplaceInstall1ErrorBody` | `akuity/errors/argo_cd_service_update_addon_marketplace_install1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceResponse, ArgoCdServiceUpdateInstanceErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceRequest` | `akuity/models/akuity_argocd_v1_update_instance_request.py` |
| `AkuityArgocdV1UpdateInstanceRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_request.py` |
| `AkuityArgocdV1UpdateInstanceResponse` | `akuity/models/akuity_argocd_v1_update_instance_response.py` |
| `ArgoCdServiceUpdateInstanceErrorBody` | `akuity/errors/argo_cd_service_update_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_account_password

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}/password`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_account_password(organization_id: str, instance_id: str, name: str, body: AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceAccountPasswordErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceAccountPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceAccountPasswordRequest` | `akuity/models/akuity_argocd_v1_update_instance_account_password_request.py` |
| `AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_account_password_request.py` |
| `ArgoCdServiceUpdateInstanceAccountPasswordErrorBody` | `akuity/errors/argo_cd_service_update_instance_account_password_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_account_password_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}/password`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_account_password_1(organization_id: str, workspace_id: str, instance_id: str, name: str, body: AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceAccountPassword1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceAccountPassword1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceAccountPasswordRequest` | `akuity/models/akuity_argocd_v1_update_instance_account_password_request.py` |
| `AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_account_password_request.py` |
| `ArgoCdServiceUpdateInstanceAccountPassword1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_account_password1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_addon

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_addon(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceAddonResponse, ArgoCdServiceUpdateInstanceAddonErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceAddonErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceAddonRequest` | `akuity/models/akuity_argocd_v1_update_instance_addon_request.py` |
| `AkuityArgocdV1UpdateInstanceAddonRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_addon_request.py` |
| `AkuityArgocdV1UpdateInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_update_instance_addon_response.py` |
| `ArgoCdServiceUpdateInstanceAddonErrorBody` | `akuity/errors/argo_cd_service_update_instance_addon_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_addon_1

- **Route**: `PUT /ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_addon_1(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceAddonResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceAddonResponse, ArgoCdServiceUpdateInstanceAddon1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceAddon1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceAddonRequest` | `akuity/models/akuity_argocd_v1_update_instance_addon_request.py` |
| `AkuityArgocdV1UpdateInstanceAddonRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_addon_request.py` |
| `AkuityArgocdV1UpdateInstanceAddonResponse` | `akuity/models/akuity_argocd_v1_update_instance_addon_response.py` |
| `ArgoCdServiceUpdateInstanceAddon1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_addon1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_css

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/css`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_css(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceCssResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceCssResponse, ArgoCdServiceUpdateInstanceCssErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceCssErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceCssRequest` | `akuity/models/akuity_argocd_v1_update_instance_css_request.py` |
| `AkuityArgocdV1UpdateInstanceCssRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_css_request.py` |
| `AkuityArgocdV1UpdateInstanceCssResponse` | `akuity/models/akuity_argocd_v1_update_instance_css_response.py` |
| `ArgoCdServiceUpdateInstanceCssErrorBody` | `akuity/errors/argo_cd_service_update_instance_css_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_css_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/css`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_css_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceCssResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceCssResponse, ArgoCdServiceUpdateInstanceCss1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceCss1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceCssRequest` | `akuity/models/akuity_argocd_v1_update_instance_css_request.py` |
| `AkuityArgocdV1UpdateInstanceCssRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_css_request.py` |
| `AkuityArgocdV1UpdateInstanceCssResponse` | `akuity/models/akuity_argocd_v1_update_instance_css_response.py` |
| `ArgoCdServiceUpdateInstanceCss1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_css1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_cluster

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_cluster(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceClusterResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceClusterResponse, ArgoCdServiceUpdateInstanceClusterErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClusterErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClusterRequest` | `akuity/models/akuity_argocd_v1_update_instance_cluster_request.py` |
| `AkuityArgocdV1UpdateInstanceClusterRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_cluster_request.py` |
| `AkuityArgocdV1UpdateInstanceClusterResponse` | `akuity/models/akuity_argocd_v1_update_instance_cluster_response.py` |
| `ArgoCdServiceUpdateInstanceClusterErrorBody` | `akuity/errors/argo_cd_service_update_instance_cluster_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_cluster_support_access

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/support-access`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_cluster_support_access(organization_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClusterSupportAccessErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClusterSupportAccessErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest` | `akuity/models/akuity_argocd_v1_update_instance_cluster_support_access_request.py` |
| `AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_cluster_support_access_request.py` |
| `ArgoCdServiceUpdateInstanceClusterSupportAccessErrorBody` | `akuity/errors/argo_cd_service_update_instance_cluster_support_access_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_cluster_support_access_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/support-access`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_cluster_support_access_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest` | `akuity/models/akuity_argocd_v1_update_instance_cluster_support_access_request.py` |
| `AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_cluster_support_access_request.py` |
| `ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_cluster_support_access1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_cluster_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_cluster_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceClusterResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceClusterResponse, ArgoCdServiceUpdateInstanceCluster1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceCluster1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClusterRequest` | `akuity/models/akuity_argocd_v1_update_instance_cluster_request.py` |
| `AkuityArgocdV1UpdateInstanceClusterRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_cluster_request.py` |
| `AkuityArgocdV1UpdateInstanceClusterResponse` | `akuity/models/akuity_argocd_v1_update_instance_cluster_response.py` |
| `ArgoCdServiceUpdateInstanceCluster1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_cluster1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_clusters

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_clusters(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceClustersResponse, ArgoCdServiceUpdateInstanceClustersErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClustersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClustersRequest` | `akuity/models/akuity_argocd_v1_update_instance_clusters_request.py` |
| `AkuityArgocdV1UpdateInstanceClustersRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_clusters_request.py` |
| `AkuityArgocdV1UpdateInstanceClustersResponse` | `akuity/models/akuity_argocd_v1_update_instance_clusters_response.py` |
| `ArgoCdServiceUpdateInstanceClustersErrorBody` | `akuity/errors/argo_cd_service_update_instance_clusters_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_clusters_agent_version

- **Route**: `POST /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/agent-version`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_clusters_agent_version(organization_id: str, instance_id: str, body: AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClustersAgentVersionErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClustersAgentVersionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest` | `akuity/models/akuity_argocd_v1_update_instance_clusters_agent_version_request.py` |
| `AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_clusters_agent_version_request.py` |
| `ArgoCdServiceUpdateInstanceClustersAgentVersionErrorBody` | `akuity/errors/argo_cd_service_update_instance_clusters_agent_version_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_clusters_agent_version_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/agent-version`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_clusters_agent_version_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest` | `akuity/models/akuity_argocd_v1_update_instance_clusters_agent_version_request.py` |
| `AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_clusters_agent_version_request.py` |
| `ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_clusters_agent_version1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_clusters_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_clusters_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceClustersResponse, ArgoCdServiceUpdateInstanceClusters1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceClusters1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceClustersRequest` | `akuity/models/akuity_argocd_v1_update_instance_clusters_request.py` |
| `AkuityArgocdV1UpdateInstanceClustersRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_clusters_request.py` |
| `AkuityArgocdV1UpdateInstanceClustersResponse` | `akuity/models/akuity_argocd_v1_update_instance_clusters_response.py` |
| `ArgoCdServiceUpdateInstanceClusters1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_clusters1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_config_management_plugins

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/config-management-plugins`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_config_management_plugins(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceConfigManagementPluginsErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceConfigManagementPluginsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest` | `akuity/models/akuity_argocd_v1_update_instance_config_management_plugins_request.py` |
| `AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_config_management_plugins_request.py` |
| `ArgoCdServiceUpdateInstanceConfigManagementPluginsErrorBody` | `akuity/errors/argo_cd_service_update_instance_config_management_plugins_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_config_management_plugins_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/config-management-plugins`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_config_management_plugins_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceConfigManagementPlugins1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceConfigManagementPlugins1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest` | `akuity/models/akuity_argocd_v1_update_instance_config_management_plugins_request.py` |
| `AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_config_management_plugins_request.py` |
| `ArgoCdServiceUpdateInstanceConfigManagementPlugins1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_config_management_plugins1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_image_updater_config

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/config`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_image_updater_config(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterConfigErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceImageUpdaterConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_config_request.py` |
| `AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_config_request.py` |
| `ArgoCdServiceUpdateInstanceImageUpdaterConfigErrorBody` | `akuity/errors/argo_cd_service_update_instance_image_updater_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_image_updater_config_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/config`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_image_updater_config_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterConfig1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceImageUpdaterConfig1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_config_request.py` |
| `AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_config_request.py` |
| `ArgoCdServiceUpdateInstanceImageUpdaterConfig1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_image_updater_config1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_image_updater_ssh_config

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/ssh-config`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_image_updater_ssh_config(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterSshConfigErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceImageUpdaterSshConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_ssh_config_request.py` |
| `AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_ssh_config_request.py` |
| `ArgoCdServiceUpdateInstanceImageUpdaterSshConfigErrorBody` | `akuity/errors/argo_cd_service_update_instance_image_updater_ssh_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_image_updater_ssh_config_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/ssh-config`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_image_updater_ssh_config_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterSshConfig1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceImageUpdaterSshConfig1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_ssh_config_request.py` |
| `AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_image_updater_ssh_config_request.py` |
| `ArgoCdServiceUpdateInstanceImageUpdaterSshConfig1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_image_updater_ssh_config1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_notification_config

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_notification_config(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceNotificationConfigRequest | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceNotificationConfigErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceNotificationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceNotificationConfigRequest` | `akuity/models/akuity_argocd_v1_update_instance_notification_config_request.py` |
| `AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_notification_config_request.py` |
| `ArgoCdServiceUpdateInstanceNotificationConfigErrorBody` | `akuity/errors/argo_cd_service_update_instance_notification_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_notification_config_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_notification_config_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceNotificationConfigRequest | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceNotificationConfig1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceNotificationConfig1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceNotificationConfigRequest` | `akuity/models/akuity_argocd_v1_update_instance_notification_config_request.py` |
| `AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_notification_config_request.py` |
| `ArgoCdServiceUpdateInstanceNotificationConfig1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_notification_config1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_resource_customizations

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/resource-customizations`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_resource_customizations(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceResourceCustomizationsErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceResourceCustomizationsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest` | `akuity/models/akuity_argocd_v1_update_instance_resource_customizations_request.py` |
| `AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_resource_customizations_request.py` |
| `ArgoCdServiceUpdateInstanceResourceCustomizationsErrorBody` | `akuity/errors/argo_cd_service_update_instance_resource_customizations_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_resource_customizations_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/resource-customizations`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_resource_customizations_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceResourceCustomizations1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceResourceCustomizations1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest` | `akuity/models/akuity_argocd_v1_update_instance_resource_customizations_request.py` |
| `AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_resource_customizations_request.py` |
| `ArgoCdServiceUpdateInstanceResourceCustomizations1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_resource_customizations1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_workspace

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{id}/transfer`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_workspace(organization_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceWorkspaceErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceWorkspaceRequest` | `akuity/models/akuity_argocd_v1_update_instance_workspace_request.py` |
| `AkuityArgocdV1UpdateInstanceWorkspaceRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_workspace_request.py` |
| `ArgoCdServiceUpdateInstanceWorkspaceErrorBody` | `akuity/errors/argo_cd_service_update_instance_workspace_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_workspace_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/transfer`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_workspace_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceWorkspace1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstanceWorkspace1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceWorkspaceRequest` | `akuity/models/akuity_argocd_v1_update_instance_workspace_request.py` |
| `AkuityArgocdV1UpdateInstanceWorkspaceRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_workspace_request.py` |
| `ArgoCdServiceUpdateInstanceWorkspace1ErrorBody` | `akuity/errors/argo_cd_service_update_instance_workspace1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_instance_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_instance_1(organization_id: str, workspace_id: str, id_: str, body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpdateInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpdateInstanceResponse, ArgoCdServiceUpdateInstance1ErrorBody]`
- **Error**: `ArgoCdServiceUpdateInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateInstanceRequest` | `akuity/models/akuity_argocd_v1_update_instance_request.py` |
| `AkuityArgocdV1UpdateInstanceRequestDict` | `akuity/models/akuity_argocd_v1_update_instance_request.py` |
| `AkuityArgocdV1UpdateInstanceResponse` | `akuity/models/akuity_argocd_v1_update_instance_response.py` |
| `ArgoCdServiceUpdateInstance1ErrorBody` | `akuity/errors/argo_cd_service_update_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_update_managed_secret

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_update_managed_secret(organization_id: str, workspace_id: str, instance_id: str, name: str, body: AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ArgoCdServiceUpdateManagedSecretErrorBody]`
- **Error**: `ArgoCdServiceUpdateManagedSecretErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpdateManagedSecretRequest` | `akuity/models/akuity_argocd_v1_update_managed_secret_request.py` |
| `AkuityArgocdV1UpdateManagedSecretRequestDict` | `akuity/models/akuity_argocd_v1_update_managed_secret_request.py` |
| `ArgoCdServiceUpdateManagedSecretErrorBody` | `akuity/errors/argo_cd_service_update_managed_secret_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_upsert_instance_account

- **Route**: `PUT /api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_upsert_instance_account(organization_id: str, instance_id: str, name: str, body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpsertInstanceAccountResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpsertInstanceAccountResponse, ArgoCdServiceUpsertInstanceAccountErrorBody]`
- **Error**: `ArgoCdServiceUpsertInstanceAccountErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpsertInstanceAccountRequest` | `akuity/models/akuity_argocd_v1_upsert_instance_account_request.py` |
| `AkuityArgocdV1UpsertInstanceAccountRequestDict` | `akuity/models/akuity_argocd_v1_upsert_instance_account_request.py` |
| `AkuityArgocdV1UpsertInstanceAccountResponse` | `akuity/models/akuity_argocd_v1_upsert_instance_account_response.py` |
| `ArgoCdServiceUpsertInstanceAccountErrorBody` | `akuity/errors/argo_cd_service_upsert_instance_account_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_upsert_instance_account_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_upsert_instance_account_1(organization_id: str, workspace_id: str, instance_id: str, name: str, body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `name`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityArgocdV1UpsertInstanceAccountResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1UpsertInstanceAccountResponse, ArgoCdServiceUpsertInstanceAccount1ErrorBody]`
- **Error**: `ArgoCdServiceUpsertInstanceAccount1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1UpsertInstanceAccountRequest` | `akuity/models/akuity_argocd_v1_upsert_instance_account_request.py` |
| `AkuityArgocdV1UpsertInstanceAccountRequestDict` | `akuity/models/akuity_argocd_v1_upsert_instance_account_request.py` |
| `AkuityArgocdV1UpsertInstanceAccountResponse` | `akuity/models/akuity_argocd_v1_upsert_instance_account_response.py` |
| `ArgoCdServiceUpsertInstanceAccount1ErrorBody` | `akuity/errors/argo_cd_service_upsert_instance_account1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_addon_marketplace_installs

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_addon_marketplace_installs(organization_id: str, workspace_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path
- **Returns (parsed)**: `AkuityArgocdV1WatchAddonMarketplaceInstallsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchAddonMarketplaceInstallsResponse, ArgoCdServiceWatchAddonMarketplaceInstallsErrorBody]`
- **Error**: `ArgoCdServiceWatchAddonMarketplaceInstallsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchAddonMarketplaceInstallsResponse` | `akuity/models/akuity_argocd_v1_watch_addon_marketplace_installs_response.py` |
| `ArgoCdServiceWatchAddonMarketplaceInstallsErrorBody` | `akuity/errors/argo_cd_service_watch_addon_marketplace_installs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_addon_marketplace_installs_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_addon_marketplace_installs_1(organization_id: str, instance_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1WatchAddonMarketplaceInstallsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchAddonMarketplaceInstallsResponse, ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody]`
- **Error**: `ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchAddonMarketplaceInstallsResponse` | `akuity/models/akuity_argocd_v1_watch_addon_marketplace_installs_response.py` |
| `ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody` | `akuity/errors/argo_cd_service_watch_addon_marketplace_installs1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instance_addon_repos

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instance_addon_repos(organization_id: str, workspace_id: str, instance_id: str, *, addon_repo_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `addon_repo_id` — query `addonRepoId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstanceAddonReposResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstanceAddonReposResponse, ArgoCdServiceWatchInstanceAddonReposErrorBody]`
- **Error**: `ArgoCdServiceWatchInstanceAddonReposErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstanceAddonReposResponse` | `akuity/models/akuity_argocd_v1_watch_instance_addon_repos_response.py` |
| `ArgoCdServiceWatchInstanceAddonReposErrorBody` | `akuity/errors/argo_cd_service_watch_instance_addon_repos_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instance_addon_repos_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instance_addon_repos_1(organization_id: str, instance_id: str, *, workspace_id: str | None = None, addon_repo_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId` · `addon_repo_id` — query `addonRepoId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstanceAddonReposResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstanceAddonReposResponse, ArgoCdServiceWatchInstanceAddonRepos1ErrorBody]`
- **Error**: `ArgoCdServiceWatchInstanceAddonRepos1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstanceAddonReposResponse` | `akuity/models/akuity_argocd_v1_watch_instance_addon_repos_response.py` |
| `ArgoCdServiceWatchInstanceAddonRepos1ErrorBody` | `akuity/errors/argo_cd_service_watch_instance_addon_repos1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instance_addons

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instance_addons(organization_id: str, workspace_id: str, instance_id: str, *, addon_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `addon_id` — query `addonId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstanceAddonsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstanceAddonsResponse, ArgoCdServiceWatchInstanceAddonsErrorBody]`
- **Error**: `ArgoCdServiceWatchInstanceAddonsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstanceAddonsResponse` | `akuity/models/akuity_argocd_v1_watch_instance_addons_response.py` |
| `ArgoCdServiceWatchInstanceAddonsErrorBody` | `akuity/errors/argo_cd_service_watch_instance_addons_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instance_addons_1

- **Route**: `GET /ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addons`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instance_addons_1(organization_id: str, instance_id: str, *, workspace_id: str | None = None, addon_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId` · `addon_id` — query `addonId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstanceAddonsResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstanceAddonsResponse, ArgoCdServiceWatchInstanceAddons1ErrorBody]`
- **Error**: `ArgoCdServiceWatchInstanceAddons1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstanceAddonsResponse` | `akuity/models/akuity_argocd_v1_watch_instance_addons_response.py` |
| `ArgoCdServiceWatchInstanceAddons1ErrorBody` | `akuity/errors/argo_cd_service_watch_instance_addons1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instance_clusters

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/argocd/instances/{instance_id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instance_clusters(organization_id: str, instance_id: str, *, cluster_id: str | None = None, min_cluster_name: str | None = None, max_cluster_name: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `cluster_id` — query `clusterId` · `min_cluster_name` — query `minClusterName` · `max_cluster_name` — query `maxClusterName` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstanceClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstanceClustersResponse, ArgoCdServiceWatchInstanceClustersErrorBody]`
- **Error**: `ArgoCdServiceWatchInstanceClustersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstanceClustersResponse` | `akuity/models/akuity_argocd_v1_watch_instance_clusters_response.py` |
| `ArgoCdServiceWatchInstanceClustersErrorBody` | `akuity/errors/argo_cd_service_watch_instance_clusters_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instance_clusters_1

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instance_clusters_1(organization_id: str, workspace_id: str, instance_id: str, *, cluster_id: str | None = None, min_cluster_name: str | None = None, max_cluster_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `cluster_id` — query `clusterId` · `min_cluster_name` — query `minClusterName` · `max_cluster_name` — query `maxClusterName`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstanceClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstanceClustersResponse, ArgoCdServiceWatchInstanceClusters1ErrorBody]`
- **Error**: `ArgoCdServiceWatchInstanceClusters1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstanceClustersResponse` | `akuity/models/akuity_argocd_v1_watch_instance_clusters_response.py` |
| `ArgoCdServiceWatchInstanceClusters1ErrorBody` | `akuity/errors/argo_cd_service_watch_instance_clusters1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instances

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instances(organization_id: str, *, instance_id: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstancesResponse, ArgoCdServiceWatchInstancesErrorBody]`
- **Error**: `ArgoCdServiceWatchInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstancesResponse` | `akuity/models/akuity_argocd_v1_watch_instances_response.py` |
| `ArgoCdServiceWatchInstancesErrorBody` | `akuity/errors/argo_cd_service_watch_instances_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.argo_cd_service.argo_cd_service_watch_instances_1

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances`
- **Auth**: `basic_auth`
- **Signature**: `def argo_cd_service_watch_instances_1(organization_id: str, workspace_id: str, *, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — query `instanceId`
- **Returns (parsed)**: `AkuityArgocdV1WatchInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityArgocdV1WatchInstancesResponse, ArgoCdServiceWatchInstances1ErrorBody]`
- **Error**: `ArgoCdServiceWatchInstances1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityArgocdV1WatchInstancesResponse` | `akuity/models/akuity_argocd_v1_watch_instances_response.py` |
| `ArgoCdServiceWatchInstances1ErrorBody` | `akuity/errors/argo_cd_service_watch_instances1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

