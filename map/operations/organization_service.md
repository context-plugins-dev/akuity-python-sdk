<!-- Generated file — do not edit; regenerated with the SDK. -->

# OrganizationService — operations

Accessor: `client.organization_service` · Source: `akuity/apis/organization_service.py` · 192 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.organization_service.organization_service_add_team_member

- **Route**: `POST /api/v1/orgs/{organization_id}/teams/{team_name}/members`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_add_team_member(organization_id: str, team_name: str, body: AkuityOrganizationV1AddTeamMemberRequest | AkuityOrganizationV1AddTeamMemberRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `team_name`, `body`
- **Params**: `organization_id` — path · `team_name` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1AddTeamMemberResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1AddTeamMemberResponse, OrganizationServiceAddTeamMemberErrorBody]`
- **Error**: `OrganizationServiceAddTeamMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1AddTeamMemberRequest` | `akuity/models/akuity_organization_v1_add_team_member_request.py` |
| `AkuityOrganizationV1AddTeamMemberRequestDict` | `akuity/models/akuity_organization_v1_add_team_member_request.py` |
| `AkuityOrganizationV1AddTeamMemberResponse` | `akuity/models/akuity_organization_v1_add_team_member_response.py` |
| `OrganizationServiceAddTeamMemberErrorBody` | `akuity/errors/organization_service_add_team_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_add_workspace_member

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/member`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_add_workspace_member(organization_id: str, workspace_id: str, body: AkuityOrganizationV1AddWorkspaceMemberRequest | AkuityOrganizationV1AddWorkspaceMemberRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1AddWorkspaceMemberResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1AddWorkspaceMemberResponse, OrganizationServiceAddWorkspaceMemberErrorBody]`
- **Error**: `OrganizationServiceAddWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1AddWorkspaceMemberRequest` | `akuity/models/akuity_organization_v1_add_workspace_member_request.py` |
| `AkuityOrganizationV1AddWorkspaceMemberRequestDict` | `akuity/models/akuity_organization_v1_add_workspace_member_request.py` |
| `AkuityOrganizationV1AddWorkspaceMemberResponse` | `akuity/models/akuity_organization_v1_add_workspace_member_response.py` |
| `OrganizationServiceAddWorkspaceMemberErrorBody` | `akuity/errors/organization_service_add_workspace_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_billing_checkout

- **Route**: `POST /api/v1/organizations/{id}/checkout`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_billing_checkout(id_: str, body: AkuityOrganizationV1BillingCheckoutRequest | AkuityOrganizationV1BillingCheckoutRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1BillingCheckoutResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1BillingCheckoutResponse, OrganizationServiceBillingCheckoutErrorBody]`
- **Error**: `OrganizationServiceBillingCheckoutErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1BillingCheckoutRequest` | `akuity/models/akuity_organization_v1_billing_checkout_request.py` |
| `AkuityOrganizationV1BillingCheckoutRequestDict` | `akuity/models/akuity_organization_v1_billing_checkout_request.py` |
| `AkuityOrganizationV1BillingCheckoutResponse` | `akuity/models/akuity_organization_v1_billing_checkout_response.py` |
| `OrganizationServiceBillingCheckoutErrorBody` | `akuity/errors/organization_service_billing_checkout_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_cancel_subscription

- **Route**: `POST /api/v1/organizations/{organization_id}/billing/subscription/cancel`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_cancel_subscription(organization_id: str, body: AkuityOrganizationV1CancelSubscriptionRequest | AkuityOrganizationV1CancelSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceCancelSubscriptionErrorBody]`
- **Error**: `OrganizationServiceCancelSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CancelSubscriptionRequest` | `akuity/models/akuity_organization_v1_cancel_subscription_request.py` |
| `AkuityOrganizationV1CancelSubscriptionRequestDict` | `akuity/models/akuity_organization_v1_cancel_subscription_request.py` |
| `OrganizationServiceCancelSubscriptionErrorBody` | `akuity/errors/organization_service_cancel_subscription_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_ai_conversation

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/conversations`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_ai_conversation(organization_id: str, body: AkuityOrganizationV1CreateAiConversationRequest | AkuityOrganizationV1CreateAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateAiConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateAiConversationResponse, OrganizationServiceCreateAiConversationErrorBody]`
- **Error**: `OrganizationServiceCreateAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateAiConversationRequest` | `akuity/models/akuity_organization_v1_create_ai_conversation_request.py` |
| `AkuityOrganizationV1CreateAiConversationRequestDict` | `akuity/models/akuity_organization_v1_create_ai_conversation_request.py` |
| `AkuityOrganizationV1CreateAiConversationResponse` | `akuity/models/akuity_organization_v1_create_ai_conversation_response.py` |
| `OrganizationServiceCreateAiConversationErrorBody` | `akuity/errors/organization_service_create_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_ai_conversation_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_ai_conversation_1(organization_id: str, body: AkuityOrganizationV1CreateAiConversationRequest | AkuityOrganizationV1CreateAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateAiConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateAiConversationResponse, OrganizationServiceCreateAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceCreateAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateAiConversationRequest` | `akuity/models/akuity_organization_v1_create_ai_conversation_request.py` |
| `AkuityOrganizationV1CreateAiConversationRequestDict` | `akuity/models/akuity_organization_v1_create_ai_conversation_request.py` |
| `AkuityOrganizationV1CreateAiConversationResponse` | `akuity/models/akuity_organization_v1_create_ai_conversation_response.py` |
| `OrganizationServiceCreateAiConversation1ErrorBody` | `akuity/errors/organization_service_create_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_ai_message

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/conversations/{conversation_id}/messages`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_ai_message(organization_id: str, conversation_id: str, body: AkuityOrganizationV1CreateAiMessageRequest | AkuityOrganizationV1CreateAiMessageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceCreateAiMessageErrorBody]`
- **Error**: `OrganizationServiceCreateAiMessageErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateAiMessageRequest` | `akuity/models/akuity_organization_v1_create_ai_message_request.py` |
| `AkuityOrganizationV1CreateAiMessageRequestDict` | `akuity/models/akuity_organization_v1_create_ai_message_request.py` |
| `OrganizationServiceCreateAiMessageErrorBody` | `akuity/errors/organization_service_create_ai_message_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_ai_message_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{conversation_id}/messages`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_ai_message_1(organization_id: str, conversation_id: str, body: AkuityOrganizationV1CreateAiMessageRequest | AkuityOrganizationV1CreateAiMessageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceCreateAiMessage1ErrorBody]`
- **Error**: `OrganizationServiceCreateAiMessage1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateAiMessageRequest` | `akuity/models/akuity_organization_v1_create_ai_message_request.py` |
| `AkuityOrganizationV1CreateAiMessageRequestDict` | `akuity/models/akuity_organization_v1_create_ai_message_request.py` |
| `OrganizationServiceCreateAiMessage1ErrorBody` | `akuity/errors/organization_service_create_ai_message1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_custom_role

- **Route**: `POST /api/v1/organizations/{organization_id}/custom-roles`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_custom_role(organization_id: str, body: AkuityOrganizationV1CreateCustomRoleRequest | AkuityOrganizationV1CreateCustomRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateCustomRoleResponse, OrganizationServiceCreateCustomRoleErrorBody]`
- **Error**: `OrganizationServiceCreateCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateCustomRoleRequest` | `akuity/models/akuity_organization_v1_create_custom_role_request.py` |
| `AkuityOrganizationV1CreateCustomRoleRequestDict` | `akuity/models/akuity_organization_v1_create_custom_role_request.py` |
| `AkuityOrganizationV1CreateCustomRoleResponse` | `akuity/models/akuity_organization_v1_create_custom_role_response.py` |
| `OrganizationServiceCreateCustomRoleErrorBody` | `akuity/errors/organization_service_create_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_incident

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/incidents`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_incident(organization_id: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceCreateIncidentErrorBody]`
- **Error**: `OrganizationServiceCreateIncidentErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceCreateIncidentErrorBody` | `akuity/errors/organization_service_create_incident_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_notification_config

- **Route**: `POST /api/v1/orgs/{organization_id}/notification-configs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_notification_config(organization_id: str, body: AkuityOrganizationV1CreateNotificationConfigRequest | AkuityOrganizationV1CreateNotificationConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateNotificationConfigResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateNotificationConfigResponse, OrganizationServiceCreateNotificationConfigErrorBody]`
- **Error**: `OrganizationServiceCreateNotificationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateNotificationConfigRequest` | `akuity/models/akuity_organization_v1_create_notification_config_request.py` |
| `AkuityOrganizationV1CreateNotificationConfigRequestDict` | `akuity/models/akuity_organization_v1_create_notification_config_request.py` |
| `AkuityOrganizationV1CreateNotificationConfigResponse` | `akuity/models/akuity_organization_v1_create_notification_config_response.py` |
| `OrganizationServiceCreateNotificationConfigErrorBody` | `akuity/errors/organization_service_create_notification_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_organization

- **Route**: `POST /api/v1/organizations`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_organization(body: AkuityOrganizationV1CreateOrganizationRequest | AkuityOrganizationV1CreateOrganizationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateOrganizationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateOrganizationResponse, OrganizationServiceCreateOrganizationErrorBody]`
- **Error**: `OrganizationServiceCreateOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateOrganizationRequest` | `akuity/models/akuity_organization_v1_create_organization_request.py` |
| `AkuityOrganizationV1CreateOrganizationRequestDict` | `akuity/models/akuity_organization_v1_create_organization_request.py` |
| `AkuityOrganizationV1CreateOrganizationResponse` | `akuity/models/akuity_organization_v1_create_organization_response.py` |
| `OrganizationServiceCreateOrganizationErrorBody` | `akuity/errors/organization_service_create_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_organization_api_key

- **Route**: `POST /api/v1/organizations/{id}/apikeys`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_organization_api_key(id_: str, body: AkuityOrganizationV1CreateOrganizationApiKeyRequest | AkuityOrganizationV1CreateOrganizationApiKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateOrganizationApiKeyResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateOrganizationApiKeyResponse, OrganizationServiceCreateOrganizationApiKeyErrorBody]`
- **Error**: `OrganizationServiceCreateOrganizationApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateOrganizationApiKeyRequest` | `akuity/models/akuity_organization_v1_create_organization_api_key_request.py` |
| `AkuityOrganizationV1CreateOrganizationApiKeyRequestDict` | `akuity/models/akuity_organization_v1_create_organization_api_key_request.py` |
| `AkuityOrganizationV1CreateOrganizationApiKeyResponse` | `akuity/models/akuity_organization_v1_create_organization_api_key_response.py` |
| `OrganizationServiceCreateOrganizationApiKeyErrorBody` | `akuity/errors/organization_service_create_organization_api_key_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_team

- **Route**: `POST /api/v1/orgs/{organization_id}/teams`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_team(organization_id: str, body: AkuityOrganizationV1CreateTeamRequest | AkuityOrganizationV1CreateTeamRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateTeamResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateTeamResponse, OrganizationServiceCreateTeamErrorBody]`
- **Error**: `OrganizationServiceCreateTeamErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateTeamRequest` | `akuity/models/akuity_organization_v1_create_team_request.py` |
| `AkuityOrganizationV1CreateTeamRequestDict` | `akuity/models/akuity_organization_v1_create_team_request.py` |
| `AkuityOrganizationV1CreateTeamResponse` | `akuity/models/akuity_organization_v1_create_team_response.py` |
| `OrganizationServiceCreateTeamErrorBody` | `akuity/errors/organization_service_create_team_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_workspace

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_workspace(organization_id: str, body: AkuityOrganizationV1CreateWorkspaceRequest | AkuityOrganizationV1CreateWorkspaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateWorkspaceResponse, OrganizationServiceCreateWorkspaceErrorBody]`
- **Error**: `OrganizationServiceCreateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateWorkspaceRequest` | `akuity/models/akuity_organization_v1_create_workspace_request.py` |
| `AkuityOrganizationV1CreateWorkspaceRequestDict` | `akuity/models/akuity_organization_v1_create_workspace_request.py` |
| `AkuityOrganizationV1CreateWorkspaceResponse` | `akuity/models/akuity_organization_v1_create_workspace_response.py` |
| `OrganizationServiceCreateWorkspaceErrorBody` | `akuity/errors/organization_service_create_workspace_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_workspace_api_key

- **Route**: `POST /api/v1/organizations/{id}/workspaces/{workspace_id}/apikeys`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_workspace_api_key(id_: str, workspace_id: str, body: AkuityOrganizationV1CreateWorkspaceApiKeyRequest | AkuityOrganizationV1CreateWorkspaceApiKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `workspace_id`, `body`
- **Params**: `id_` — path `id` · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateWorkspaceApiKeyResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateWorkspaceApiKeyResponse, OrganizationServiceCreateWorkspaceApiKeyErrorBody]`
- **Error**: `OrganizationServiceCreateWorkspaceApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateWorkspaceApiKeyRequest` | `akuity/models/akuity_organization_v1_create_workspace_api_key_request.py` |
| `AkuityOrganizationV1CreateWorkspaceApiKeyRequestDict` | `akuity/models/akuity_organization_v1_create_workspace_api_key_request.py` |
| `AkuityOrganizationV1CreateWorkspaceApiKeyResponse` | `akuity/models/akuity_organization_v1_create_workspace_api_key_response.py` |
| `OrganizationServiceCreateWorkspaceApiKeyErrorBody` | `akuity/errors/organization_service_create_workspace_api_key_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_create_workspace_custom_role

- **Route**: `POST /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/custom-roles`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_create_workspace_custom_role(organization_id: str, workspace_id: str, body: AkuityOrganizationV1CreateWorkspaceCustomRoleRequest | AkuityOrganizationV1CreateWorkspaceCustomRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1CreateWorkspaceCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1CreateWorkspaceCustomRoleResponse, OrganizationServiceCreateWorkspaceCustomRoleErrorBody]`
- **Error**: `OrganizationServiceCreateWorkspaceCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1CreateWorkspaceCustomRoleRequest` | `akuity/models/akuity_organization_v1_create_workspace_custom_role_request.py` |
| `AkuityOrganizationV1CreateWorkspaceCustomRoleRequestDict` | `akuity/models/akuity_organization_v1_create_workspace_custom_role_request.py` |
| `AkuityOrganizationV1CreateWorkspaceCustomRoleResponse` | `akuity/models/akuity_organization_v1_create_workspace_custom_role_response.py` |
| `OrganizationServiceCreateWorkspaceCustomRoleErrorBody` | `akuity/errors/organization_service_create_workspace_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_ai_conversation

- **Route**: `DELETE /api/v1/orgs/{organization_id}/ai/conversations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_ai_conversation(organization_id: str, id_: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteAiConversationErrorBody]`
- **Error**: `OrganizationServiceDeleteAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteAiConversationErrorBody` | `akuity/errors/organization_service_delete_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_ai_conversation_1

- **Route**: `DELETE /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_ai_conversation_1(organization_id: str, id_: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceDeleteAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteAiConversation1ErrorBody` | `akuity/errors/organization_service_delete_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_custom_role

- **Route**: `DELETE /api/v1/organizations/{organization_id}/custom-roles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_custom_role(organization_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteCustomRoleErrorBody]`
- **Error**: `OrganizationServiceDeleteCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteCustomRoleErrorBody` | `akuity/errors/organization_service_delete_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_kubernetes_resource

- **Route**: `DELETE /api/v1/orgs/{organization_id}/k8s/instances/{instance_id}/clusters/{cluster_id}/resources/{resource_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_kubernetes_resource(organization_id: str, instance_id: str, cluster_id: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `cluster_id`, `resource_id`
- **Params**: `organization_id` — path · `instance_id` — path · `cluster_id` — path · `resource_id` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteKubernetesResourceErrorBody]`
- **Error**: `OrganizationServiceDeleteKubernetesResourceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteKubernetesResourceErrorBody` | `akuity/errors/organization_service_delete_kubernetes_resource_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_kubernetes_resource_1

- **Route**: `DELETE /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/instances/{instance_id}/clusters/{cluster_id}/resources/{resource_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_kubernetes_resource_1(organization_id: str, instance_id: str, cluster_id: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `cluster_id`, `resource_id`
- **Params**: `organization_id` — path · `instance_id` — path · `cluster_id` — path · `resource_id` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteKubernetesResource1ErrorBody]`
- **Error**: `OrganizationServiceDeleteKubernetesResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteKubernetesResource1ErrorBody` | `akuity/errors/organization_service_delete_kubernetes_resource1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_notification_config

- **Route**: `DELETE /api/v1/orgs/{organization_id}/notification-configs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_notification_config(organization_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteNotificationConfigErrorBody]`
- **Error**: `OrganizationServiceDeleteNotificationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteNotificationConfigErrorBody` | `akuity/errors/organization_service_delete_notification_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_organization

- **Route**: `DELETE /api/v1/organizations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_organization(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteOrganizationErrorBody]`
- **Error**: `OrganizationServiceDeleteOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteOrganizationErrorBody` | `akuity/errors/organization_service_delete_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_organization_domain

- **Route**: `DELETE /api/v1/organizations/{organization_id}/domains/{domain}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_organization_domain(organization_id: str, domain: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `domain`
- **Params**: `organization_id` — path · `domain` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteOrganizationDomainErrorBody]`
- **Error**: `OrganizationServiceDeleteOrganizationDomainErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteOrganizationDomainErrorBody` | `akuity/errors/organization_service_delete_organization_domain_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_sso_configuration

- **Route**: `DELETE /api/v1/organizations/{id}/sso/configuration`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_sso_configuration(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteSsoConfigurationErrorBody]`
- **Error**: `OrganizationServiceDeleteSsoConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteSsoConfigurationErrorBody` | `akuity/errors/organization_service_delete_sso_configuration_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_team

- **Route**: `DELETE /api/v1/orgs/{organization_id}/teams/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_team(organization_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `name`
- **Params**: `organization_id` — path · `name` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteTeamErrorBody]`
- **Error**: `OrganizationServiceDeleteTeamErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteTeamErrorBody` | `akuity/errors/organization_service_delete_team_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_workspace

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_workspace(organization_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteWorkspaceErrorBody]`
- **Error**: `OrganizationServiceDeleteWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteWorkspaceErrorBody` | `akuity/errors/organization_service_delete_workspace_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_delete_workspace_custom_role

- **Route**: `DELETE /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/custom-roles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_delete_workspace_custom_role(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceDeleteWorkspaceCustomRoleErrorBody]`
- **Error**: `OrganizationServiceDeleteWorkspaceCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceDeleteWorkspaceCustomRoleErrorBody` | `akuity/errors/organization_service_delete_workspace_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_ensure_sso_configuration

- **Route**: `PUT /api/v1/organizations/{id}/sso/configuration`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_ensure_sso_configuration(id_: str, body: AkuityOrganizationV1EnsureSsoConfigurationRequest | AkuityOrganizationV1EnsureSsoConfigurationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1EnsureSsoConfigurationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1EnsureSsoConfigurationResponse, OrganizationServiceEnsureSsoConfigurationErrorBody]`
- **Error**: `OrganizationServiceEnsureSsoConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1EnsureSsoConfigurationRequest` | `akuity/models/akuity_organization_v1_ensure_sso_configuration_request.py` |
| `AkuityOrganizationV1EnsureSsoConfigurationRequestDict` | `akuity/models/akuity_organization_v1_ensure_sso_configuration_request.py` |
| `AkuityOrganizationV1EnsureSsoConfigurationResponse` | `akuity/models/akuity_organization_v1_ensure_sso_configuration_response.py` |
| `OrganizationServiceEnsureSsoConfigurationErrorBody` | `akuity/errors/organization_service_ensure_sso_configuration_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_conversation

- **Route**: `GET /api/v1/orgs/{organization_id}/ai/conversations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_conversation(organization_id: str, id_: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiConversationResponse, OrganizationServiceGetAiConversationErrorBody]`
- **Error**: `OrganizationServiceGetAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiConversationResponse` | `akuity/models/akuity_organization_v1_get_ai_conversation_response.py` |
| `OrganizationServiceGetAiConversationErrorBody` | `akuity/errors/organization_service_get_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_conversation_stream

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/ai/conversations/{id}/messages`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_conversation_stream(organization_id: str, id_: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiConversationStreamResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiConversationStreamResponse, OrganizationServiceGetAiConversationStreamErrorBody]`
- **Error**: `OrganizationServiceGetAiConversationStreamErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiConversationStreamResponse` | `akuity/models/akuity_organization_v1_get_ai_conversation_stream_response.py` |
| `OrganizationServiceGetAiConversationStreamErrorBody` | `akuity/errors/organization_service_get_ai_conversation_stream_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_conversation_stream_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/stream/orgs/{organization_id}/ai/conversations/{id}/messages`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_conversation_stream_1(organization_id: str, id_: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiConversationStreamResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiConversationStreamResponse, OrganizationServiceGetAiConversationStream1ErrorBody]`
- **Error**: `OrganizationServiceGetAiConversationStream1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiConversationStreamResponse` | `akuity/models/akuity_organization_v1_get_ai_conversation_stream_response.py` |
| `OrganizationServiceGetAiConversationStream1ErrorBody` | `akuity/errors/organization_service_get_ai_conversation_stream1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_conversation_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_conversation_1(organization_id: str, id_: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiConversationResponse, OrganizationServiceGetAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceGetAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiConversationResponse` | `akuity/models/akuity_organization_v1_get_ai_conversation_response.py` |
| `OrganizationServiceGetAiConversation1ErrorBody` | `akuity/errors/organization_service_get_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_models

- **Route**: `GET /api/v1/orgs/{organization_id}/ai/models`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_models(organization_id: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiModelsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiModelsResponse, OrganizationServiceGetAiModelsErrorBody]`
- **Error**: `OrganizationServiceGetAiModelsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiModelsResponse` | `akuity/models/akuity_organization_v1_get_ai_models_response.py` |
| `OrganizationServiceGetAiModelsErrorBody` | `akuity/errors/organization_service_get_ai_models_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_models_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/models`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_models_1(organization_id: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiModelsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiModelsResponse, OrganizationServiceGetAiModels1ErrorBody]`
- **Error**: `OrganizationServiceGetAiModels1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiModelsResponse` | `akuity/models/akuity_organization_v1_get_ai_models_response.py` |
| `OrganizationServiceGetAiModels1ErrorBody` | `akuity/errors/organization_service_get_ai_models1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_provider_models

- **Route**: `GET /api/v1/orgs/{organization_id}/ai/provider-models/{provider}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_provider_models(organization_id: str, provider: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, api_base: str | None = None, api_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `provider`
- **Params**: `organization_id` — path · `provider` — path · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId` · `api_base` — query `apiBase` · `api_key` — query `apiKey`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiProviderModelsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiProviderModelsResponse, OrganizationServiceGetAiProviderModelsErrorBody]`
- **Error**: `OrganizationServiceGetAiProviderModelsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiProviderModelsResponse` | `akuity/models/akuity_organization_v1_get_ai_provider_models_response.py` |
| `OrganizationServiceGetAiProviderModelsErrorBody` | `akuity/errors/organization_service_get_ai_provider_models_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_ai_provider_models_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/provider-models/{provider}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_ai_provider_models_1(organization_id: str, provider: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, api_base: str | None = None, api_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `provider`
- **Params**: `organization_id` — path · `provider` — path · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId` · `api_base` — query `apiBase` · `api_key` — query `apiKey`
- **Returns (parsed)**: `AkuityOrganizationV1GetAiProviderModelsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAiProviderModelsResponse, OrganizationServiceGetAiProviderModels1ErrorBody]`
- **Error**: `OrganizationServiceGetAiProviderModels1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAiProviderModelsResponse` | `akuity/models/akuity_organization_v1_get_ai_provider_models_response.py` |
| `OrganizationServiceGetAiProviderModels1ErrorBody` | `akuity/errors/organization_service_get_ai_provider_models1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_audit_logs

- **Route**: `GET /api/v1/organizations/{id}/audit-logs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_audit_logs(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetAuditLogsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAuditLogsResponse, OrganizationServiceGetAuditLogsErrorBody]`
- **Error**: `OrganizationServiceGetAuditLogsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAuditLogsResponse` | `akuity/models/akuity_organization_v1_get_audit_logs_response.py` |
| `OrganizationServiceGetAuditLogsErrorBody` | `akuity/errors/organization_service_get_audit_logs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_audit_logs_in_csv

- **Route**: `GET /api/v1/organizations/{id}/csv-audit-logs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_audit_logs_in_csv(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceGetAuditLogsInCsvErrorBody]`
- **Error**: `OrganizationServiceGetAuditLogsInCsvErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceGetAuditLogsInCsvErrorBody` | `akuity/errors/organization_service_get_audit_logs_in_csv_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_available_addons

- **Route**: `GET /api/v1/organizations/{id}/billing/{plan}/addons`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_available_addons(id_: str, plan: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `plan`
- **Params**: `id_` — path `id` · `plan` — path
- **Returns (parsed)**: `AkuityOrganizationV1GetAvailableAddonsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetAvailableAddonsResponse, OrganizationServiceGetAvailableAddonsErrorBody]`
- **Error**: `OrganizationServiceGetAvailableAddonsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetAvailableAddonsResponse` | `akuity/models/akuity_organization_v1_get_available_addons_response.py` |
| `OrganizationServiceGetAvailableAddonsErrorBody` | `akuity/errors/organization_service_get_available_addons_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_custom_role

- **Route**: `GET /api/v1/organizations/{organization_id}/custom-roles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_custom_role(organization_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetCustomRoleResponse, OrganizationServiceGetCustomRoleErrorBody]`
- **Error**: `OrganizationServiceGetCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetCustomRoleResponse` | `akuity/models/akuity_organization_v1_get_custom_role_response.py` |
| `OrganizationServiceGetCustomRoleErrorBody` | `akuity/errors/organization_service_get_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_customer_details

- **Route**: `GET /api/v1/organizations/{id}/billing/customer`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_customer_details(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetCustomerDetailsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetCustomerDetailsResponse, OrganizationServiceGetCustomerDetailsErrorBody]`
- **Error**: `OrganizationServiceGetCustomerDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetCustomerDetailsResponse` | `akuity/models/akuity_organization_v1_get_customer_details_response.py` |
| `OrganizationServiceGetCustomerDetailsErrorBody` | `akuity/errors/organization_service_get_customer_details_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_feature_statuses

- **Route**: `GET /api/v1/organizations/{id}/feature-statuses`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_feature_statuses(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetFeatureStatusesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetFeatureStatusesResponse, OrganizationServiceGetFeatureStatusesErrorBody]`
- **Error**: `OrganizationServiceGetFeatureStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetFeatureStatusesResponse` | `akuity/models/akuity_organization_v1_get_feature_statuses_response.py` |
| `OrganizationServiceGetFeatureStatusesErrorBody` | `akuity/errors/organization_service_get_feature_statuses_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kube_vision_usage

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/usage`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kube_vision_usage(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1GetKubeVisionUsageResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubeVisionUsageResponse, OrganizationServiceGetKubeVisionUsageErrorBody]`
- **Error**: `OrganizationServiceGetKubeVisionUsageErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubeVisionUsageResponse` | `akuity/models/akuity_organization_v1_get_kube_vision_usage_response.py` |
| `OrganizationServiceGetKubeVisionUsageErrorBody` | `akuity/errors/organization_service_get_kube_vision_usage_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kube_vision_usage_to_csv

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/k8s/usage-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kube_vision_usage_to_csv(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceGetKubeVisionUsageToCsvErrorBody]`
- **Error**: `OrganizationServiceGetKubeVisionUsageToCsvErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceGetKubeVisionUsageToCsvErrorBody` | `akuity/errors/organization_service_get_kube_vision_usage_to_csv_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_assistant_suggestion

- **Route**: `POST /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/assistant-suggestion`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_assistant_suggestion(organization_id: str, resource_id: str, body: AkuityOrganizationV1GetKubernetesAssistantSuggestionRequest | AkuityOrganizationV1GetKubernetesAssistantSuggestionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`, `body`
- **Params**: `organization_id` — path · `resource_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse, OrganizationServiceGetKubernetesAssistantSuggestionErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesAssistantSuggestionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesAssistantSuggestionRequest` | `akuity/models/akuity_organization_v1_get_kubernetes_assistant_suggestion_request.py` |
| `AkuityOrganizationV1GetKubernetesAssistantSuggestionRequestDict` | `akuity/models/akuity_organization_v1_get_kubernetes_assistant_suggestion_request.py` |
| `AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_assistant_suggestion_response.py` |
| `OrganizationServiceGetKubernetesAssistantSuggestionErrorBody` | `akuity/errors/organization_service_get_kubernetes_assistant_suggestion_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_assistant_suggestion_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/assistant-suggestion`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_assistant_suggestion_1(organization_id: str, resource_id: str, body: AkuityOrganizationV1GetKubernetesAssistantSuggestionRequest | AkuityOrganizationV1GetKubernetesAssistantSuggestionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`, `body`
- **Params**: `organization_id` — path · `resource_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse, OrganizationServiceGetKubernetesAssistantSuggestion1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesAssistantSuggestion1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesAssistantSuggestionRequest` | `akuity/models/akuity_organization_v1_get_kubernetes_assistant_suggestion_request.py` |
| `AkuityOrganizationV1GetKubernetesAssistantSuggestionRequestDict` | `akuity/models/akuity_organization_v1_get_kubernetes_assistant_suggestion_request.py` |
| `AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_assistant_suggestion_response.py` |
| `OrganizationServiceGetKubernetesAssistantSuggestion1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_assistant_suggestion1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_cluster_detail

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/instances/{instance_id}/clusters/{cluster_id}/detail`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_cluster_detail(organization_id: str, instance_id: str, cluster_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `cluster_id`
- **Params**: `organization_id` — path · `instance_id` — path · `cluster_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesClusterDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesClusterDetailResponse, OrganizationServiceGetKubernetesClusterDetailErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesClusterDetailErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesClusterDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_cluster_detail_response.py` |
| `OrganizationServiceGetKubernetesClusterDetailErrorBody` | `akuity/errors/organization_service_get_kubernetes_cluster_detail_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_cluster_detail_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/instances/{instance_id}/clusters/{cluster_id}/detail`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_cluster_detail_1(organization_id: str, instance_id: str, cluster_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `cluster_id`
- **Params**: `organization_id` — path · `instance_id` — path · `cluster_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesClusterDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesClusterDetailResponse, OrganizationServiceGetKubernetesClusterDetail1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesClusterDetail1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesClusterDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_cluster_detail_response.py` |
| `OrganizationServiceGetKubernetesClusterDetail1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_cluster_detail1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_container

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/containers/{container_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_container(organization_id: str, container_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `container_id`
- **Params**: `organization_id` — path · `container_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesContainerResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesContainerResponse, OrganizationServiceGetKubernetesContainerErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesContainerErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesContainerResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_container_response.py` |
| `OrganizationServiceGetKubernetesContainerErrorBody` | `akuity/errors/organization_service_get_kubernetes_container_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_container_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/containers/{container_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_container_1(organization_id: str, container_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `container_id`
- **Params**: `organization_id` — path · `container_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesContainerResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesContainerResponse, OrganizationServiceGetKubernetesContainer1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesContainer1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesContainerResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_container_response.py` |
| `OrganizationServiceGetKubernetesContainer1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_container1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_events

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/events`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_events(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesEventsResponse, OrganizationServiceGetKubernetesEventsErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesEventsResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_events_response.py` |
| `OrganizationServiceGetKubernetesEventsErrorBody` | `akuity/errors/organization_service_get_kubernetes_events_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_events_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/events`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_events_1(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesEventsResponse, OrganizationServiceGetKubernetesEvents1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesEvents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesEventsResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_events_response.py` |
| `OrganizationServiceGetKubernetesEvents1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_events1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_image_detail

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/images/detail`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_image_detail(organization_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, image_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId` · `image_id` — query `imageId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesImageDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesImageDetailResponse, OrganizationServiceGetKubernetesImageDetailErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesImageDetailErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesImageDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_image_detail_response.py` |
| `OrganizationServiceGetKubernetesImageDetailErrorBody` | `akuity/errors/organization_service_get_kubernetes_image_detail_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_image_detail_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/images/detail`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_image_detail_1(organization_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, image_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId` · `image_id` — query `imageId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesImageDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesImageDetailResponse, OrganizationServiceGetKubernetesImageDetail1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesImageDetail1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesImageDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_image_detail_response.py` |
| `OrganizationServiceGetKubernetesImageDetail1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_image_detail1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_logs

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/k8s/resources/{resource_id}/logs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_logs(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, since_seconds: str | None = None, tail_lines: str | None = None, follow: bool | None = None, previous: bool | None = None, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId` · `since_seconds` — query `sinceSeconds` · `tail_lines` — query `tailLines` · `follow` — query · `previous` — query · `filter_` — query `filter`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesLogsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesLogsResponse, OrganizationServiceGetKubernetesLogsErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesLogsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesLogsResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_logs_response.py` |
| `OrganizationServiceGetKubernetesLogsErrorBody` | `akuity/errors/organization_service_get_kubernetes_logs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_logs_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/stream/orgs/{organization_id}/k8s/resources/{resource_id}/logs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_logs_1(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, since_seconds: str | None = None, tail_lines: str | None = None, follow: bool | None = None, previous: bool | None = None, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId` · `since_seconds` — query `sinceSeconds` · `tail_lines` — query `tailLines` · `follow` — query · `previous` — query · `filter_` — query `filter`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesLogsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesLogsResponse, OrganizationServiceGetKubernetesLogs1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesLogs1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesLogsResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_logs_response.py` |
| `OrganizationServiceGetKubernetesLogs1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_logs1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_manifest

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/manifest`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_manifest(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesManifestResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesManifestResponse, OrganizationServiceGetKubernetesManifestErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesManifestErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesManifestResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_manifest_response.py` |
| `OrganizationServiceGetKubernetesManifestErrorBody` | `akuity/errors/organization_service_get_kubernetes_manifest_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_manifest_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/manifest`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_manifest_1(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesManifestResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesManifestResponse, OrganizationServiceGetKubernetesManifest1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesManifest1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesManifestResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_manifest_response.py` |
| `OrganizationServiceGetKubernetesManifest1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_manifest1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_namespace_detail

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/namespaces-details/{namespace_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_namespace_detail(organization_id: str, namespace_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `namespace_id`
- **Params**: `organization_id` — path · `namespace_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesNamespaceDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesNamespaceDetailResponse, OrganizationServiceGetKubernetesNamespaceDetailErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesNamespaceDetailErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesNamespaceDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_namespace_detail_response.py` |
| `OrganizationServiceGetKubernetesNamespaceDetailErrorBody` | `akuity/errors/organization_service_get_kubernetes_namespace_detail_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_namespace_detail_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/namespaces-details/{namespace_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_namespace_detail_1(organization_id: str, namespace_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `namespace_id`
- **Params**: `organization_id` — path · `namespace_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesNamespaceDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesNamespaceDetailResponse, OrganizationServiceGetKubernetesNamespaceDetail1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesNamespaceDetail1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesNamespaceDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_namespace_detail_response.py` |
| `OrganizationServiceGetKubernetesNamespaceDetail1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_namespace_detail1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_node

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/nodes/{node_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_node(organization_id: str, node_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `node_id`
- **Params**: `organization_id` — path · `node_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesNodeResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesNodeResponse, OrganizationServiceGetKubernetesNodeErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesNodeErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesNodeResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_node_response.py` |
| `OrganizationServiceGetKubernetesNodeErrorBody` | `akuity/errors/organization_service_get_kubernetes_node_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_node_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/nodes/{node_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_node_1(organization_id: str, node_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `node_id`
- **Params**: `organization_id` — path · `node_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesNodeResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesNodeResponse, OrganizationServiceGetKubernetesNode1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesNode1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesNodeResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_node_response.py` |
| `OrganizationServiceGetKubernetesNode1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_node1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_pod

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/pods/{pod_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_pod(organization_id: str, pod_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `pod_id`
- **Params**: `organization_id` — path · `pod_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesPodResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesPodResponse, OrganizationServiceGetKubernetesPodErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesPodErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesPodResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_pod_response.py` |
| `OrganizationServiceGetKubernetesPodErrorBody` | `akuity/errors/organization_service_get_kubernetes_pod_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_pod_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/pods/{pod_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_pod_1(organization_id: str, pod_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `pod_id`
- **Params**: `organization_id` — path · `pod_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesPodResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesPodResponse, OrganizationServiceGetKubernetesPod1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesPod1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesPodResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_pod_response.py` |
| `OrganizationServiceGetKubernetesPod1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_pod1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_resource_detail

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/detail`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_resource_detail(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesResourceDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesResourceDetailResponse, OrganizationServiceGetKubernetesResourceDetailErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesResourceDetailErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesResourceDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_resource_detail_response.py` |
| `OrganizationServiceGetKubernetesResourceDetailErrorBody` | `akuity/errors/organization_service_get_kubernetes_resource_detail_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_resource_detail_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/detail`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_resource_detail_1(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesResourceDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesResourceDetailResponse, OrganizationServiceGetKubernetesResourceDetail1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesResourceDetail1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesResourceDetailResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_resource_detail_response.py` |
| `OrganizationServiceGetKubernetesResourceDetail1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_resource_detail1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_resource_diff

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/diff`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_resource_diff(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesResourceDiffResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesResourceDiffResponse, OrganizationServiceGetKubernetesResourceDiffErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesResourceDiffErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesResourceDiffResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_resource_diff_response.py` |
| `OrganizationServiceGetKubernetesResourceDiffErrorBody` | `akuity/errors/organization_service_get_kubernetes_resource_diff_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_resource_diff_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/diff`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_resource_diff_1(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesResourceDiffResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesResourceDiffResponse, OrganizationServiceGetKubernetesResourceDiff1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesResourceDiff1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesResourceDiffResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_resource_diff_response.py` |
| `OrganizationServiceGetKubernetesResourceDiff1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_resource_diff1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_summary

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/summary`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_summary(organization_id: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesSummaryResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesSummaryResponse, OrganizationServiceGetKubernetesSummaryErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesSummaryResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_summary_response.py` |
| `OrganizationServiceGetKubernetesSummaryErrorBody` | `akuity/errors/organization_service_get_kubernetes_summary_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_kubernetes_summary_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/summary`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_kubernetes_summary_1(organization_id: str, *, instance_id: str | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1GetKubernetesSummaryResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetKubernetesSummaryResponse, OrganizationServiceGetKubernetesSummary1ErrorBody]`
- **Error**: `OrganizationServiceGetKubernetesSummary1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetKubernetesSummaryResponse` | `akuity/models/akuity_organization_v1_get_kubernetes_summary_response.py` |
| `OrganizationServiceGetKubernetesSummary1ErrorBody` | `akuity/errors/organization_service_get_kubernetes_summary1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_notification_config

- **Route**: `GET /api/v1/orgs/{organization_id}/notification-configs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_notification_config(organization_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetNotificationConfigResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetNotificationConfigResponse, OrganizationServiceGetNotificationConfigErrorBody]`
- **Error**: `OrganizationServiceGetNotificationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetNotificationConfigResponse` | `akuity/models/akuity_organization_v1_get_notification_config_response.py` |
| `OrganizationServiceGetNotificationConfigErrorBody` | `akuity/errors/organization_service_get_notification_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_notification_delivery_history_detail

- **Route**: `GET /api/v1/orgs/{organization_id}/notification-configs/{config_id}/delivery-history/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_notification_delivery_history_detail(organization_id: str, config_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `config_id`, `id_`
- **Params**: `organization_id` — path · `config_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetNotificationDeliveryHistoryDetailResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetNotificationDeliveryHistoryDetailResponse, OrganizationServiceGetNotificationDeliveryHistoryDetailErrorBody]`
- **Error**: `OrganizationServiceGetNotificationDeliveryHistoryDetailErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetNotificationDeliveryHistoryDetailResponse` | `akuity/models/akuity_organization_v1_get_notification_delivery_history_detail_response.py` |
| `OrganizationServiceGetNotificationDeliveryHistoryDetailErrorBody` | `akuity/errors/organization_service_get_notification_delivery_history_detail_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_oidc_map

- **Route**: `GET /api/v1/organizations/{id}/oidc-map`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_oidc_map(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetOidcMapResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetOidcMapResponse, OrganizationServiceGetOidcMapErrorBody]`
- **Error**: `OrganizationServiceGetOidcMapErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetOidcMapResponse` | `akuity/models/akuity_organization_v1_get_oidc_map_response.py` |
| `OrganizationServiceGetOidcMapErrorBody` | `akuity/errors/organization_service_get_oidc_map_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_organization

- **Route**: `GET /api/v1/organizations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_organization(id_: str, *, id_type: AkuityTypesIdV1TypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `id_type` — query `idType`
- **Returns (parsed)**: `AkuityOrganizationV1GetOrganizationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetOrganizationResponse, OrganizationServiceGetOrganizationErrorBody]`
- **Error**: `OrganizationServiceGetOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesIdV1TypeOrStr` | `akuity/models/enums/akuity_types_id_v1_type.py` |
| `AkuityOrganizationV1GetOrganizationResponse` | `akuity/models/akuity_organization_v1_get_organization_response.py` |
| `OrganizationServiceGetOrganizationErrorBody` | `akuity/errors/organization_service_get_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_organization_permissions

- **Route**: `GET /api/v1/organizations/{id}/permissions`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_organization_permissions(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetOrganizationPermissionsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetOrganizationPermissionsResponse, OrganizationServiceGetOrganizationPermissionsErrorBody]`
- **Error**: `OrganizationServiceGetOrganizationPermissionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetOrganizationPermissionsResponse` | `akuity/models/akuity_organization_v1_get_organization_permissions_response.py` |
| `OrganizationServiceGetOrganizationPermissionsErrorBody` | `akuity/errors/organization_service_get_organization_permissions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_sso_configuration

- **Route**: `GET /api/v1/organizations/{id}/sso/configuration`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_sso_configuration(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetSsoConfigurationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetSsoConfigurationResponse, OrganizationServiceGetSsoConfigurationErrorBody]`
- **Error**: `OrganizationServiceGetSsoConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetSsoConfigurationResponse` | `akuity/models/akuity_organization_v1_get_sso_configuration_response.py` |
| `OrganizationServiceGetSsoConfigurationErrorBody` | `akuity/errors/organization_service_get_sso_configuration_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_team

- **Route**: `GET /api/v1/orgs/{organization_id}/teams/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_team(organization_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `name`
- **Params**: `organization_id` — path · `name` — path
- **Returns (parsed)**: `AkuityOrganizationV1GetTeamResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetTeamResponse, OrganizationServiceGetTeamErrorBody]`
- **Error**: `OrganizationServiceGetTeamErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetTeamResponse` | `akuity/models/akuity_organization_v1_get_team_response.py` |
| `OrganizationServiceGetTeamErrorBody` | `akuity/errors/organization_service_get_team_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_team_member

- **Route**: `GET /api/v1/orgs/{organization_id}/teams/{team_name}/members/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_team_member(organization_id: str, team_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `team_name`, `id_`
- **Params**: `organization_id` — path · `team_name` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetTeamMemberResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetTeamMemberResponse, OrganizationServiceGetTeamMemberErrorBody]`
- **Error**: `OrganizationServiceGetTeamMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetTeamMemberResponse` | `akuity/models/akuity_organization_v1_get_team_member_response.py` |
| `OrganizationServiceGetTeamMemberErrorBody` | `akuity/errors/organization_service_get_team_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_team_oidc_map

- **Route**: `GET /api/v1/organizations/{organization_id}/teams-oidc-map`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_team_oidc_map(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1GetTeamOidcMapResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetTeamOidcMapResponse, OrganizationServiceGetTeamOidcMapErrorBody]`
- **Error**: `OrganizationServiceGetTeamOidcMapErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetTeamOidcMapResponse` | `akuity/models/akuity_organization_v1_get_team_oidc_map_response.py` |
| `OrganizationServiceGetTeamOidcMapErrorBody` | `akuity/errors/organization_service_get_team_oidc_map_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_user_role_in_organization

- **Route**: `GET /api/v1/organizations/{id}/role`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_user_role_in_organization(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetUserRoleInOrganizationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetUserRoleInOrganizationResponse, OrganizationServiceGetUserRoleInOrganizationErrorBody]`
- **Error**: `OrganizationServiceGetUserRoleInOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetUserRoleInOrganizationResponse` | `akuity/models/akuity_organization_v1_get_user_role_in_organization_response.py` |
| `OrganizationServiceGetUserRoleInOrganizationErrorBody` | `akuity/errors/organization_service_get_user_role_in_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_workspace

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_workspace(organization_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetWorkspaceResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetWorkspaceResponse, OrganizationServiceGetWorkspaceErrorBody]`
- **Error**: `OrganizationServiceGetWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetWorkspaceResponse` | `akuity/models/akuity_organization_v1_get_workspace_response.py` |
| `OrganizationServiceGetWorkspaceErrorBody` | `akuity/errors/organization_service_get_workspace_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_workspace_custom_role

- **Route**: `GET /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/custom-roles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_workspace_custom_role(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetWorkspaceCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetWorkspaceCustomRoleResponse, OrganizationServiceGetWorkspaceCustomRoleErrorBody]`
- **Error**: `OrganizationServiceGetWorkspaceCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetWorkspaceCustomRoleResponse` | `akuity/models/akuity_organization_v1_get_workspace_custom_role_response.py` |
| `OrganizationServiceGetWorkspaceCustomRoleErrorBody` | `akuity/errors/organization_service_get_workspace_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_get_workspace_member

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/members/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_get_workspace_member(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1GetWorkspaceMemberResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1GetWorkspaceMemberResponse, OrganizationServiceGetWorkspaceMemberErrorBody]`
- **Error**: `OrganizationServiceGetWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1GetWorkspaceMemberResponse` | `akuity/models/akuity_organization_v1_get_workspace_member_response.py` |
| `OrganizationServiceGetWorkspaceMemberErrorBody` | `akuity/errors/organization_service_get_workspace_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_invite_members

- **Route**: `POST /api/v1/organizations/{id}/members/invite`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_invite_members(id_: str, body: AkuityOrganizationV1InviteMembersRequest | AkuityOrganizationV1InviteMembersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceInviteMembersErrorBody]`
- **Error**: `OrganizationServiceInviteMembersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1InviteMembersRequest` | `akuity/models/akuity_organization_v1_invite_members_request.py` |
| `AkuityOrganizationV1InviteMembersRequestDict` | `akuity/models/akuity_organization_v1_invite_members_request.py` |
| `OrganizationServiceInviteMembersErrorBody` | `akuity/errors/organization_service_invite_members_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_join_organization

- **Route**: `POST /api/v1/organizations/{id}/join`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_join_organization(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1JoinOrganizationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1JoinOrganizationResponse, OrganizationServiceJoinOrganizationErrorBody]`
- **Error**: `OrganizationServiceJoinOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1JoinOrganizationResponse` | `akuity/models/akuity_organization_v1_join_organization_response.py` |
| `OrganizationServiceJoinOrganizationErrorBody` | `akuity/errors/organization_service_join_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_ai_conversation_suggestions

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/conversations/{conversation_id}/suggestions`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_ai_conversation_suggestions(organization_id: str, conversation_id: str, body: AkuityOrganizationV1ListAiConversationSuggestionsRequest | AkuityOrganizationV1ListAiConversationSuggestionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1ListAiConversationSuggestionsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAiConversationSuggestionsResponse, OrganizationServiceListAiConversationSuggestionsErrorBody]`
- **Error**: `OrganizationServiceListAiConversationSuggestionsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAiConversationSuggestionsRequest` | `akuity/models/akuity_organization_v1_list_ai_conversation_suggestions_request.py` |
| `AkuityOrganizationV1ListAiConversationSuggestionsRequestDict` | `akuity/models/akuity_organization_v1_list_ai_conversation_suggestions_request.py` |
| `AkuityOrganizationV1ListAiConversationSuggestionsResponse` | `akuity/models/akuity_organization_v1_list_ai_conversation_suggestions_response.py` |
| `OrganizationServiceListAiConversationSuggestionsErrorBody` | `akuity/errors/organization_service_list_ai_conversation_suggestions_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_ai_conversation_suggestions_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{conversation_id}/suggestions`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_ai_conversation_suggestions_1(organization_id: str, conversation_id: str, body: AkuityOrganizationV1ListAiConversationSuggestionsRequest | AkuityOrganizationV1ListAiConversationSuggestionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1ListAiConversationSuggestionsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAiConversationSuggestionsResponse, OrganizationServiceListAiConversationSuggestions1ErrorBody]`
- **Error**: `OrganizationServiceListAiConversationSuggestions1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAiConversationSuggestionsRequest` | `akuity/models/akuity_organization_v1_list_ai_conversation_suggestions_request.py` |
| `AkuityOrganizationV1ListAiConversationSuggestionsRequestDict` | `akuity/models/akuity_organization_v1_list_ai_conversation_suggestions_request.py` |
| `AkuityOrganizationV1ListAiConversationSuggestionsResponse` | `akuity/models/akuity_organization_v1_list_ai_conversation_suggestions_response.py` |
| `OrganizationServiceListAiConversationSuggestions1ErrorBody` | `akuity/errors/organization_service_list_ai_conversation_suggestions1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_ai_conversations

- **Route**: `GET /api/v1/orgs/{organization_id}/ai/conversations`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_ai_conversations(organization_id: str, *, instance_id: str | None = None, incident_only: bool | None = None, incident_status: AkuityOrganizationV1IncidentStatusOrStr | None = None, application: str | None = None, namespace: str | None = None, title_contains: str | None = None, offset: int | None = None, limit: int | None = None, cluster_id: str | None = None, kargo_project: str | None = None, kargo_instance_id: str | None = None, scheduled_task_only: bool | None = None, scheduled_task_status: AkuityOrganizationV1ScheduledTaskStatusOrStr | None = None, start_time: str | None = None, end_time: str | None = None, has_user_interactions: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `incident_only` — query `incidentOnly` · `incident_status` — query `incidentStatus` · `application` — query · `namespace` — query · `title_contains` — query `titleContains` · `offset` — query · `limit` — query · `cluster_id` — query `clusterId` · `kargo_project` — query `kargoProject` · `kargo_instance_id` — query `kargoInstanceId` · `scheduled_task_only` — query `scheduledTaskOnly` · `scheduled_task_status` — query `scheduledTaskStatus` · `start_time` — query `startTime` · `end_time` — query `endTime` · `has_user_interactions` — query `hasUserInteractions`
- **Returns (parsed)**: `AkuityOrganizationV1ListAiConversationsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAiConversationsResponse, OrganizationServiceListAiConversationsErrorBody]`
- **Error**: `OrganizationServiceListAiConversationsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1IncidentStatusOrStr` | `akuity/models/enums/akuity_organization_v1_incident_status.py` |
| `AkuityOrganizationV1ScheduledTaskStatusOrStr` | `akuity/models/enums/akuity_organization_v1_scheduled_task_status.py` |
| `AkuityOrganizationV1ListAiConversationsResponse` | `akuity/models/akuity_organization_v1_list_ai_conversations_response.py` |
| `OrganizationServiceListAiConversationsErrorBody` | `akuity/errors/organization_service_list_ai_conversations_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_ai_conversations_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_ai_conversations_1(organization_id: str, *, instance_id: str | None = None, incident_only: bool | None = None, incident_status: AkuityOrganizationV1IncidentStatusOrStr | None = None, application: str | None = None, namespace: str | None = None, title_contains: str | None = None, offset: int | None = None, limit: int | None = None, cluster_id: str | None = None, kargo_project: str | None = None, kargo_instance_id: str | None = None, scheduled_task_only: bool | None = None, scheduled_task_status: AkuityOrganizationV1ScheduledTaskStatusOrStr | None = None, start_time: str | None = None, end_time: str | None = None, has_user_interactions: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `incident_only` — query `incidentOnly` · `incident_status` — query `incidentStatus` · `application` — query · `namespace` — query · `title_contains` — query `titleContains` · `offset` — query · `limit` — query · `cluster_id` — query `clusterId` · `kargo_project` — query `kargoProject` · `kargo_instance_id` — query `kargoInstanceId` · `scheduled_task_only` — query `scheduledTaskOnly` · `scheduled_task_status` — query `scheduledTaskStatus` · `start_time` — query `startTime` · `end_time` — query `endTime` · `has_user_interactions` — query `hasUserInteractions`
- **Returns (parsed)**: `AkuityOrganizationV1ListAiConversationsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAiConversationsResponse, OrganizationServiceListAiConversations1ErrorBody]`
- **Error**: `OrganizationServiceListAiConversations1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1IncidentStatusOrStr` | `akuity/models/enums/akuity_organization_v1_incident_status.py` |
| `AkuityOrganizationV1ScheduledTaskStatusOrStr` | `akuity/models/enums/akuity_organization_v1_scheduled_task_status.py` |
| `AkuityOrganizationV1ListAiConversationsResponse` | `akuity/models/akuity_organization_v1_list_ai_conversations_response.py` |
| `OrganizationServiceListAiConversations1ErrorBody` | `akuity/errors/organization_service_list_ai_conversations1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_ai_tools

- **Route**: `GET /api/v1/orgs/{organization_id}/ai/tools`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_ai_tools(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListAiToolsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAiToolsResponse, OrganizationServiceListAiToolsErrorBody]`
- **Error**: `OrganizationServiceListAiToolsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAiToolsResponse` | `akuity/models/akuity_organization_v1_list_ai_tools_response.py` |
| `OrganizationServiceListAiToolsErrorBody` | `akuity/errors/organization_service_list_ai_tools_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_ai_tools_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/tools`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_ai_tools_1(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListAiToolsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAiToolsResponse, OrganizationServiceListAiTools1ErrorBody]`
- **Error**: `OrganizationServiceListAiTools1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAiToolsResponse` | `akuity/models/akuity_organization_v1_list_ai_tools_response.py` |
| `OrganizationServiceListAiTools1ErrorBody` | `akuity/errors/organization_service_list_ai_tools1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_argo_cd_applications

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/applications`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_argo_cd_applications(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, filler: AkuityOrganizationV1ApplicationFillerOrStr | None = None, cluster_label_selector: str | None = None, search: str | None = None, group_by: list[AkuityOrganizationV1ApplicationGroupByOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `filler` — query · `cluster_label_selector` — query `clusterLabelSelector` · `search` — query · `group_by` — query `groupBy`
- **Returns (parsed)**: `AkuityOrganizationV1ListArgoCdApplicationsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListArgoCdApplicationsResponse, OrganizationServiceListArgoCdApplicationsErrorBody]`
- **Error**: `OrganizationServiceListArgoCdApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ApplicationFillerOrStr` | `akuity/models/enums/akuity_organization_v1_application_filler.py` |
| `AkuityOrganizationV1ApplicationGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_application_group_by.py` |
| `AkuityOrganizationV1ListArgoCdApplicationsResponse` | `akuity/models/akuity_organization_v1_list_argo_cd_applications_response.py` |
| `OrganizationServiceListArgoCdApplicationsErrorBody` | `akuity/errors/organization_service_list_argo_cd_applications_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_argo_cd_applications_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/applications`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_argo_cd_applications_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, filler: AkuityOrganizationV1ApplicationFillerOrStr | None = None, cluster_label_selector: str | None = None, search: str | None = None, group_by: list[AkuityOrganizationV1ApplicationGroupByOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `filler` — query · `cluster_label_selector` — query `clusterLabelSelector` · `search` — query · `group_by` — query `groupBy`
- **Returns (parsed)**: `AkuityOrganizationV1ListArgoCdApplicationsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListArgoCdApplicationsResponse, OrganizationServiceListArgoCdApplications1ErrorBody]`
- **Error**: `OrganizationServiceListArgoCdApplications1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ApplicationFillerOrStr` | `akuity/models/enums/akuity_organization_v1_application_filler.py` |
| `AkuityOrganizationV1ApplicationGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_application_group_by.py` |
| `AkuityOrganizationV1ListArgoCdApplicationsResponse` | `akuity/models/akuity_organization_v1_list_argo_cd_applications_response.py` |
| `OrganizationServiceListArgoCdApplications1ErrorBody` | `akuity/errors/organization_service_list_argo_cd_applications1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_argocd_instances_quota

- **Route**: `GET /api/v1/orgs/{organization_id}/instances/quota`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_argocd_instances_quota(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListArgocdInstancesQuotaResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListArgocdInstancesQuotaResponse, OrganizationServiceListArgocdInstancesQuotaErrorBody]`
- **Error**: `OrganizationServiceListArgocdInstancesQuotaErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListArgocdInstancesQuotaResponse` | `akuity/models/akuity_organization_v1_list_argocd_instances_quota_response.py` |
| `OrganizationServiceListArgocdInstancesQuotaErrorBody` | `akuity/errors/organization_service_list_argocd_instances_quota_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_audit_logs_archives

- **Route**: `GET /api/v1/organizations/{id}/audit-logs-archives`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_audit_logs_archives(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1ListAuditLogsArchivesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAuditLogsArchivesResponse, OrganizationServiceListAuditLogsArchivesErrorBody]`
- **Error**: `OrganizationServiceListAuditLogsArchivesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAuditLogsArchivesResponse` | `akuity/models/akuity_organization_v1_list_audit_logs_archives_response.py` |
| `OrganizationServiceListAuditLogsArchivesErrorBody` | `akuity/errors/organization_service_list_audit_logs_archives_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_authenticated_user_organizations

- **Route**: `GET /api/v1/organizations`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_authenticated_user_organizations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuityOrganizationV1ListAuthenticatedUserOrganizationsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAuthenticatedUserOrganizationsResponse, OrganizationServiceListAuthenticatedUserOrganizationsErrorBody]`
- **Error**: `OrganizationServiceListAuthenticatedUserOrganizationsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAuthenticatedUserOrganizationsResponse` | `akuity/models/akuity_organization_v1_list_authenticated_user_organizations_response.py` |
| `OrganizationServiceListAuthenticatedUserOrganizationsErrorBody` | `akuity/errors/organization_service_list_authenticated_user_organizations_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_available_plans

- **Route**: `GET /api/v1/billing/plans`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_available_plans(*, id_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — query `id`
- **Returns (parsed)**: `AkuityOrganizationV1ListAvailablePlansResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListAvailablePlansResponse, OrganizationServiceListAvailablePlansErrorBody]`
- **Error**: `OrganizationServiceListAvailablePlansErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListAvailablePlansResponse` | `akuity/models/akuity_organization_v1_list_available_plans_response.py` |
| `OrganizationServiceListAvailablePlansErrorBody` | `akuity/errors/organization_service_list_available_plans_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_custom_roles

- **Route**: `GET /api/v1/organizations/{organization_id}/custom-roles`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_custom_roles(organization_id: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListCustomRolesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListCustomRolesResponse, OrganizationServiceListCustomRolesErrorBody]`
- **Error**: `OrganizationServiceListCustomRolesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListCustomRolesResponse` | `akuity/models/akuity_organization_v1_list_custom_roles_response.py` |
| `OrganizationServiceListCustomRolesErrorBody` | `akuity/errors/organization_service_list_custom_roles_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kargo_instances_quota

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo-instances/quota`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kargo_instances_quota(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListKargoInstancesQuotaResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKargoInstancesQuotaResponse, OrganizationServiceListKargoInstancesQuotaErrorBody]`
- **Error**: `OrganizationServiceListKargoInstancesQuotaErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKargoInstancesQuotaResponse` | `akuity/models/akuity_organization_v1_list_kargo_instances_quota_response.py` |
| `OrganizationServiceListKargoInstancesQuotaErrorBody` | `akuity/errors/organization_service_list_kargo_instances_quota_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_audit_logs

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/audit-logs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_audit_logs(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, actor_id: list[str] | None = None, action: list[str] | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId` · `actor_id` — query `actorId` · `action` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesAuditLogsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesAuditLogsResponse, OrganizationServiceListKubernetesAuditLogsErrorBody]`
- **Error**: `OrganizationServiceListKubernetesAuditLogsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesAuditLogsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_audit_logs_response.py` |
| `OrganizationServiceListKubernetesAuditLogsErrorBody` | `akuity/errors/organization_service_list_kubernetes_audit_logs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_audit_logs_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/audit-logs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_audit_logs_1(organization_id: str, resource_id: str, *, instance_id: str | None = None, cluster_id: str | None = None, actor_id: list[str] | None = None, action: list[str] | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`
- **Params**: `organization_id` — path · `resource_id` — path · `instance_id` — query `instanceId` · `cluster_id` — query `clusterId` · `actor_id` — query `actorId` · `action` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesAuditLogsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesAuditLogsResponse, OrganizationServiceListKubernetesAuditLogs1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesAuditLogs1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesAuditLogsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_audit_logs_response.py` |
| `OrganizationServiceListKubernetesAuditLogs1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_audit_logs1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_containers

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/containers`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_containers(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, pod_id: str | None = None, order_by: str | None = None, image: str | None = None, image_tag: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, status: AkuityOrganizationV1ContainerStatusOrStr | None = None, type_: AkuityOrganizationV1ContainerTypeOrStr | None = None, image_digest: str | None = None, namespace: str | None = None, pod_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `pod_id` — query `podId` · `order_by` — query `orderBy` · `image` — query · `image_tag` — query `imageTag` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `status` — query · `type_` — query `type` · `image_digest` — query `imageDigest` · `namespace` — query · `pod_name` — query `podName`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesContainersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesContainersResponse, OrganizationServiceListKubernetesContainersErrorBody]`
- **Error**: `OrganizationServiceListKubernetesContainersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ContainerStatusOrStr` | `akuity/models/enums/akuity_organization_v1_container_status.py` |
| `AkuityOrganizationV1ContainerTypeOrStr` | `akuity/models/enums/akuity_organization_v1_container_type.py` |
| `AkuityOrganizationV1ListKubernetesContainersResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_containers_response.py` |
| `OrganizationServiceListKubernetesContainersErrorBody` | `akuity/errors/organization_service_list_kubernetes_containers_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_containers_to_csv

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/k8s/containers-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_containers_to_csv(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, pod_id: str | None = None, order_by: str | None = None, image: str | None = None, image_tag: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, status: AkuityOrganizationV1ContainerStatusOrStr | None = None, type_: AkuityOrganizationV1ContainerTypeOrStr | None = None, image_digest: str | None = None, namespace: str | None = None, pod_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `pod_id` — query `podId` · `order_by` — query `orderBy` · `image` — query · `image_tag` — query `imageTag` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `status` — query · `type_` — query `type` · `image_digest` — query `imageDigest` · `namespace` — query · `pod_name` — query `podName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesContainersToCsvErrorBody]`
- **Error**: `OrganizationServiceListKubernetesContainersToCsvErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ContainerStatusOrStr` | `akuity/models/enums/akuity_organization_v1_container_status.py` |
| `AkuityOrganizationV1ContainerTypeOrStr` | `akuity/models/enums/akuity_organization_v1_container_type.py` |
| `OrganizationServiceListKubernetesContainersToCsvErrorBody` | `akuity/errors/organization_service_list_kubernetes_containers_to_csv_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_containers_to_csv_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/stream/orgs/{organization_id}/k8s/containers-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_containers_to_csv_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, pod_id: str | None = None, order_by: str | None = None, image: str | None = None, image_tag: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, status: AkuityOrganizationV1ContainerStatusOrStr | None = None, type_: AkuityOrganizationV1ContainerTypeOrStr | None = None, image_digest: str | None = None, namespace: str | None = None, pod_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `pod_id` — query `podId` · `order_by` — query `orderBy` · `image` — query · `image_tag` — query `imageTag` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `status` — query · `type_` — query `type` · `image_digest` — query `imageDigest` · `namespace` — query · `pod_name` — query `podName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesContainersToCsv1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesContainersToCsv1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ContainerStatusOrStr` | `akuity/models/enums/akuity_organization_v1_container_status.py` |
| `AkuityOrganizationV1ContainerTypeOrStr` | `akuity/models/enums/akuity_organization_v1_container_type.py` |
| `OrganizationServiceListKubernetesContainersToCsv1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_containers_to_csv1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_containers_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/containers`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_containers_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, pod_id: str | None = None, order_by: str | None = None, image: str | None = None, image_tag: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, status: AkuityOrganizationV1ContainerStatusOrStr | None = None, type_: AkuityOrganizationV1ContainerTypeOrStr | None = None, image_digest: str | None = None, namespace: str | None = None, pod_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `pod_id` — query `podId` · `order_by` — query `orderBy` · `image` — query · `image_tag` — query `imageTag` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `status` — query · `type_` — query `type` · `image_digest` — query `imageDigest` · `namespace` — query · `pod_name` — query `podName`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesContainersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesContainersResponse, OrganizationServiceListKubernetesContainers1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesContainers1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ContainerStatusOrStr` | `akuity/models/enums/akuity_organization_v1_container_status.py` |
| `AkuityOrganizationV1ContainerTypeOrStr` | `akuity/models/enums/akuity_organization_v1_container_type.py` |
| `AkuityOrganizationV1ListKubernetesContainersResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_containers_response.py` |
| `OrganizationServiceListKubernetesContainers1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_containers1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_deprecated_apis

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/deprecated-apis`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_deprecated_apis(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, group: str | None = None, version: str | None = None, kind: str | None = None, limit: int | None = None, offset: int | None = None, api_version_contains: str | None = None, severity: AkuityTypesK8SV1DeprecatedInfoSeverityOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `group` — query · `version` — query · `kind` — query · `limit` — query · `offset` — query · `api_version_contains` — query `apiVersionContains` · `severity` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse, OrganizationServiceListKubernetesDeprecatedApIsErrorBody]`
- **Error**: `OrganizationServiceListKubernetesDeprecatedApIsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesK8SV1DeprecatedInfoSeverityOrStr` | `akuity/models/enums/akuity_types_k8_sv1_deprecated_info_severity.py` |
| `AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_deprecated_ap_is_response.py` |
| `OrganizationServiceListKubernetesDeprecatedApIsErrorBody` | `akuity/errors/organization_service_list_kubernetes_deprecated_ap_is_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_deprecated_apis_to_csv

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/k8s/deprecated-apis-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_deprecated_apis_to_csv(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, group: str | None = None, version: str | None = None, kind: str | None = None, limit: int | None = None, offset: int | None = None, api_version_contains: str | None = None, severity: AkuityTypesK8SV1DeprecatedInfoSeverityOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `group` — query · `version` — query · `kind` — query · `limit` — query · `offset` — query · `api_version_contains` — query `apiVersionContains` · `severity` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesDeprecatedApIsToCsvErrorBody]`
- **Error**: `OrganizationServiceListKubernetesDeprecatedApIsToCsvErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesK8SV1DeprecatedInfoSeverityOrStr` | `akuity/models/enums/akuity_types_k8_sv1_deprecated_info_severity.py` |
| `OrganizationServiceListKubernetesDeprecatedApIsToCsvErrorBody` | `akuity/errors/organization_service_list_kubernetes_deprecated_ap_is_to_csv_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_deprecated_apis_to_csv_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/stream/orgs/{organization_id}/k8s/deprecated-apis-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_deprecated_apis_to_csv_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, group: str | None = None, version: str | None = None, kind: str | None = None, limit: int | None = None, offset: int | None = None, api_version_contains: str | None = None, severity: AkuityTypesK8SV1DeprecatedInfoSeverityOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `group` — query · `version` — query · `kind` — query · `limit` — query · `offset` — query · `api_version_contains` — query `apiVersionContains` · `severity` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesDeprecatedApIsToCsv1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesDeprecatedApIsToCsv1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesK8SV1DeprecatedInfoSeverityOrStr` | `akuity/models/enums/akuity_types_k8_sv1_deprecated_info_severity.py` |
| `OrganizationServiceListKubernetesDeprecatedApIsToCsv1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_deprecated_ap_is_to_csv1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_deprecated_apis_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/deprecated-apis`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_deprecated_apis_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, group: str | None = None, version: str | None = None, kind: str | None = None, limit: int | None = None, offset: int | None = None, api_version_contains: str | None = None, severity: AkuityTypesK8SV1DeprecatedInfoSeverityOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `group` — query · `version` — query · `kind` — query · `limit` — query · `offset` — query · `api_version_contains` — query `apiVersionContains` · `severity` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse, OrganizationServiceListKubernetesDeprecatedApIs1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesDeprecatedApIs1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityTypesK8SV1DeprecatedInfoSeverityOrStr` | `akuity/models/enums/akuity_types_k8_sv1_deprecated_info_severity.py` |
| `AkuityOrganizationV1ListKubernetesDeprecatedApIsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_deprecated_ap_is_response.py` |
| `OrganizationServiceListKubernetesDeprecatedApIs1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_deprecated_ap_is1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_enabled_clusters

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_enabled_clusters(organization_id: str, *, instance_id: str | None = None, has_deprecated_apis: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `has_deprecated_apis` — query `hasDeprecatedApis`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesEnabledClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesEnabledClustersResponse, OrganizationServiceListKubernetesEnabledClustersErrorBody]`
- **Error**: `OrganizationServiceListKubernetesEnabledClustersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesEnabledClustersResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_enabled_clusters_response.py` |
| `OrganizationServiceListKubernetesEnabledClustersErrorBody` | `akuity/errors/organization_service_list_kubernetes_enabled_clusters_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_enabled_clusters_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/clusters`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_enabled_clusters_1(organization_id: str, *, instance_id: str | None = None, has_deprecated_apis: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `has_deprecated_apis` — query `hasDeprecatedApis`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesEnabledClustersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesEnabledClustersResponse, OrganizationServiceListKubernetesEnabledClusters1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesEnabledClusters1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesEnabledClustersResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_enabled_clusters_response.py` |
| `OrganizationServiceListKubernetesEnabledClusters1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_enabled_clusters1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_images

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/images`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_images(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, digest: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `digest` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesImagesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesImagesResponse, OrganizationServiceListKubernetesImagesErrorBody]`
- **Error**: `OrganizationServiceListKubernetesImagesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesImagesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_images_response.py` |
| `OrganizationServiceListKubernetesImagesErrorBody` | `akuity/errors/organization_service_list_kubernetes_images_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_images_to_csv

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/k8s/images-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_images_to_csv(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, digest: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `digest` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesImagesToCsvErrorBody]`
- **Error**: `OrganizationServiceListKubernetesImagesToCsvErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceListKubernetesImagesToCsvErrorBody` | `akuity/errors/organization_service_list_kubernetes_images_to_csv_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_images_to_csv_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/stream/orgs/{organization_id}/k8s/images-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_images_to_csv_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, digest: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `digest` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesImagesToCsv1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesImagesToCsv1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceListKubernetesImagesToCsv1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_images_to_csv1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_images_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/images`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_images_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, order_by: str | None = None, limit: int | None = None, offset: int | None = None, name_contains: str | None = None, digest: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `order_by` — query `orderBy` · `limit` — query · `offset` — query · `name_contains` — query `nameContains` · `digest` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesImagesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesImagesResponse, OrganizationServiceListKubernetesImages1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesImages1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesImagesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_images_response.py` |
| `OrganizationServiceListKubernetesImages1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_images1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_namespaces

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/namespaces`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_namespaces(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, node_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `node_name` — query `nodeName`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesNamespacesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesNamespacesResponse, OrganizationServiceListKubernetesNamespacesErrorBody]`
- **Error**: `OrganizationServiceListKubernetesNamespacesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesNamespacesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_namespaces_response.py` |
| `OrganizationServiceListKubernetesNamespacesErrorBody` | `akuity/errors/organization_service_list_kubernetes_namespaces_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_namespaces_details

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/namespaces-details`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_namespaces_details(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, group_by: list[AkuityOrganizationV1NamespaceGroupByOrStr] | None = None, filler: AkuityOrganizationV1NamespaceFillerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `group_by` — query `groupBy` · `filler` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse, OrganizationServiceListKubernetesNamespacesDetailsErrorBody]`
- **Error**: `OrganizationServiceListKubernetesNamespacesDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1NamespaceGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_namespace_group_by.py` |
| `AkuityOrganizationV1NamespaceFillerOrStr` | `akuity/models/enums/akuity_organization_v1_namespace_filler.py` |
| `AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_namespaces_details_response.py` |
| `OrganizationServiceListKubernetesNamespacesDetailsErrorBody` | `akuity/errors/organization_service_list_kubernetes_namespaces_details_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_namespaces_details_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/namespaces-details`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_namespaces_details_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, group_by: list[AkuityOrganizationV1NamespaceGroupByOrStr] | None = None, filler: AkuityOrganizationV1NamespaceFillerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `group_by` — query `groupBy` · `filler` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse, OrganizationServiceListKubernetesNamespacesDetails1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesNamespacesDetails1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1NamespaceGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_namespace_group_by.py` |
| `AkuityOrganizationV1NamespaceFillerOrStr` | `akuity/models/enums/akuity_organization_v1_namespace_filler.py` |
| `AkuityOrganizationV1ListKubernetesNamespacesDetailsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_namespaces_details_response.py` |
| `OrganizationServiceListKubernetesNamespacesDetails1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_namespaces_details1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_namespaces_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/namespaces`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_namespaces_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, node_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `node_name` — query `nodeName`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesNamespacesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesNamespacesResponse, OrganizationServiceListKubernetesNamespaces1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesNamespaces1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesNamespacesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_namespaces_response.py` |
| `OrganizationServiceListKubernetesNamespaces1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_namespaces1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_nodes

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/nodes`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_nodes(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, group_by: list[AkuityOrganizationV1NodeGroupByOrStr] | None = None, filler: AkuityOrganizationV1NodeFillerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `group_by` — query `groupBy` · `filler` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesNodesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesNodesResponse, OrganizationServiceListKubernetesNodesErrorBody]`
- **Error**: `OrganizationServiceListKubernetesNodesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1NodeGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_node_group_by.py` |
| `AkuityOrganizationV1NodeFillerOrStr` | `akuity/models/enums/akuity_organization_v1_node_filler.py` |
| `AkuityOrganizationV1ListKubernetesNodesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_nodes_response.py` |
| `OrganizationServiceListKubernetesNodesErrorBody` | `akuity/errors/organization_service_list_kubernetes_nodes_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_nodes_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/nodes`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_nodes_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, group_by: list[AkuityOrganizationV1NodeGroupByOrStr] | None = None, filler: AkuityOrganizationV1NodeFillerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `group_by` — query `groupBy` · `filler` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesNodesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesNodesResponse, OrganizationServiceListKubernetesNodes1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesNodes1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1NodeGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_node_group_by.py` |
| `AkuityOrganizationV1NodeFillerOrStr` | `akuity/models/enums/akuity_organization_v1_node_filler.py` |
| `AkuityOrganizationV1ListKubernetesNodesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_nodes_response.py` |
| `OrganizationServiceListKubernetesNodes1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_nodes1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_pods

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/pods`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_pods(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, group_by: list[AkuityOrganizationV1PodGroupByOrStr] | None = None, filler: AkuityOrganizationV1PodFillerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `group_by` — query `groupBy` · `filler` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesPodsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesPodsResponse, OrganizationServiceListKubernetesPodsErrorBody]`
- **Error**: `OrganizationServiceListKubernetesPodsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1PodGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_pod_group_by.py` |
| `AkuityOrganizationV1PodFillerOrStr` | `akuity/models/enums/akuity_organization_v1_pod_filler.py` |
| `AkuityOrganizationV1ListKubernetesPodsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_pods_response.py` |
| `OrganizationServiceListKubernetesPodsErrorBody` | `akuity/errors/organization_service_list_kubernetes_pods_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_pods_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/pods`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_pods_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, group_by: list[AkuityOrganizationV1PodGroupByOrStr] | None = None, filler: AkuityOrganizationV1PodFillerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `group_by` — query `groupBy` · `filler` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesPodsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesPodsResponse, OrganizationServiceListKubernetesPods1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesPods1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1PodGroupByOrStr` | `akuity/models/enums/akuity_organization_v1_pod_group_by.py` |
| `AkuityOrganizationV1PodFillerOrStr` | `akuity/models/enums/akuity_organization_v1_pod_filler.py` |
| `AkuityOrganizationV1ListKubernetesPodsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_pods_response.py` |
| `OrganizationServiceListKubernetesPods1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_pods1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_resource_types

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resource-types`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_resource_types(organization_id: str, *, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesResourceTypesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesResourceTypesResponse, OrganizationServiceListKubernetesResourceTypesErrorBody]`
- **Error**: `OrganizationServiceListKubernetesResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesResourceTypesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_resource_types_response.py` |
| `OrganizationServiceListKubernetesResourceTypesErrorBody` | `akuity/errors/organization_service_list_kubernetes_resource_types_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_resource_types_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resource-types`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_resource_types_1(organization_id: str, *, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesResourceTypesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesResourceTypesResponse, OrganizationServiceListKubernetesResourceTypes1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesResourceTypes1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesResourceTypesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_resource_types_response.py` |
| `OrganizationServiceListKubernetesResourceTypes1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_resource_types1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_resources

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/resources`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_resources(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, kind: str | None = None, group: str | None = None, limit: int | None = None, offset: int | None = None, owner_id: str | None = None, name_contains: str | None = None, order_by: str | None = None, version: str | None = None, where: str | None = None, has_deletion_timestamp: bool | None = None, tree_view: bool | None = None, name: str | None = None, tree_view_name_contains: str | None = None, tree_view_resource_kinds: list[str] | None = None, tree_view_health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, labels: list[str] | None = None, annotations: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `kind` — query · `group` — query · `limit` — query · `offset` — query · `owner_id` — query `ownerId` · `name_contains` — query `nameContains` · `order_by` — query `orderBy` · `version` — query · `where` — query · `has_deletion_timestamp` — query `hasDeletionTimestamp` · `tree_view` — query `treeView` · `name` — query · `tree_view_name_contains` — query `treeViewNameContains` · `tree_view_resource_kinds` — query `treeViewResourceKinds` · `tree_view_health_statuses` — query `treeViewHealthStatuses` · `health_statuses` — query `healthStatuses` · `labels` — query · `annotations` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesResourcesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesResourcesResponse, OrganizationServiceListKubernetesResourcesErrorBody]`
- **Error**: `OrganizationServiceListKubernetesResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1HealthStatusOrStr` | `akuity/models/enums/akuity_organization_v1_health_status.py` |
| `AkuityOrganizationV1ListKubernetesResourcesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_resources_response.py` |
| `OrganizationServiceListKubernetesResourcesErrorBody` | `akuity/errors/organization_service_list_kubernetes_resources_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_resources_to_csv

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/k8s/resources-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_resources_to_csv(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, kind: str | None = None, group: str | None = None, limit: int | None = None, offset: int | None = None, owner_id: str | None = None, name_contains: str | None = None, order_by: str | None = None, version: str | None = None, where: str | None = None, has_deletion_timestamp: bool | None = None, tree_view: bool | None = None, name: str | None = None, tree_view_name_contains: str | None = None, tree_view_resource_kinds: list[str] | None = None, tree_view_health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, labels: list[str] | None = None, annotations: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `kind` — query · `group` — query · `limit` — query · `offset` — query · `owner_id` — query `ownerId` · `name_contains` — query `nameContains` · `order_by` — query `orderBy` · `version` — query · `where` — query · `has_deletion_timestamp` — query `hasDeletionTimestamp` · `tree_view` — query `treeView` · `name` — query · `tree_view_name_contains` — query `treeViewNameContains` · `tree_view_resource_kinds` — query `treeViewResourceKinds` · `tree_view_health_statuses` — query `treeViewHealthStatuses` · `health_statuses` — query `healthStatuses` · `labels` — query · `annotations` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesResourcesToCsvErrorBody]`
- **Error**: `OrganizationServiceListKubernetesResourcesToCsvErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1HealthStatusOrStr` | `akuity/models/enums/akuity_organization_v1_health_status.py` |
| `OrganizationServiceListKubernetesResourcesToCsvErrorBody` | `akuity/errors/organization_service_list_kubernetes_resources_to_csv_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_resources_to_csv_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/stream/orgs/{organization_id}/k8s/resources-csv`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_resources_to_csv_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, kind: str | None = None, group: str | None = None, limit: int | None = None, offset: int | None = None, owner_id: str | None = None, name_contains: str | None = None, order_by: str | None = None, version: str | None = None, where: str | None = None, has_deletion_timestamp: bool | None = None, tree_view: bool | None = None, name: str | None = None, tree_view_name_contains: str | None = None, tree_view_resource_kinds: list[str] | None = None, tree_view_health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, labels: list[str] | None = None, annotations: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `kind` — query · `group` — query · `limit` — query · `offset` — query · `owner_id` — query `ownerId` · `name_contains` — query `nameContains` · `order_by` — query `orderBy` · `version` — query · `where` — query · `has_deletion_timestamp` — query `hasDeletionTimestamp` · `tree_view` — query `treeView` · `name` — query · `tree_view_name_contains` — query `treeViewNameContains` · `tree_view_resource_kinds` — query `treeViewResourceKinds` · `tree_view_health_statuses` — query `treeViewHealthStatuses` · `health_statuses` — query `healthStatuses` · `labels` — query · `annotations` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, OrganizationServiceListKubernetesResourcesToCsv1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesResourcesToCsv1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1HealthStatusOrStr` | `akuity/models/enums/akuity_organization_v1_health_status.py` |
| `OrganizationServiceListKubernetesResourcesToCsv1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_resources_to_csv1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_resources_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_resources_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, kind: str | None = None, group: str | None = None, limit: int | None = None, offset: int | None = None, owner_id: str | None = None, name_contains: str | None = None, order_by: str | None = None, version: str | None = None, where: str | None = None, has_deletion_timestamp: bool | None = None, tree_view: bool | None = None, name: str | None = None, tree_view_name_contains: str | None = None, tree_view_resource_kinds: list[str] | None = None, tree_view_health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, health_statuses: list[AkuityOrganizationV1HealthStatusOrStr] | None = None, labels: list[str] | None = None, annotations: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `kind` — query · `group` — query · `limit` — query · `offset` — query · `owner_id` — query `ownerId` · `name_contains` — query `nameContains` · `order_by` — query `orderBy` · `version` — query · `where` — query · `has_deletion_timestamp` — query `hasDeletionTimestamp` · `tree_view` — query `treeView` · `name` — query · `tree_view_name_contains` — query `treeViewNameContains` · `tree_view_resource_kinds` — query `treeViewResourceKinds` · `tree_view_health_statuses` — query `treeViewHealthStatuses` · `health_statuses` — query `healthStatuses` · `labels` — query · `annotations` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesResourcesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesResourcesResponse, OrganizationServiceListKubernetesResources1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesResources1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1HealthStatusOrStr` | `akuity/models/enums/akuity_organization_v1_health_status.py` |
| `AkuityOrganizationV1ListKubernetesResourcesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_resources_response.py` |
| `OrganizationServiceListKubernetesResources1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_resources1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_timeline_events

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/timeline-events`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_timeline_events(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, timeline_resource_ids: list[str] | None = None, application_names: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `timeline_resource_ids` — query `timelineResourceIds` · `application_names` — query `applicationNames`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesTimelineEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesTimelineEventsResponse, OrganizationServiceListKubernetesTimelineEventsErrorBody]`
- **Error**: `OrganizationServiceListKubernetesTimelineEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesTimelineEventsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_timeline_events_response.py` |
| `OrganizationServiceListKubernetesTimelineEventsErrorBody` | `akuity/errors/organization_service_list_kubernetes_timeline_events_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_timeline_events_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/timeline-events`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_timeline_events_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, timeline_resource_ids: list[str] | None = None, application_names: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `timeline_resource_ids` — query `timelineResourceIds` · `application_names` — query `applicationNames`
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesTimelineEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesTimelineEventsResponse, OrganizationServiceListKubernetesTimelineEvents1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesTimelineEvents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesTimelineEventsResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_timeline_events_response.py` |
| `OrganizationServiceListKubernetesTimelineEvents1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_timeline_events1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_timeline_resources

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/timeline-resources`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_timeline_resources(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, group: str | None = None, kind: str | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `group` — query · `kind` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesTimelineResourcesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesTimelineResourcesResponse, OrganizationServiceListKubernetesTimelineResourcesErrorBody]`
- **Error**: `OrganizationServiceListKubernetesTimelineResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesTimelineResourcesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_timeline_resources_response.py` |
| `OrganizationServiceListKubernetesTimelineResourcesErrorBody` | `akuity/errors/organization_service_list_kubernetes_timeline_resources_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_kubernetes_timeline_resources_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/timeline-resources`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_kubernetes_timeline_resources_1(organization_id: str, *, instance_id: str | None = None, cluster_ids: list[str] | None = None, namespaces: list[str] | None = None, group: str | None = None, kind: str | None = None, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `cluster_ids` — query `clusterIds` · `namespaces` — query · `group` — query · `kind` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListKubernetesTimelineResourcesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListKubernetesTimelineResourcesResponse, OrganizationServiceListKubernetesTimelineResources1ErrorBody]`
- **Error**: `OrganizationServiceListKubernetesTimelineResources1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListKubernetesTimelineResourcesResponse` | `akuity/models/akuity_organization_v1_list_kubernetes_timeline_resources_response.py` |
| `OrganizationServiceListKubernetesTimelineResources1ErrorBody` | `akuity/errors/organization_service_list_kubernetes_timeline_resources1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_notification_configs

- **Route**: `GET /api/v1/orgs/{organization_id}/notification-configs`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_notification_configs(organization_id: str, *, limit: str | None = None, offset: str | None = None, delivery_methods: list[AkuityOrganizationV1DeliveryMethodOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `limit` — query · `offset` — query · `delivery_methods` — query `deliveryMethods`
- **Returns (parsed)**: `AkuityOrganizationV1ListNotificationConfigsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListNotificationConfigsResponse, OrganizationServiceListNotificationConfigsErrorBody]`
- **Error**: `OrganizationServiceListNotificationConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1DeliveryMethodOrStr` | `akuity/models/enums/akuity_organization_v1_delivery_method.py` |
| `AkuityOrganizationV1ListNotificationConfigsResponse` | `akuity/models/akuity_organization_v1_list_notification_configs_response.py` |
| `OrganizationServiceListNotificationConfigsErrorBody` | `akuity/errors/organization_service_list_notification_configs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_notification_delivery_history

- **Route**: `GET /api/v1/orgs/{organization_id}/notification-configs/{id}/delivery-history`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_notification_delivery_history(organization_id: str, id_: str, *, limit: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListNotificationDeliveryHistoryResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListNotificationDeliveryHistoryResponse, OrganizationServiceListNotificationDeliveryHistoryErrorBody]`
- **Error**: `OrganizationServiceListNotificationDeliveryHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListNotificationDeliveryHistoryResponse` | `akuity/models/akuity_organization_v1_list_notification_delivery_history_response.py` |
| `OrganizationServiceListNotificationDeliveryHistoryErrorBody` | `akuity/errors/organization_service_list_notification_delivery_history_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_organization_api_keys

- **Route**: `GET /api/v1/organizations/{id}/apikeys`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_organization_api_keys(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1ListOrganizationApiKeysResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListOrganizationApiKeysResponse, OrganizationServiceListOrganizationApiKeysErrorBody]`
- **Error**: `OrganizationServiceListOrganizationApiKeysErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListOrganizationApiKeysResponse` | `akuity/models/akuity_organization_v1_list_organization_api_keys_response.py` |
| `OrganizationServiceListOrganizationApiKeysErrorBody` | `akuity/errors/organization_service_list_organization_api_keys_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_organization_domains

- **Route**: `GET /api/v1/organizations/{organization_id}/domains`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_organization_domains(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListOrganizationDomainsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListOrganizationDomainsResponse, OrganizationServiceListOrganizationDomainsErrorBody]`
- **Error**: `OrganizationServiceListOrganizationDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListOrganizationDomainsResponse` | `akuity/models/akuity_organization_v1_list_organization_domains_response.py` |
| `OrganizationServiceListOrganizationDomainsErrorBody` | `akuity/errors/organization_service_list_organization_domains_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_organization_invitees

- **Route**: `GET /api/v1/organizations/{id}/invitees`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_organization_invitees(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1ListOrganizationInviteesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListOrganizationInviteesResponse, OrganizationServiceListOrganizationInviteesErrorBody]`
- **Error**: `OrganizationServiceListOrganizationInviteesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListOrganizationInviteesResponse` | `akuity/models/akuity_organization_v1_list_organization_invitees_response.py` |
| `OrganizationServiceListOrganizationInviteesErrorBody` | `akuity/errors/organization_service_list_organization_invitees_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_organization_members

- **Route**: `GET /api/v1/organizations/{id}/members`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_organization_members(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AkuityOrganizationV1ListOrganizationMembersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListOrganizationMembersResponse, OrganizationServiceListOrganizationMembersErrorBody]`
- **Error**: `OrganizationServiceListOrganizationMembersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListOrganizationMembersResponse` | `akuity/models/akuity_organization_v1_list_organization_members_response.py` |
| `OrganizationServiceListOrganizationMembersErrorBody` | `akuity/errors/organization_service_list_organization_members_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_team_members

- **Route**: `GET /api/v1/orgs/{organization_id}/teams/{team_name}/members`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_team_members(organization_id: str, team_name: str, *, limit: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `team_name`
- **Params**: `organization_id` — path · `team_name` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListTeamMembersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListTeamMembersResponse, OrganizationServiceListTeamMembersErrorBody]`
- **Error**: `OrganizationServiceListTeamMembersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListTeamMembersResponse` | `akuity/models/akuity_organization_v1_list_team_members_response.py` |
| `OrganizationServiceListTeamMembersErrorBody` | `akuity/errors/organization_service_list_team_members_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_teams

- **Route**: `GET /api/v1/orgs/{organization_id}/teams`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_teams(organization_id: str, *, limit: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListTeamsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListTeamsResponse, OrganizationServiceListTeamsErrorBody]`
- **Error**: `OrganizationServiceListTeamsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListTeamsResponse` | `akuity/models/akuity_organization_v1_list_teams_response.py` |
| `OrganizationServiceListTeamsErrorBody` | `akuity/errors/organization_service_list_teams_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_users_mfa_status

- **Route**: `GET /api/v1/organizations/{organization_id}/users-mfa-status`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_users_mfa_status(organization_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListUsersMfaStatusResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListUsersMfaStatusResponse, OrganizationServiceListUsersMfaStatusErrorBody]`
- **Error**: `OrganizationServiceListUsersMfaStatusErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListUsersMfaStatusResponse` | `akuity/models/akuity_organization_v1_list_users_mfa_status_response.py` |
| `OrganizationServiceListUsersMfaStatusErrorBody` | `akuity/errors/organization_service_list_users_mfa_status_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_workspace_api_keys

- **Route**: `GET /api/v1/organizations/{id}/workspaces/{workspace_id}/apikeys`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_workspace_api_keys(id_: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `workspace_id`
- **Params**: `id_` — path `id` · `workspace_id` — path
- **Returns (parsed)**: `AkuityOrganizationV1ListWorkspaceApiKeysResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListWorkspaceApiKeysResponse, OrganizationServiceListWorkspaceApiKeysErrorBody]`
- **Error**: `OrganizationServiceListWorkspaceApiKeysErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListWorkspaceApiKeysResponse` | `akuity/models/akuity_organization_v1_list_workspace_api_keys_response.py` |
| `OrganizationServiceListWorkspaceApiKeysErrorBody` | `akuity/errors/organization_service_list_workspace_api_keys_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_workspace_custom_roles

- **Route**: `GET /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/custom-roles`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_workspace_custom_roles(organization_id: str, workspace_id: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListWorkspaceCustomRolesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListWorkspaceCustomRolesResponse, OrganizationServiceListWorkspaceCustomRolesErrorBody]`
- **Error**: `OrganizationServiceListWorkspaceCustomRolesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListWorkspaceCustomRolesResponse` | `akuity/models/akuity_organization_v1_list_workspace_custom_roles_response.py` |
| `OrganizationServiceListWorkspaceCustomRolesErrorBody` | `akuity/errors/organization_service_list_workspace_custom_roles_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_workspace_members

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/members`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_workspace_members(organization_id: str, workspace_id: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListWorkspaceMembersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListWorkspaceMembersResponse, OrganizationServiceListWorkspaceMembersErrorBody]`
- **Error**: `OrganizationServiceListWorkspaceMembersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListWorkspaceMembersResponse` | `akuity/models/akuity_organization_v1_list_workspace_members_response.py` |
| `OrganizationServiceListWorkspaceMembersErrorBody` | `akuity/errors/organization_service_list_workspace_members_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_list_workspaces

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_list_workspaces(organization_id: str, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `limit` — query · `offset` — query
- **Returns (parsed)**: `AkuityOrganizationV1ListWorkspacesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ListWorkspacesResponse, OrganizationServiceListWorkspacesErrorBody]`
- **Error**: `OrganizationServiceListWorkspacesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ListWorkspacesResponse` | `akuity/models/akuity_organization_v1_list_workspaces_response.py` |
| `OrganizationServiceListWorkspacesErrorBody` | `akuity/errors/organization_service_list_workspaces_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_ping_notification_config

- **Route**: `POST /api/v1/orgs/{organization_id}/notification-configs/{id}/ping`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_ping_notification_config(organization_id: str, id_: str, body: AkuityOrganizationV1PingNotificationConfigRequest | AkuityOrganizationV1PingNotificationConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServicePingNotificationConfigErrorBody]`
- **Error**: `OrganizationServicePingNotificationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1PingNotificationConfigRequest` | `akuity/models/akuity_organization_v1_ping_notification_config_request.py` |
| `AkuityOrganizationV1PingNotificationConfigRequestDict` | `akuity/models/akuity_organization_v1_ping_notification_config_request.py` |
| `OrganizationServicePingNotificationConfigErrorBody` | `akuity/errors/organization_service_ping_notification_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_redeliver_notification

- **Route**: `POST /api/v1/orgs/{organization_id}/notification-configs/{config_id}/notifications/{id}/redeliver`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_redeliver_notification(organization_id: str, config_id: str, id_: str, body: AkuityOrganizationV1RedeliverNotificationRequest | AkuityOrganizationV1RedeliverNotificationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `config_id`, `id_`, `body`
- **Params**: `organization_id` — path · `config_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceRedeliverNotificationErrorBody]`
- **Error**: `OrganizationServiceRedeliverNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1RedeliverNotificationRequest` | `akuity/models/akuity_organization_v1_redeliver_notification_request.py` |
| `AkuityOrganizationV1RedeliverNotificationRequestDict` | `akuity/models/akuity_organization_v1_redeliver_notification_request.py` |
| `OrganizationServiceRedeliverNotificationErrorBody` | `akuity/errors/organization_service_redeliver_notification_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_reject_organization

- **Route**: `POST /api/v1/organizations/{id}/reject`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_reject_organization(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceRejectOrganizationErrorBody]`
- **Error**: `OrganizationServiceRejectOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceRejectOrganizationErrorBody` | `akuity/errors/organization_service_reject_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_remove_organization_member

- **Route**: `DELETE /api/v1/organizations/{id}/members/{member_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_remove_organization_member(id_: str, member_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `member_id`
- **Params**: `id_` — path `id` · `member_id` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceRemoveOrganizationMemberErrorBody]`
- **Error**: `OrganizationServiceRemoveOrganizationMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceRemoveOrganizationMemberErrorBody` | `akuity/errors/organization_service_remove_organization_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_remove_team_member

- **Route**: `DELETE /api/v1/orgs/{organization_id}/teams/{team_name}/members/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_remove_team_member(organization_id: str, team_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `team_name`, `id_`
- **Params**: `organization_id` — path · `team_name` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceRemoveTeamMemberErrorBody]`
- **Error**: `OrganizationServiceRemoveTeamMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceRemoveTeamMemberErrorBody` | `akuity/errors/organization_service_remove_team_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_remove_workspace_member

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/members/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_remove_workspace_member(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceRemoveWorkspaceMemberErrorBody]`
- **Error**: `OrganizationServiceRemoveWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrganizationServiceRemoveWorkspaceMemberErrorBody` | `akuity/errors/organization_service_remove_workspace_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_request_mfa_reset

- **Route**: `POST /api/v1/organizations/{organization_id}/users/{email}/mfa/reset`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_request_mfa_reset(organization_id: str, email: str, body: AkuityOrganizationV1RequestMfaResetRequest | AkuityOrganizationV1RequestMfaResetRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `email`, `body`
- **Params**: `organization_id` — path · `email` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceRequestMfaResetErrorBody]`
- **Error**: `OrganizationServiceRequestMfaResetErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1RequestMfaResetRequest` | `akuity/models/akuity_organization_v1_request_mfa_reset_request.py` |
| `AkuityOrganizationV1RequestMfaResetRequestDict` | `akuity/models/akuity_organization_v1_request_mfa_reset_request.py` |
| `OrganizationServiceRequestMfaResetErrorBody` | `akuity/errors/organization_service_request_mfa_reset_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_resolve_incidents

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/incidents/resolve`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_resolve_incidents(organization_id: str, body: AkuityOrganizationV1ResolveIncidentsRequest | AkuityOrganizationV1ResolveIncidentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceResolveIncidentsErrorBody]`
- **Error**: `OrganizationServiceResolveIncidentsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ResolveIncidentsRequest` | `akuity/models/akuity_organization_v1_resolve_incidents_request.py` |
| `AkuityOrganizationV1ResolveIncidentsRequestDict` | `akuity/models/akuity_organization_v1_resolve_incidents_request.py` |
| `OrganizationServiceResolveIncidentsErrorBody` | `akuity/errors/organization_service_resolve_incidents_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_resolve_incidents_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/incidents/resolve`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_resolve_incidents_1(organization_id: str, body: AkuityOrganizationV1ResolveIncidentsRequest | AkuityOrganizationV1ResolveIncidentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceResolveIncidents1ErrorBody]`
- **Error**: `OrganizationServiceResolveIncidents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ResolveIncidentsRequest` | `akuity/models/akuity_organization_v1_resolve_incidents_request.py` |
| `AkuityOrganizationV1ResolveIncidentsRequestDict` | `akuity/models/akuity_organization_v1_resolve_incidents_request.py` |
| `OrganizationServiceResolveIncidents1ErrorBody` | `akuity/errors/organization_service_resolve_incidents1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_resolve_kubernetes_assistant_conversation

- **Route**: `POST /api/v1/orgs/{organization_id}/k8s/resources/{resource_id}/resolve-assistant-conversation`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_resolve_kubernetes_assistant_conversation(organization_id: str, resource_id: str, body: AkuityOrganizationV1ResolveKubernetesAssistantConversationRequest | AkuityOrganizationV1ResolveKubernetesAssistantConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`, `body`
- **Params**: `organization_id` — path · `resource_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse, OrganizationServiceResolveKubernetesAssistantConversationErrorBody]`
- **Error**: `OrganizationServiceResolveKubernetesAssistantConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ResolveKubernetesAssistantConversationRequest` | `akuity/models/akuity_organization_v1_resolve_kubernetes_assistant_conversation_request.py` |
| `AkuityOrganizationV1ResolveKubernetesAssistantConversationRequestDict` | `akuity/models/akuity_organization_v1_resolve_kubernetes_assistant_conversation_request.py` |
| `AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse` | `akuity/models/akuity_organization_v1_resolve_kubernetes_assistant_conversation_response.py` |
| `OrganizationServiceResolveKubernetesAssistantConversationErrorBody` | `akuity/errors/organization_service_resolve_kubernetes_assistant_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_resolve_kubernetes_assistant_conversation_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/resources/{resource_id}/resolve-assistant-conversation`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_resolve_kubernetes_assistant_conversation_1(organization_id: str, resource_id: str, body: AkuityOrganizationV1ResolveKubernetesAssistantConversationRequest | AkuityOrganizationV1ResolveKubernetesAssistantConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `resource_id`, `body`
- **Params**: `organization_id` — path · `resource_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse, OrganizationServiceResolveKubernetesAssistantConversation1ErrorBody]`
- **Error**: `OrganizationServiceResolveKubernetesAssistantConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ResolveKubernetesAssistantConversationRequest` | `akuity/models/akuity_organization_v1_resolve_kubernetes_assistant_conversation_request.py` |
| `AkuityOrganizationV1ResolveKubernetesAssistantConversationRequestDict` | `akuity/models/akuity_organization_v1_resolve_kubernetes_assistant_conversation_request.py` |
| `AkuityOrganizationV1ResolveKubernetesAssistantConversationResponse` | `akuity/models/akuity_organization_v1_resolve_kubernetes_assistant_conversation_response.py` |
| `OrganizationServiceResolveKubernetesAssistantConversation1ErrorBody` | `akuity/errors/organization_service_resolve_kubernetes_assistant_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_set_ai_tool_approval_status

- **Route**: `PUT /api/v1/orgs/{organization_id}/ai/conversations/{conversation_id}/tools/{tool_call_id}/approval-status`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_set_ai_tool_approval_status(organization_id: str, conversation_id: str, tool_call_id: str, body: AkuityOrganizationV1SetAiToolApprovalStatusRequest | AkuityOrganizationV1SetAiToolApprovalStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `tool_call_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `tool_call_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceSetAiToolApprovalStatusErrorBody]`
- **Error**: `OrganizationServiceSetAiToolApprovalStatusErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1SetAiToolApprovalStatusRequest` | `akuity/models/akuity_organization_v1_set_ai_tool_approval_status_request.py` |
| `AkuityOrganizationV1SetAiToolApprovalStatusRequestDict` | `akuity/models/akuity_organization_v1_set_ai_tool_approval_status_request.py` |
| `OrganizationServiceSetAiToolApprovalStatusErrorBody` | `akuity/errors/organization_service_set_ai_tool_approval_status_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_set_ai_tool_approval_status_1

- **Route**: `PUT /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{conversation_id}/tools/{tool_call_id}/approval-status`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_set_ai_tool_approval_status_1(organization_id: str, conversation_id: str, tool_call_id: str, body: AkuityOrganizationV1SetAiToolApprovalStatusRequest | AkuityOrganizationV1SetAiToolApprovalStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `tool_call_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `tool_call_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceSetAiToolApprovalStatus1ErrorBody]`
- **Error**: `OrganizationServiceSetAiToolApprovalStatus1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1SetAiToolApprovalStatusRequest` | `akuity/models/akuity_organization_v1_set_ai_tool_approval_status_request.py` |
| `AkuityOrganizationV1SetAiToolApprovalStatusRequestDict` | `akuity/models/akuity_organization_v1_set_ai_tool_approval_status_request.py` |
| `OrganizationServiceSetAiToolApprovalStatus1ErrorBody` | `akuity/errors/organization_service_set_ai_tool_approval_status1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_share_ai_conversation

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/conversations/{id}/share`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_share_ai_conversation(organization_id: str, id_: str, body: AkuityOrganizationV1ShareAiConversationRequest | AkuityOrganizationV1ShareAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1ShareAiConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ShareAiConversationResponse, OrganizationServiceShareAiConversationErrorBody]`
- **Error**: `OrganizationServiceShareAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ShareAiConversationRequest` | `akuity/models/akuity_organization_v1_share_ai_conversation_request.py` |
| `AkuityOrganizationV1ShareAiConversationRequestDict` | `akuity/models/akuity_organization_v1_share_ai_conversation_request.py` |
| `AkuityOrganizationV1ShareAiConversationResponse` | `akuity/models/akuity_organization_v1_share_ai_conversation_response.py` |
| `OrganizationServiceShareAiConversationErrorBody` | `akuity/errors/organization_service_share_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_share_ai_conversation_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{id}/share`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_share_ai_conversation_1(organization_id: str, id_: str, body: AkuityOrganizationV1ShareAiConversationRequest | AkuityOrganizationV1ShareAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1ShareAiConversationResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1ShareAiConversationResponse, OrganizationServiceShareAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceShareAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1ShareAiConversationRequest` | `akuity/models/akuity_organization_v1_share_ai_conversation_request.py` |
| `AkuityOrganizationV1ShareAiConversationRequestDict` | `akuity/models/akuity_organization_v1_share_ai_conversation_request.py` |
| `AkuityOrganizationV1ShareAiConversationResponse` | `akuity/models/akuity_organization_v1_share_ai_conversation_response.py` |
| `OrganizationServiceShareAiConversation1ErrorBody` | `akuity/errors/organization_service_share_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_spotlight_search_kubernetes_resources

- **Route**: `GET /api/v1/orgs/{organization_id}/k8s/spotlight-search`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_spotlight_search_kubernetes_resources(organization_id: str, *, instance_id: str | None = None, query: str | None = None, limit: int | None = None, offset: int | None = None, ai_search: bool | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `query` — query · `limit` — query · `offset` — query · `ai_search` — query `aiSearch` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse, OrganizationServiceSpotlightSearchKubernetesResourcesErrorBody]`
- **Error**: `OrganizationServiceSpotlightSearchKubernetesResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse` | `akuity/models/akuity_organization_v1_spotlight_search_kubernetes_resources_response.py` |
| `OrganizationServiceSpotlightSearchKubernetesResourcesErrorBody` | `akuity/errors/organization_service_spotlight_search_kubernetes_resources_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_spotlight_search_kubernetes_resources_1

- **Route**: `GET /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/k8s/spotlight-search`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_spotlight_search_kubernetes_resources_1(organization_id: str, *, instance_id: str | None = None, query: str | None = None, limit: int | None = None, offset: int | None = None, ai_search: bool | None = None, kargo_instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `query` — query · `limit` — query · `offset` — query · `ai_search` — query `aiSearch` · `kargo_instance_id` — query `kargoInstanceId`
- **Returns (parsed)**: `AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse, OrganizationServiceSpotlightSearchKubernetesResources1ErrorBody]`
- **Error**: `OrganizationServiceSpotlightSearchKubernetesResources1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1SpotlightSearchKubernetesResourcesResponse` | `akuity/models/akuity_organization_v1_spotlight_search_kubernetes_resources_response.py` |
| `OrganizationServiceSpotlightSearchKubernetesResources1ErrorBody` | `akuity/errors/organization_service_spotlight_search_kubernetes_resources1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_suspend_ai_conversation

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/conversations/{id}/suspend`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_suspend_ai_conversation(organization_id: str, id_: str, body: AkuityOrganizationV1SuspendAiConversationRequest | AkuityOrganizationV1SuspendAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceSuspendAiConversationErrorBody]`
- **Error**: `OrganizationServiceSuspendAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1SuspendAiConversationRequest` | `akuity/models/akuity_organization_v1_suspend_ai_conversation_request.py` |
| `AkuityOrganizationV1SuspendAiConversationRequestDict` | `akuity/models/akuity_organization_v1_suspend_ai_conversation_request.py` |
| `OrganizationServiceSuspendAiConversationErrorBody` | `akuity/errors/organization_service_suspend_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_suspend_ai_conversation_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{id}/suspend`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_suspend_ai_conversation_1(organization_id: str, id_: str, body: AkuityOrganizationV1SuspendAiConversationRequest | AkuityOrganizationV1SuspendAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceSuspendAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceSuspendAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1SuspendAiConversationRequest` | `akuity/models/akuity_organization_v1_suspend_ai_conversation_request.py` |
| `AkuityOrganizationV1SuspendAiConversationRequestDict` | `akuity/models/akuity_organization_v1_suspend_ai_conversation_request.py` |
| `OrganizationServiceSuspendAiConversation1ErrorBody` | `akuity/errors/organization_service_suspend_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_uninvite_organization_member

- **Route**: `POST /api/v1/organizations/{id}/members/uninvite`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_uninvite_organization_member(id_: str, body: AkuityOrganizationV1UninviteOrganizationMemberRequest | AkuityOrganizationV1UninviteOrganizationMemberRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUninviteOrganizationMemberErrorBody]`
- **Error**: `OrganizationServiceUninviteOrganizationMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UninviteOrganizationMemberRequest` | `akuity/models/akuity_organization_v1_uninvite_organization_member_request.py` |
| `AkuityOrganizationV1UninviteOrganizationMemberRequestDict` | `akuity/models/akuity_organization_v1_uninvite_organization_member_request.py` |
| `OrganizationServiceUninviteOrganizationMemberErrorBody` | `akuity/errors/organization_service_uninvite_organization_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_unshare_ai_conversation

- **Route**: `POST /api/v1/orgs/{organization_id}/ai/conversations/{id}/unshare`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_unshare_ai_conversation(organization_id: str, id_: str, body: AkuityOrganizationV1UnshareAiConversationRequest | AkuityOrganizationV1UnshareAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUnshareAiConversationErrorBody]`
- **Error**: `OrganizationServiceUnshareAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UnshareAiConversationRequest` | `akuity/models/akuity_organization_v1_unshare_ai_conversation_request.py` |
| `AkuityOrganizationV1UnshareAiConversationRequestDict` | `akuity/models/akuity_organization_v1_unshare_ai_conversation_request.py` |
| `OrganizationServiceUnshareAiConversationErrorBody` | `akuity/errors/organization_service_unshare_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_unshare_ai_conversation_1

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{id}/unshare`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_unshare_ai_conversation_1(organization_id: str, id_: str, body: AkuityOrganizationV1UnshareAiConversationRequest | AkuityOrganizationV1UnshareAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUnshareAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceUnshareAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UnshareAiConversationRequest` | `akuity/models/akuity_organization_v1_unshare_ai_conversation_request.py` |
| `AkuityOrganizationV1UnshareAiConversationRequestDict` | `akuity/models/akuity_organization_v1_unshare_ai_conversation_request.py` |
| `OrganizationServiceUnshareAiConversation1ErrorBody` | `akuity/errors/organization_service_unshare_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_ai_conversation

- **Route**: `PUT /api/v1/orgs/{organization_id}/ai/conversations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_ai_conversation(organization_id: str, id_: str, body: AkuityOrganizationV1UpdateAiConversationRequest | AkuityOrganizationV1UpdateAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateAiConversationErrorBody]`
- **Error**: `OrganizationServiceUpdateAiConversationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateAiConversationRequest` | `akuity/models/akuity_organization_v1_update_ai_conversation_request.py` |
| `AkuityOrganizationV1UpdateAiConversationRequestDict` | `akuity/models/akuity_organization_v1_update_ai_conversation_request.py` |
| `OrganizationServiceUpdateAiConversationErrorBody` | `akuity/errors/organization_service_update_ai_conversation_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_ai_conversation_feedback

- **Route**: `PATCH /api/v1/orgs/{organization_id}/ai/conversations/{conversation_id}/conversation-feedback`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_ai_conversation_feedback(organization_id: str, conversation_id: str, body: AkuityOrganizationV1UpdateAiConversationFeedbackRequest | AkuityOrganizationV1UpdateAiConversationFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateAiConversationFeedbackErrorBody]`
- **Error**: `OrganizationServiceUpdateAiConversationFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateAiConversationFeedbackRequest` | `akuity/models/akuity_organization_v1_update_ai_conversation_feedback_request.py` |
| `AkuityOrganizationV1UpdateAiConversationFeedbackRequestDict` | `akuity/models/akuity_organization_v1_update_ai_conversation_feedback_request.py` |
| `OrganizationServiceUpdateAiConversationFeedbackErrorBody` | `akuity/errors/organization_service_update_ai_conversation_feedback_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_ai_conversation_feedback_1

- **Route**: `PATCH /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{conversation_id}/conversation-feedback`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_ai_conversation_feedback_1(organization_id: str, conversation_id: str, body: AkuityOrganizationV1UpdateAiConversationFeedbackRequest | AkuityOrganizationV1UpdateAiConversationFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateAiConversationFeedback1ErrorBody]`
- **Error**: `OrganizationServiceUpdateAiConversationFeedback1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateAiConversationFeedbackRequest` | `akuity/models/akuity_organization_v1_update_ai_conversation_feedback_request.py` |
| `AkuityOrganizationV1UpdateAiConversationFeedbackRequestDict` | `akuity/models/akuity_organization_v1_update_ai_conversation_feedback_request.py` |
| `OrganizationServiceUpdateAiConversationFeedback1ErrorBody` | `akuity/errors/organization_service_update_ai_conversation_feedback1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_ai_conversation_1

- **Route**: `PUT /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_ai_conversation_1(organization_id: str, id_: str, body: AkuityOrganizationV1UpdateAiConversationRequest | AkuityOrganizationV1UpdateAiConversationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateAiConversation1ErrorBody]`
- **Error**: `OrganizationServiceUpdateAiConversation1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateAiConversationRequest` | `akuity/models/akuity_organization_v1_update_ai_conversation_request.py` |
| `AkuityOrganizationV1UpdateAiConversationRequestDict` | `akuity/models/akuity_organization_v1_update_ai_conversation_request.py` |
| `OrganizationServiceUpdateAiConversation1ErrorBody` | `akuity/errors/organization_service_update_ai_conversation1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_ai_message_feedback

- **Route**: `PATCH /api/v1/orgs/{organization_id}/ai/conversations/{conversation_id}/feedback`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_ai_message_feedback(organization_id: str, conversation_id: str, body: AkuityOrganizationV1UpdateAiMessageFeedbackRequest | AkuityOrganizationV1UpdateAiMessageFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateAiMessageFeedbackErrorBody]`
- **Error**: `OrganizationServiceUpdateAiMessageFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateAiMessageFeedbackRequest` | `akuity/models/akuity_organization_v1_update_ai_message_feedback_request.py` |
| `AkuityOrganizationV1UpdateAiMessageFeedbackRequestDict` | `akuity/models/akuity_organization_v1_update_ai_message_feedback_request.py` |
| `OrganizationServiceUpdateAiMessageFeedbackErrorBody` | `akuity/errors/organization_service_update_ai_message_feedback_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_ai_message_feedback_1

- **Route**: `PATCH /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/ai/conversations/{conversation_id}/feedback`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_ai_message_feedback_1(organization_id: str, conversation_id: str, body: AkuityOrganizationV1UpdateAiMessageFeedbackRequest | AkuityOrganizationV1UpdateAiMessageFeedbackRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `conversation_id`, `body`
- **Params**: `organization_id` — path · `conversation_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateAiMessageFeedback1ErrorBody]`
- **Error**: `OrganizationServiceUpdateAiMessageFeedback1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateAiMessageFeedbackRequest` | `akuity/models/akuity_organization_v1_update_ai_message_feedback_request.py` |
| `AkuityOrganizationV1UpdateAiMessageFeedbackRequestDict` | `akuity/models/akuity_organization_v1_update_ai_message_feedback_request.py` |
| `OrganizationServiceUpdateAiMessageFeedback1ErrorBody` | `akuity/errors/organization_service_update_ai_message_feedback1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_argocd_instances_quota

- **Route**: `PUT /api/v1/orgs/{organization_id}/instances/quota`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_argocd_instances_quota(organization_id: str, body: AkuityOrganizationV1UpdateArgocdInstancesQuotaRequest | AkuityOrganizationV1UpdateArgocdInstancesQuotaRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateArgocdInstancesQuotaErrorBody]`
- **Error**: `OrganizationServiceUpdateArgocdInstancesQuotaErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateArgocdInstancesQuotaRequest` | `akuity/models/akuity_organization_v1_update_argocd_instances_quota_request.py` |
| `AkuityOrganizationV1UpdateArgocdInstancesQuotaRequestDict` | `akuity/models/akuity_organization_v1_update_argocd_instances_quota_request.py` |
| `OrganizationServiceUpdateArgocdInstancesQuotaErrorBody` | `akuity/errors/organization_service_update_argocd_instances_quota_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_billing_details

- **Route**: `PATCH /api/v1/organizations/{id}/billing`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_billing_details(id_: str, body: AkuityOrganizationV1UpdateBillingDetailsRequest | AkuityOrganizationV1UpdateBillingDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateBillingDetailsErrorBody]`
- **Error**: `OrganizationServiceUpdateBillingDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateBillingDetailsRequest` | `akuity/models/akuity_organization_v1_update_billing_details_request.py` |
| `AkuityOrganizationV1UpdateBillingDetailsRequestDict` | `akuity/models/akuity_organization_v1_update_billing_details_request.py` |
| `OrganizationServiceUpdateBillingDetailsErrorBody` | `akuity/errors/organization_service_update_billing_details_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_custom_role

- **Route**: `PATCH /api/v1/organizations/{organization_id}/custom-roles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_custom_role(organization_id: str, id_: str, body: AkuityOrganizationV1UpdateCustomRoleRequest | AkuityOrganizationV1UpdateCustomRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateCustomRoleResponse, OrganizationServiceUpdateCustomRoleErrorBody]`
- **Error**: `OrganizationServiceUpdateCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateCustomRoleRequest` | `akuity/models/akuity_organization_v1_update_custom_role_request.py` |
| `AkuityOrganizationV1UpdateCustomRoleRequestDict` | `akuity/models/akuity_organization_v1_update_custom_role_request.py` |
| `AkuityOrganizationV1UpdateCustomRoleResponse` | `akuity/models/akuity_organization_v1_update_custom_role_response.py` |
| `OrganizationServiceUpdateCustomRoleErrorBody` | `akuity/errors/organization_service_update_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_kargo_instances_quota

- **Route**: `PUT /api/v1/orgs/{organization_id}/kargo-instances/quota`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_kargo_instances_quota(organization_id: str, body: AkuityOrganizationV1UpdateKargoInstancesQuotaRequest | AkuityOrganizationV1UpdateKargoInstancesQuotaRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateKargoInstancesQuotaErrorBody]`
- **Error**: `OrganizationServiceUpdateKargoInstancesQuotaErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateKargoInstancesQuotaRequest` | `akuity/models/akuity_organization_v1_update_kargo_instances_quota_request.py` |
| `AkuityOrganizationV1UpdateKargoInstancesQuotaRequestDict` | `akuity/models/akuity_organization_v1_update_kargo_instances_quota_request.py` |
| `OrganizationServiceUpdateKargoInstancesQuotaErrorBody` | `akuity/errors/organization_service_update_kargo_instances_quota_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_notification_config

- **Route**: `PUT /api/v1/orgs/{organization_id}/notification-configs/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_notification_config(organization_id: str, id_: str, body: AkuityOrganizationV1UpdateNotificationConfigRequest | AkuityOrganizationV1UpdateNotificationConfigRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateNotificationConfigResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateNotificationConfigResponse, OrganizationServiceUpdateNotificationConfigErrorBody]`
- **Error**: `OrganizationServiceUpdateNotificationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateNotificationConfigRequest` | `akuity/models/akuity_organization_v1_update_notification_config_request.py` |
| `AkuityOrganizationV1UpdateNotificationConfigRequestDict` | `akuity/models/akuity_organization_v1_update_notification_config_request.py` |
| `AkuityOrganizationV1UpdateNotificationConfigResponse` | `akuity/models/akuity_organization_v1_update_notification_config_response.py` |
| `OrganizationServiceUpdateNotificationConfigErrorBody` | `akuity/errors/organization_service_update_notification_config_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_oidc_map

- **Route**: `PUT /api/v1/organizations/{id}/oidc-map`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_oidc_map(id_: str, body: AkuityOrganizationV1UpdateOidcMapRequest | AkuityOrganizationV1UpdateOidcMapRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateOidcMapErrorBody]`
- **Error**: `OrganizationServiceUpdateOidcMapErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateOidcMapRequest` | `akuity/models/akuity_organization_v1_update_oidc_map_request.py` |
| `AkuityOrganizationV1UpdateOidcMapRequestDict` | `akuity/models/akuity_organization_v1_update_oidc_map_request.py` |
| `OrganizationServiceUpdateOidcMapErrorBody` | `akuity/errors/organization_service_update_oidc_map_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_organization

- **Route**: `PUT /api/v1/organizations/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_organization(id_: str, body: AkuityOrganizationV1UpdateOrganizationRequest | AkuityOrganizationV1UpdateOrganizationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateOrganizationErrorBody]`
- **Error**: `OrganizationServiceUpdateOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateOrganizationRequest` | `akuity/models/akuity_organization_v1_update_organization_request.py` |
| `AkuityOrganizationV1UpdateOrganizationRequestDict` | `akuity/models/akuity_organization_v1_update_organization_request.py` |
| `OrganizationServiceUpdateOrganizationErrorBody` | `akuity/errors/organization_service_update_organization_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_organization_member_role

- **Route**: `PUT /api/v1/organizations/{id}/members/{member_id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_organization_member_role(id_: str, member_id: str, body: AkuityOrganizationV1UpdateOrganizationMemberRoleRequest | AkuityOrganizationV1UpdateOrganizationMemberRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `member_id`, `body`
- **Params**: `id_` — path `id` · `member_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateOrganizationMemberRoleErrorBody]`
- **Error**: `OrganizationServiceUpdateOrganizationMemberRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateOrganizationMemberRoleRequest` | `akuity/models/akuity_organization_v1_update_organization_member_role_request.py` |
| `AkuityOrganizationV1UpdateOrganizationMemberRoleRequestDict` | `akuity/models/akuity_organization_v1_update_organization_member_role_request.py` |
| `OrganizationServiceUpdateOrganizationMemberRoleErrorBody` | `akuity/errors/organization_service_update_organization_member_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_subscription

- **Route**: `PATCH /api/v1/organizations/{id}/billing/subscription`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_subscription(id_: str, body: AkuityOrganizationV1UpdateSubscriptionRequest | AkuityOrganizationV1UpdateSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateSubscriptionErrorBody]`
- **Error**: `OrganizationServiceUpdateSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateSubscriptionRequest` | `akuity/models/akuity_organization_v1_update_subscription_request.py` |
| `AkuityOrganizationV1UpdateSubscriptionRequestDict` | `akuity/models/akuity_organization_v1_update_subscription_request.py` |
| `OrganizationServiceUpdateSubscriptionErrorBody` | `akuity/errors/organization_service_update_subscription_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_team

- **Route**: `PUT /api/v1/orgs/{organization_id}/teams/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_team(organization_id: str, name: str, body: AkuityOrganizationV1UpdateTeamRequest | AkuityOrganizationV1UpdateTeamRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `name`, `body`
- **Params**: `organization_id` — path · `name` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateTeamResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateTeamResponse, OrganizationServiceUpdateTeamErrorBody]`
- **Error**: `OrganizationServiceUpdateTeamErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateTeamRequest` | `akuity/models/akuity_organization_v1_update_team_request.py` |
| `AkuityOrganizationV1UpdateTeamRequestDict` | `akuity/models/akuity_organization_v1_update_team_request.py` |
| `AkuityOrganizationV1UpdateTeamResponse` | `akuity/models/akuity_organization_v1_update_team_response.py` |
| `OrganizationServiceUpdateTeamErrorBody` | `akuity/errors/organization_service_update_team_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_team_oidc_map

- **Route**: `PUT /api/v1/organizations/{organization_id}/teams-oidc-map`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_team_oidc_map(organization_id: str, body: AkuityOrganizationV1UpdateTeamOidcMapRequest | AkuityOrganizationV1UpdateTeamOidcMapRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OrganizationServiceUpdateTeamOidcMapErrorBody]`
- **Error**: `OrganizationServiceUpdateTeamOidcMapErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateTeamOidcMapRequest` | `akuity/models/akuity_organization_v1_update_team_oidc_map_request.py` |
| `AkuityOrganizationV1UpdateTeamOidcMapRequestDict` | `akuity/models/akuity_organization_v1_update_team_oidc_map_request.py` |
| `OrganizationServiceUpdateTeamOidcMapErrorBody` | `akuity/errors/organization_service_update_team_oidc_map_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_workspace

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_workspace(organization_id: str, id_: str, body: AkuityOrganizationV1UpdateWorkspaceRequest | AkuityOrganizationV1UpdateWorkspaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateWorkspaceResponse, OrganizationServiceUpdateWorkspaceErrorBody]`
- **Error**: `OrganizationServiceUpdateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateWorkspaceRequest` | `akuity/models/akuity_organization_v1_update_workspace_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceRequestDict` | `akuity/models/akuity_organization_v1_update_workspace_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceResponse` | `akuity/models/akuity_organization_v1_update_workspace_response.py` |
| `OrganizationServiceUpdateWorkspaceErrorBody` | `akuity/errors/organization_service_update_workspace_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_workspace_custom_role

- **Route**: `PATCH /api/v1/organizations/{organization_id}/workspaces/{workspace_id}/custom-roles/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_workspace_custom_role(organization_id: str, workspace_id: str, id_: str, body: AkuityOrganizationV1UpdateWorkspaceCustomRoleRequest | AkuityOrganizationV1UpdateWorkspaceCustomRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateWorkspaceCustomRoleResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateWorkspaceCustomRoleResponse, OrganizationServiceUpdateWorkspaceCustomRoleErrorBody]`
- **Error**: `OrganizationServiceUpdateWorkspaceCustomRoleErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateWorkspaceCustomRoleRequest` | `akuity/models/akuity_organization_v1_update_workspace_custom_role_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceCustomRoleRequestDict` | `akuity/models/akuity_organization_v1_update_workspace_custom_role_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceCustomRoleResponse` | `akuity/models/akuity_organization_v1_update_workspace_custom_role_response.py` |
| `OrganizationServiceUpdateWorkspaceCustomRoleErrorBody` | `akuity/errors/organization_service_update_workspace_custom_role_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_workspace_member

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/members/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_workspace_member(organization_id: str, workspace_id: str, id_: str, body: AkuityOrganizationV1UpdateWorkspaceMemberRequest | AkuityOrganizationV1UpdateWorkspaceMemberRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateWorkspaceMemberResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateWorkspaceMemberResponse, OrganizationServiceUpdateWorkspaceMemberErrorBody]`
- **Error**: `OrganizationServiceUpdateWorkspaceMemberErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateWorkspaceMemberRequest` | `akuity/models/akuity_organization_v1_update_workspace_member_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceMemberRequestDict` | `akuity/models/akuity_organization_v1_update_workspace_member_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceMemberResponse` | `akuity/models/akuity_organization_v1_update_workspace_member_response.py` |
| `OrganizationServiceUpdateWorkspaceMemberErrorBody` | `akuity/errors/organization_service_update_workspace_member_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_update_workspace_members

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/members`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_update_workspace_members(organization_id: str, workspace_id: str, body: AkuityOrganizationV1UpdateWorkspaceMembersRequest | AkuityOrganizationV1UpdateWorkspaceMembersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1UpdateWorkspaceMembersResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1UpdateWorkspaceMembersResponse, OrganizationServiceUpdateWorkspaceMembersErrorBody]`
- **Error**: `OrganizationServiceUpdateWorkspaceMembersErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1UpdateWorkspaceMembersRequest` | `akuity/models/akuity_organization_v1_update_workspace_members_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceMembersRequestDict` | `akuity/models/akuity_organization_v1_update_workspace_members_request.py` |
| `AkuityOrganizationV1UpdateWorkspaceMembersResponse` | `akuity/models/akuity_organization_v1_update_workspace_members_response.py` |
| `OrganizationServiceUpdateWorkspaceMembersErrorBody` | `akuity/errors/organization_service_update_workspace_members_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.organization_service.organization_service_verify_organization_domains

- **Route**: `POST /api/v1/organizations/{organization_id}/domains`
- **Auth**: `basic_auth`
- **Signature**: `def organization_service_verify_organization_domains(organization_id: str, body: AkuityOrganizationV1VerifyOrganizationDomainsRequest | AkuityOrganizationV1VerifyOrganizationDomainsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityOrganizationV1VerifyOrganizationDomainsResponse`
- **Returns (raw)**: `ApiResult[AkuityOrganizationV1VerifyOrganizationDomainsResponse, OrganizationServiceVerifyOrganizationDomainsErrorBody]`
- **Error**: `OrganizationServiceVerifyOrganizationDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityOrganizationV1VerifyOrganizationDomainsRequest` | `akuity/models/akuity_organization_v1_verify_organization_domains_request.py` |
| `AkuityOrganizationV1VerifyOrganizationDomainsRequestDict` | `akuity/models/akuity_organization_v1_verify_organization_domains_request.py` |
| `AkuityOrganizationV1VerifyOrganizationDomainsResponse` | `akuity/models/akuity_organization_v1_verify_organization_domains_response.py` |
| `OrganizationServiceVerifyOrganizationDomainsErrorBody` | `akuity/errors/organization_service_verify_organization_domains_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

