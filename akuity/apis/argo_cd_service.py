from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.argo_cd_service_addon_marketplace_install1_error import (
    ArgoCdServiceAddonMarketplaceInstall1ErrorBody,
    argo_cd_service_addon_marketplace_install1_error_mapper,
)
from ..errors.argo_cd_service_addon_marketplace_install_error import (
    ArgoCdServiceAddonMarketplaceInstallErrorBody,
    argo_cd_service_addon_marketplace_install_error_mapper,
)
from ..errors.argo_cd_service_apply_instance1_error import (
    ArgoCdServiceApplyInstance1ErrorBody,
    argo_cd_service_apply_instance1_error_mapper,
)
from ..errors.argo_cd_service_apply_instance_error import (
    ArgoCdServiceApplyInstanceErrorBody,
    argo_cd_service_apply_instance_error_mapper,
)
from ..errors.argo_cd_service_clear_addon_status_source_history1_error import (
    ArgoCdServiceClearAddonStatusSourceHistory1ErrorBody,
    argo_cd_service_clear_addon_status_source_history1_error_mapper,
)
from ..errors.argo_cd_service_clear_addon_status_source_history_error import (
    ArgoCdServiceClearAddonStatusSourceHistoryErrorBody,
    argo_cd_service_clear_addon_status_source_history_error_mapper,
)
from ..errors.argo_cd_service_create_instance1_error import (
    ArgoCdServiceCreateInstance1ErrorBody,
    argo_cd_service_create_instance1_error_mapper,
)
from ..errors.argo_cd_service_create_instance_addon_repo1_error import (
    ArgoCdServiceCreateInstanceAddonRepo1ErrorBody,
    argo_cd_service_create_instance_addon_repo1_error_mapper,
)
from ..errors.argo_cd_service_create_instance_addon_repo_error import (
    ArgoCdServiceCreateInstanceAddonRepoErrorBody,
    argo_cd_service_create_instance_addon_repo_error_mapper,
)
from ..errors.argo_cd_service_create_instance_cluster1_error import (
    ArgoCdServiceCreateInstanceCluster1ErrorBody,
    argo_cd_service_create_instance_cluster1_error_mapper,
)
from ..errors.argo_cd_service_create_instance_cluster_error import (
    ArgoCdServiceCreateInstanceClusterErrorBody,
    argo_cd_service_create_instance_cluster_error_mapper,
)
from ..errors.argo_cd_service_create_instance_error import (
    ArgoCdServiceCreateInstanceErrorBody,
    argo_cd_service_create_instance_error_mapper,
)
from ..errors.argo_cd_service_create_instance_repo_error import (
    ArgoCdServiceCreateInstanceRepoErrorBody,
    argo_cd_service_create_instance_repo_error_mapper,
)
from ..errors.argo_cd_service_create_managed_secret_error import (
    ArgoCdServiceCreateManagedSecretErrorBody,
    argo_cd_service_create_managed_secret_error_mapper,
)
from ..errors.argo_cd_service_delete_addon_marketplace_install1_error import (
    ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody,
    argo_cd_service_delete_addon_marketplace_install1_error_mapper,
)
from ..errors.argo_cd_service_delete_addon_marketplace_install_error import (
    ArgoCdServiceDeleteAddonMarketplaceInstallErrorBody,
    argo_cd_service_delete_addon_marketplace_install_error_mapper,
)
from ..errors.argo_cd_service_delete_instance1_error import (
    ArgoCdServiceDeleteInstance1ErrorBody,
    argo_cd_service_delete_instance1_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_account1_error import (
    ArgoCdServiceDeleteInstanceAccount1ErrorBody,
    argo_cd_service_delete_instance_account1_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_account_error import (
    ArgoCdServiceDeleteInstanceAccountErrorBody,
    argo_cd_service_delete_instance_account_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_addon1_error import (
    ArgoCdServiceDeleteInstanceAddon1ErrorBody,
    argo_cd_service_delete_instance_addon1_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_addon2_error import (
    ArgoCdServiceDeleteInstanceAddon2ErrorBody,
    argo_cd_service_delete_instance_addon2_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_addon_error import (
    ArgoCdServiceDeleteInstanceAddonErrorBody,
    argo_cd_service_delete_instance_addon_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_addon_repo1_error import (
    ArgoCdServiceDeleteInstanceAddonRepo1ErrorBody,
    argo_cd_service_delete_instance_addon_repo1_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_addon_repo_error import (
    ArgoCdServiceDeleteInstanceAddonRepoErrorBody,
    argo_cd_service_delete_instance_addon_repo_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_cluster1_error import (
    ArgoCdServiceDeleteInstanceCluster1ErrorBody,
    argo_cd_service_delete_instance_cluster1_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_cluster_error import (
    ArgoCdServiceDeleteInstanceClusterErrorBody,
    argo_cd_service_delete_instance_cluster_error_mapper,
)
from ..errors.argo_cd_service_delete_instance_error import (
    ArgoCdServiceDeleteInstanceErrorBody,
    argo_cd_service_delete_instance_error_mapper,
)
from ..errors.argo_cd_service_delete_managed_secret_error import (
    ArgoCdServiceDeleteManagedSecretErrorBody,
    argo_cd_service_delete_managed_secret_error_mapper,
)
from ..errors.argo_cd_service_export_instance1_error import (
    ArgoCdServiceExportInstance1ErrorBody,
    argo_cd_service_export_instance1_error_mapper,
)
from ..errors.argo_cd_service_export_instance_error import (
    ArgoCdServiceExportInstanceErrorBody,
    argo_cd_service_export_instance_error_mapper,
)
from ..errors.argo_cd_service_get_ai_assistant_usage_stats_error import (
    ArgoCdServiceGetAiAssistantUsageStatsErrorBody,
    argo_cd_service_get_ai_assistant_usage_stats_error_mapper,
)
from ..errors.argo_cd_service_get_cluster_api_server_ca_data1_error import (
    ArgoCdServiceGetClusterApiServerCaData1ErrorBody,
    argo_cd_service_get_cluster_api_server_ca_data1_error_mapper,
)
from ..errors.argo_cd_service_get_cluster_api_server_ca_data_error import (
    ArgoCdServiceGetClusterApiServerCaDataErrorBody,
    argo_cd_service_get_cluster_api_server_ca_data_error_mapper,
)
from ..errors.argo_cd_service_get_instance1_error import (
    ArgoCdServiceGetInstance1ErrorBody,
    argo_cd_service_get_instance1_error_mapper,
)
from ..errors.argo_cd_service_get_instance2_error import (
    ArgoCdServiceGetInstance2ErrorBody,
    argo_cd_service_get_instance2_error_mapper,
)
from ..errors.argo_cd_service_get_instance_addon1_error import (
    ArgoCdServiceGetInstanceAddon1ErrorBody,
    argo_cd_service_get_instance_addon1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_addon2_error import (
    ArgoCdServiceGetInstanceAddon2ErrorBody,
    argo_cd_service_get_instance_addon2_error_mapper,
)
from ..errors.argo_cd_service_get_instance_addon_error import (
    ArgoCdServiceGetInstanceAddonErrorBody,
    argo_cd_service_get_instance_addon_error_mapper,
)
from ..errors.argo_cd_service_get_instance_addon_repo1_error import (
    ArgoCdServiceGetInstanceAddonRepo1ErrorBody,
    argo_cd_service_get_instance_addon_repo1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_addon_repo_error import (
    ArgoCdServiceGetInstanceAddonRepoErrorBody,
    argo_cd_service_get_instance_addon_repo_error_mapper,
)
from ..errors.argo_cd_service_get_instance_appset_secret1_error import (
    ArgoCdServiceGetInstanceAppsetSecret1ErrorBody,
    argo_cd_service_get_instance_appset_secret1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_appset_secret_error import (
    ArgoCdServiceGetInstanceAppsetSecretErrorBody,
    argo_cd_service_get_instance_appset_secret_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster1_error import (
    ArgoCdServiceGetInstanceCluster1ErrorBody,
    argo_cd_service_get_instance_cluster1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_command1_error import (
    ArgoCdServiceGetInstanceClusterCommand1ErrorBody,
    argo_cd_service_get_instance_cluster_command1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_command_error import (
    ArgoCdServiceGetInstanceClusterCommandErrorBody,
    argo_cd_service_get_instance_cluster_command_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_error import (
    ArgoCdServiceGetInstanceClusterErrorBody,
    argo_cd_service_get_instance_cluster_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_info1_error import (
    ArgoCdServiceGetInstanceClusterInfo1ErrorBody,
    argo_cd_service_get_instance_cluster_info1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_info_error import (
    ArgoCdServiceGetInstanceClusterInfoErrorBody,
    argo_cd_service_get_instance_cluster_info_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_manifests1_error import (
    ArgoCdServiceGetInstanceClusterManifests1ErrorBody,
    argo_cd_service_get_instance_cluster_manifests1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_cluster_manifests_error import (
    ArgoCdServiceGetInstanceClusterManifestsErrorBody,
    argo_cd_service_get_instance_cluster_manifests_error_mapper,
)
from ..errors.argo_cd_service_get_instance_config_management_plugins1_error import (
    ArgoCdServiceGetInstanceConfigManagementPlugins1ErrorBody,
    argo_cd_service_get_instance_config_management_plugins1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_config_management_plugins_error import (
    ArgoCdServiceGetInstanceConfigManagementPluginsErrorBody,
    argo_cd_service_get_instance_config_management_plugins_error_mapper,
)
from ..errors.argo_cd_service_get_instance_css1_error import (
    ArgoCdServiceGetInstanceCss1ErrorBody,
    argo_cd_service_get_instance_css1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_css_error import (
    ArgoCdServiceGetInstanceCssErrorBody,
    argo_cd_service_get_instance_css_error_mapper,
)
from ..errors.argo_cd_service_get_instance_error import (
    ArgoCdServiceGetInstanceErrorBody,
    argo_cd_service_get_instance_error_mapper,
)
from ..errors.argo_cd_service_get_instance_image_updater_settings1_error import (
    ArgoCdServiceGetInstanceImageUpdaterSettings1ErrorBody,
    argo_cd_service_get_instance_image_updater_settings1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_image_updater_settings_error import (
    ArgoCdServiceGetInstanceImageUpdaterSettingsErrorBody,
    argo_cd_service_get_instance_image_updater_settings_error_mapper,
)
from ..errors.argo_cd_service_get_instance_notification_catalog1_error import (
    ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody,
    argo_cd_service_get_instance_notification_catalog1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_notification_catalog_error import (
    ArgoCdServiceGetInstanceNotificationCatalogErrorBody,
    argo_cd_service_get_instance_notification_catalog_error_mapper,
)
from ..errors.argo_cd_service_get_instance_notification_settings1_error import (
    ArgoCdServiceGetInstanceNotificationSettings1ErrorBody,
    argo_cd_service_get_instance_notification_settings1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_notification_settings2_error import (
    ArgoCdServiceGetInstanceNotificationSettings2ErrorBody,
    argo_cd_service_get_instance_notification_settings2_error_mapper,
)
from ..errors.argo_cd_service_get_instance_notification_settings_error import (
    ArgoCdServiceGetInstanceNotificationSettingsErrorBody,
    argo_cd_service_get_instance_notification_settings_error_mapper,
)
from ..errors.argo_cd_service_get_instance_resource_customizations1_error import (
    ArgoCdServiceGetInstanceResourceCustomizations1ErrorBody,
    argo_cd_service_get_instance_resource_customizations1_error_mapper,
)
from ..errors.argo_cd_service_get_instance_resource_customizations_error import (
    ArgoCdServiceGetInstanceResourceCustomizationsErrorBody,
    argo_cd_service_get_instance_resource_customizations_error_mapper,
)
from ..errors.argo_cd_service_get_sync_operations_events1_error import (
    ArgoCdServiceGetSyncOperationsEvents1ErrorBody,
    argo_cd_service_get_sync_operations_events1_error_mapper,
)
from ..errors.argo_cd_service_get_sync_operations_events_error import (
    ArgoCdServiceGetSyncOperationsEventsErrorBody,
    argo_cd_service_get_sync_operations_events_error_mapper,
)
from ..errors.argo_cd_service_get_sync_operations_stats1_error import (
    ArgoCdServiceGetSyncOperationsStats1ErrorBody,
    argo_cd_service_get_sync_operations_stats1_error_mapper,
)
from ..errors.argo_cd_service_get_sync_operations_stats_error import (
    ArgoCdServiceGetSyncOperationsStatsErrorBody,
    argo_cd_service_get_sync_operations_stats_error_mapper,
)
from ..errors.argo_cd_service_list_addon_marketplace_installs1_error import (
    ArgoCdServiceListAddonMarketplaceInstalls1ErrorBody,
    argo_cd_service_list_addon_marketplace_installs1_error_mapper,
)
from ..errors.argo_cd_service_list_addon_marketplace_installs_error import (
    ArgoCdServiceListAddonMarketplaceInstallsErrorBody,
    argo_cd_service_list_addon_marketplace_installs_error_mapper,
)
from ..errors.argo_cd_service_list_instance_accounts1_error import (
    ArgoCdServiceListInstanceAccounts1ErrorBody,
    argo_cd_service_list_instance_accounts1_error_mapper,
)
from ..errors.argo_cd_service_list_instance_accounts_error import (
    ArgoCdServiceListInstanceAccountsErrorBody,
    argo_cd_service_list_instance_accounts_error_mapper,
)
from ..errors.argo_cd_service_list_instance_addon_errors1_error import (
    ArgoCdServiceListInstanceAddonErrors1ErrorBody,
    argo_cd_service_list_instance_addon_errors1_error_mapper,
)
from ..errors.argo_cd_service_list_instance_addon_errors_error import (
    ArgoCdServiceListInstanceAddonErrorsErrorBody,
    argo_cd_service_list_instance_addon_errors_error_mapper,
)
from ..errors.argo_cd_service_list_instance_addon_repos1_error import (
    ArgoCdServiceListInstanceAddonRepos1ErrorBody,
    argo_cd_service_list_instance_addon_repos1_error_mapper,
)
from ..errors.argo_cd_service_list_instance_addon_repos_error import (
    ArgoCdServiceListInstanceAddonReposErrorBody,
    argo_cd_service_list_instance_addon_repos_error_mapper,
)
from ..errors.argo_cd_service_list_instance_addons1_error import (
    ArgoCdServiceListInstanceAddons1ErrorBody,
    argo_cd_service_list_instance_addons1_error_mapper,
)
from ..errors.argo_cd_service_list_instance_addons_error import (
    ArgoCdServiceListInstanceAddonsErrorBody,
    argo_cd_service_list_instance_addons_error_mapper,
)
from ..errors.argo_cd_service_list_instance_clusters1_error import (
    ArgoCdServiceListInstanceClusters1ErrorBody,
    argo_cd_service_list_instance_clusters1_error_mapper,
)
from ..errors.argo_cd_service_list_instance_clusters_error import (
    ArgoCdServiceListInstanceClustersErrorBody,
    argo_cd_service_list_instance_clusters_error_mapper,
)
from ..errors.argo_cd_service_list_instance_managed_secrets_error import (
    ArgoCdServiceListInstanceManagedSecretsErrorBody,
    argo_cd_service_list_instance_managed_secrets_error_mapper,
)
from ..errors.argo_cd_service_list_instance_repos_error import (
    ArgoCdServiceListInstanceReposErrorBody,
    argo_cd_service_list_instance_repos_error_mapper,
)
from ..errors.argo_cd_service_list_instance_versions_error import (
    ArgoCdServiceListInstanceVersionsErrorBody,
    argo_cd_service_list_instance_versions_error_mapper,
)
from ..errors.argo_cd_service_list_instances1_error import (
    ArgoCdServiceListInstances1ErrorBody,
    argo_cd_service_list_instances1_error_mapper,
)
from ..errors.argo_cd_service_list_instances2_error import (
    ArgoCdServiceListInstances2ErrorBody,
    argo_cd_service_list_instances2_error_mapper,
)
from ..errors.argo_cd_service_list_instances_error import (
    ArgoCdServiceListInstancesErrorBody,
    argo_cd_service_list_instances_error_mapper,
)
from ..errors.argo_cd_service_patch_instance1_error import (
    ArgoCdServicePatchInstance1ErrorBody,
    argo_cd_service_patch_instance1_error_mapper,
)
from ..errors.argo_cd_service_patch_instance2_error import (
    ArgoCdServicePatchInstance2ErrorBody,
    argo_cd_service_patch_instance2_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_addon1_error import (
    ArgoCdServicePatchInstanceAddon1ErrorBody,
    argo_cd_service_patch_instance_addon1_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_addon_error import (
    ArgoCdServicePatchInstanceAddonErrorBody,
    argo_cd_service_patch_instance_addon_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_appset_secret1_error import (
    ArgoCdServicePatchInstanceAppsetSecret1ErrorBody,
    argo_cd_service_patch_instance_appset_secret1_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_appset_secret_error import (
    ArgoCdServicePatchInstanceAppsetSecretErrorBody,
    argo_cd_service_patch_instance_appset_secret_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_error import (
    ArgoCdServicePatchInstanceErrorBody,
    argo_cd_service_patch_instance_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_image_updater_secret1_error import (
    ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody,
    argo_cd_service_patch_instance_image_updater_secret1_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_image_updater_secret_error import (
    ArgoCdServicePatchInstanceImageUpdaterSecretErrorBody,
    argo_cd_service_patch_instance_image_updater_secret_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_notification_secret1_error import (
    ArgoCdServicePatchInstanceNotificationSecret1ErrorBody,
    argo_cd_service_patch_instance_notification_secret1_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_notification_secret_error import (
    ArgoCdServicePatchInstanceNotificationSecretErrorBody,
    argo_cd_service_patch_instance_notification_secret_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_secret1_error import (
    ArgoCdServicePatchInstanceSecret1ErrorBody,
    argo_cd_service_patch_instance_secret1_error_mapper,
)
from ..errors.argo_cd_service_patch_instance_secret_error import (
    ArgoCdServicePatchInstanceSecretErrorBody,
    argo_cd_service_patch_instance_secret_error_mapper,
)
from ..errors.argo_cd_service_patch_managed_secret_error import (
    ArgoCdServicePatchManagedSecretErrorBody,
    argo_cd_service_patch_managed_secret_error_mapper,
)
from ..errors.argo_cd_service_refresh_instance_addon1_error import (
    ArgoCdServiceRefreshInstanceAddon1ErrorBody,
    argo_cd_service_refresh_instance_addon1_error_mapper,
)
from ..errors.argo_cd_service_refresh_instance_addon_error import (
    ArgoCdServiceRefreshInstanceAddonErrorBody,
    argo_cd_service_refresh_instance_addon_error_mapper,
)
from ..errors.argo_cd_service_refresh_instance_addon_repo1_error import (
    ArgoCdServiceRefreshInstanceAddonRepo1ErrorBody,
    argo_cd_service_refresh_instance_addon_repo1_error_mapper,
)
from ..errors.argo_cd_service_refresh_instance_addon_repo_error import (
    ArgoCdServiceRefreshInstanceAddonRepoErrorBody,
    argo_cd_service_refresh_instance_addon_repo_error_mapper,
)
from ..errors.argo_cd_service_regenerate_instance_account_password1_error import (
    ArgoCdServiceRegenerateInstanceAccountPassword1ErrorBody,
    argo_cd_service_regenerate_instance_account_password1_error_mapper,
)
from ..errors.argo_cd_service_regenerate_instance_account_password_error import (
    ArgoCdServiceRegenerateInstanceAccountPasswordErrorBody,
    argo_cd_service_regenerate_instance_account_password_error_mapper,
)
from ..errors.argo_cd_service_regenerate_manifests1_error import (
    ArgoCdServiceRegenerateManifests1ErrorBody,
    argo_cd_service_regenerate_manifests1_error_mapper,
)
from ..errors.argo_cd_service_regenerate_manifests_error import (
    ArgoCdServiceRegenerateManifestsErrorBody,
    argo_cd_service_regenerate_manifests_error_mapper,
)
from ..errors.argo_cd_service_rotate_instance_cluster_credentials1_error import (
    ArgoCdServiceRotateInstanceClusterCredentials1ErrorBody,
    argo_cd_service_rotate_instance_cluster_credentials1_error_mapper,
)
from ..errors.argo_cd_service_rotate_instance_cluster_credentials_error import (
    ArgoCdServiceRotateInstanceClusterCredentialsErrorBody,
    argo_cd_service_rotate_instance_cluster_credentials_error_mapper,
)
from ..errors.argo_cd_service_set_cluster_maintenance_mode1_error import (
    ArgoCdServiceSetClusterMaintenanceMode1ErrorBody,
    argo_cd_service_set_cluster_maintenance_mode1_error_mapper,
)
from ..errors.argo_cd_service_set_cluster_maintenance_mode_error import (
    ArgoCdServiceSetClusterMaintenanceModeErrorBody,
    argo_cd_service_set_cluster_maintenance_mode_error_mapper,
)
from ..errors.argo_cd_service_update_addon_marketplace_install1_error import (
    ArgoCdServiceUpdateAddonMarketplaceInstall1ErrorBody,
    argo_cd_service_update_addon_marketplace_install1_error_mapper,
)
from ..errors.argo_cd_service_update_addon_marketplace_install_error import (
    ArgoCdServiceUpdateAddonMarketplaceInstallErrorBody,
    argo_cd_service_update_addon_marketplace_install_error_mapper,
)
from ..errors.argo_cd_service_update_instance1_error import (
    ArgoCdServiceUpdateInstance1ErrorBody,
    argo_cd_service_update_instance1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_account_password1_error import (
    ArgoCdServiceUpdateInstanceAccountPassword1ErrorBody,
    argo_cd_service_update_instance_account_password1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_account_password_error import (
    ArgoCdServiceUpdateInstanceAccountPasswordErrorBody,
    argo_cd_service_update_instance_account_password_error_mapper,
)
from ..errors.argo_cd_service_update_instance_addon1_error import (
    ArgoCdServiceUpdateInstanceAddon1ErrorBody,
    argo_cd_service_update_instance_addon1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_addon_error import (
    ArgoCdServiceUpdateInstanceAddonErrorBody,
    argo_cd_service_update_instance_addon_error_mapper,
)
from ..errors.argo_cd_service_update_instance_cluster1_error import (
    ArgoCdServiceUpdateInstanceCluster1ErrorBody,
    argo_cd_service_update_instance_cluster1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_cluster_error import (
    ArgoCdServiceUpdateInstanceClusterErrorBody,
    argo_cd_service_update_instance_cluster_error_mapper,
)
from ..errors.argo_cd_service_update_instance_cluster_support_access1_error import (
    ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody,
    argo_cd_service_update_instance_cluster_support_access1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_cluster_support_access_error import (
    ArgoCdServiceUpdateInstanceClusterSupportAccessErrorBody,
    argo_cd_service_update_instance_cluster_support_access_error_mapper,
)
from ..errors.argo_cd_service_update_instance_clusters1_error import (
    ArgoCdServiceUpdateInstanceClusters1ErrorBody,
    argo_cd_service_update_instance_clusters1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_clusters_agent_version1_error import (
    ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody,
    argo_cd_service_update_instance_clusters_agent_version1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_clusters_agent_version_error import (
    ArgoCdServiceUpdateInstanceClustersAgentVersionErrorBody,
    argo_cd_service_update_instance_clusters_agent_version_error_mapper,
)
from ..errors.argo_cd_service_update_instance_clusters_error import (
    ArgoCdServiceUpdateInstanceClustersErrorBody,
    argo_cd_service_update_instance_clusters_error_mapper,
)
from ..errors.argo_cd_service_update_instance_config_management_plugins1_error import (
    ArgoCdServiceUpdateInstanceConfigManagementPlugins1ErrorBody,
    argo_cd_service_update_instance_config_management_plugins1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_config_management_plugins_error import (
    ArgoCdServiceUpdateInstanceConfigManagementPluginsErrorBody,
    argo_cd_service_update_instance_config_management_plugins_error_mapper,
)
from ..errors.argo_cd_service_update_instance_css1_error import (
    ArgoCdServiceUpdateInstanceCss1ErrorBody,
    argo_cd_service_update_instance_css1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_css_error import (
    ArgoCdServiceUpdateInstanceCssErrorBody,
    argo_cd_service_update_instance_css_error_mapper,
)
from ..errors.argo_cd_service_update_instance_error import (
    ArgoCdServiceUpdateInstanceErrorBody,
    argo_cd_service_update_instance_error_mapper,
)
from ..errors.argo_cd_service_update_instance_image_updater_config1_error import (
    ArgoCdServiceUpdateInstanceImageUpdaterConfig1ErrorBody,
    argo_cd_service_update_instance_image_updater_config1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_image_updater_config_error import (
    ArgoCdServiceUpdateInstanceImageUpdaterConfigErrorBody,
    argo_cd_service_update_instance_image_updater_config_error_mapper,
)
from ..errors.argo_cd_service_update_instance_image_updater_ssh_config1_error import (
    ArgoCdServiceUpdateInstanceImageUpdaterSshConfig1ErrorBody,
    argo_cd_service_update_instance_image_updater_ssh_config1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_image_updater_ssh_config_error import (
    ArgoCdServiceUpdateInstanceImageUpdaterSshConfigErrorBody,
    argo_cd_service_update_instance_image_updater_ssh_config_error_mapper,
)
from ..errors.argo_cd_service_update_instance_notification_config1_error import (
    ArgoCdServiceUpdateInstanceNotificationConfig1ErrorBody,
    argo_cd_service_update_instance_notification_config1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_notification_config_error import (
    ArgoCdServiceUpdateInstanceNotificationConfigErrorBody,
    argo_cd_service_update_instance_notification_config_error_mapper,
)
from ..errors.argo_cd_service_update_instance_resource_customizations1_error import (
    ArgoCdServiceUpdateInstanceResourceCustomizations1ErrorBody,
    argo_cd_service_update_instance_resource_customizations1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_resource_customizations_error import (
    ArgoCdServiceUpdateInstanceResourceCustomizationsErrorBody,
    argo_cd_service_update_instance_resource_customizations_error_mapper,
)
from ..errors.argo_cd_service_update_instance_workspace1_error import (
    ArgoCdServiceUpdateInstanceWorkspace1ErrorBody,
    argo_cd_service_update_instance_workspace1_error_mapper,
)
from ..errors.argo_cd_service_update_instance_workspace_error import (
    ArgoCdServiceUpdateInstanceWorkspaceErrorBody,
    argo_cd_service_update_instance_workspace_error_mapper,
)
from ..errors.argo_cd_service_update_managed_secret_error import (
    ArgoCdServiceUpdateManagedSecretErrorBody,
    argo_cd_service_update_managed_secret_error_mapper,
)
from ..errors.argo_cd_service_upsert_instance_account1_error import (
    ArgoCdServiceUpsertInstanceAccount1ErrorBody,
    argo_cd_service_upsert_instance_account1_error_mapper,
)
from ..errors.argo_cd_service_upsert_instance_account_error import (
    ArgoCdServiceUpsertInstanceAccountErrorBody,
    argo_cd_service_upsert_instance_account_error_mapper,
)
from ..errors.argo_cd_service_watch_addon_marketplace_installs1_error import (
    ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody,
    argo_cd_service_watch_addon_marketplace_installs1_error_mapper,
)
from ..errors.argo_cd_service_watch_addon_marketplace_installs_error import (
    ArgoCdServiceWatchAddonMarketplaceInstallsErrorBody,
    argo_cd_service_watch_addon_marketplace_installs_error_mapper,
)
from ..errors.argo_cd_service_watch_instance_addon_repos1_error import (
    ArgoCdServiceWatchInstanceAddonRepos1ErrorBody,
    argo_cd_service_watch_instance_addon_repos1_error_mapper,
)
from ..errors.argo_cd_service_watch_instance_addon_repos_error import (
    ArgoCdServiceWatchInstanceAddonReposErrorBody,
    argo_cd_service_watch_instance_addon_repos_error_mapper,
)
from ..errors.argo_cd_service_watch_instance_addons1_error import (
    ArgoCdServiceWatchInstanceAddons1ErrorBody,
    argo_cd_service_watch_instance_addons1_error_mapper,
)
from ..errors.argo_cd_service_watch_instance_addons_error import (
    ArgoCdServiceWatchInstanceAddonsErrorBody,
    argo_cd_service_watch_instance_addons_error_mapper,
)
from ..errors.argo_cd_service_watch_instance_clusters1_error import (
    ArgoCdServiceWatchInstanceClusters1ErrorBody,
    argo_cd_service_watch_instance_clusters1_error_mapper,
)
from ..errors.argo_cd_service_watch_instance_clusters_error import (
    ArgoCdServiceWatchInstanceClustersErrorBody,
    argo_cd_service_watch_instance_clusters_error_mapper,
)
from ..errors.argo_cd_service_watch_instances1_error import (
    ArgoCdServiceWatchInstances1ErrorBody,
    argo_cd_service_watch_instances1_error_mapper,
)
from ..errors.argo_cd_service_watch_instances_error import (
    ArgoCdServiceWatchInstancesErrorBody,
    argo_cd_service_watch_instances_error_mapper,
)
from ..models.akuity_argocd_v1_addon_marketplace_install_request import (
    AkuityArgocdV1AddonMarketplaceInstallRequest,
    AkuityArgocdV1AddonMarketplaceInstallRequestDict,
)
from ..models.akuity_argocd_v1_addon_marketplace_install_response import AkuityArgocdV1AddonMarketplaceInstallResponse
from ..models.akuity_argocd_v1_apply_instance_request import (
    AkuityArgocdV1ApplyInstanceRequest,
    AkuityArgocdV1ApplyInstanceRequestDict,
)
from ..models.akuity_argocd_v1_clear_addon_status_source_history_request import (
    AkuityArgocdV1ClearAddonStatusSourceHistoryRequest,
    AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict,
)
from ..models.akuity_argocd_v1_clear_addon_status_source_history_response import (
    AkuityArgocdV1ClearAddonStatusSourceHistoryResponse,
)
from ..models.akuity_argocd_v1_create_instance_addon_repo_request import (
    AkuityArgocdV1CreateInstanceAddonRepoRequest,
    AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
)
from ..models.akuity_argocd_v1_create_instance_addon_repo_response import AkuityArgocdV1CreateInstanceAddonRepoResponse
from ..models.akuity_argocd_v1_create_instance_cluster_request import (
    AkuityArgocdV1CreateInstanceClusterRequest,
    AkuityArgocdV1CreateInstanceClusterRequestDict,
)
from ..models.akuity_argocd_v1_create_instance_cluster_response import AkuityArgocdV1CreateInstanceClusterResponse
from ..models.akuity_argocd_v1_create_instance_repo_request import (
    AkuityArgocdV1CreateInstanceRepoRequest,
    AkuityArgocdV1CreateInstanceRepoRequestDict,
)
from ..models.akuity_argocd_v1_create_instance_repo_response import AkuityArgocdV1CreateInstanceRepoResponse
from ..models.akuity_argocd_v1_create_instance_request import (
    AkuityArgocdV1CreateInstanceRequest,
    AkuityArgocdV1CreateInstanceRequestDict,
)
from ..models.akuity_argocd_v1_create_instance_response import AkuityArgocdV1CreateInstanceResponse
from ..models.akuity_argocd_v1_create_managed_secret_request import (
    AkuityArgocdV1CreateManagedSecretRequest,
    AkuityArgocdV1CreateManagedSecretRequestDict,
)
from ..models.akuity_argocd_v1_export_instance_response import AkuityArgocdV1ExportInstanceResponse
from ..models.akuity_argocd_v1_get_ai_assistant_usage_stats_request import (
    AkuityArgocdV1GetAiAssistantUsageStatsRequest,
    AkuityArgocdV1GetAiAssistantUsageStatsRequestDict,
)
from ..models.akuity_argocd_v1_get_ai_assistant_usage_stats_response import (
    AkuityArgocdV1GetAiAssistantUsageStatsResponse,
)
from ..models.akuity_argocd_v1_get_cluster_api_server_ca_data_response import (
    AkuityArgocdV1GetClusterApiServerCaDataResponse,
)
from ..models.akuity_argocd_v1_get_instance_addon_repo_response import AkuityArgocdV1GetInstanceAddonRepoResponse
from ..models.akuity_argocd_v1_get_instance_addon_response import AkuityArgocdV1GetInstanceAddonResponse
from ..models.akuity_argocd_v1_get_instance_appset_secret_response import AkuityArgocdV1GetInstanceAppsetSecretResponse
from ..models.akuity_argocd_v1_get_instance_cluster_command_response import (
    AkuityArgocdV1GetInstanceClusterCommandResponse,
)
from ..models.akuity_argocd_v1_get_instance_cluster_info_response import AkuityArgocdV1GetInstanceClusterInfoResponse
from ..models.akuity_argocd_v1_get_instance_cluster_response import AkuityArgocdV1GetInstanceClusterResponse
from ..models.akuity_argocd_v1_get_instance_config_management_plugins_response import (
    AkuityArgocdV1GetInstanceConfigManagementPluginsResponse,
)
from ..models.akuity_argocd_v1_get_instance_css_response import AkuityArgocdV1GetInstanceCssResponse
from ..models.akuity_argocd_v1_get_instance_image_updater_settings_response import (
    AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse,
)
from ..models.akuity_argocd_v1_get_instance_notification_catalog_response import (
    AkuityArgocdV1GetInstanceNotificationCatalogResponse,
)
from ..models.akuity_argocd_v1_get_instance_notification_settings_response import (
    AkuityArgocdV1GetInstanceNotificationSettingsResponse,
)
from ..models.akuity_argocd_v1_get_instance_resource_customizations_response import (
    AkuityArgocdV1GetInstanceResourceCustomizationsResponse,
)
from ..models.akuity_argocd_v1_get_instance_response import AkuityArgocdV1GetInstanceResponse
from ..models.akuity_argocd_v1_get_sync_operations_events_request import (
    AkuityArgocdV1GetSyncOperationsEventsRequest,
    AkuityArgocdV1GetSyncOperationsEventsRequestDict,
)
from ..models.akuity_argocd_v1_get_sync_operations_events_response import AkuityArgocdV1GetSyncOperationsEventsResponse
from ..models.akuity_argocd_v1_get_sync_operations_stats_request import (
    AkuityArgocdV1GetSyncOperationsStatsRequest,
    AkuityArgocdV1GetSyncOperationsStatsRequestDict,
)
from ..models.akuity_argocd_v1_get_sync_operations_stats_response import AkuityArgocdV1GetSyncOperationsStatsResponse
from ..models.akuity_argocd_v1_list_addon_marketplace_installs_request import (
    AkuityArgocdV1ListAddonMarketplaceInstallsRequest,
    AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
)
from ..models.akuity_argocd_v1_list_addon_marketplace_installs_response import (
    AkuityArgocdV1ListAddonMarketplaceInstallsResponse,
)
from ..models.akuity_argocd_v1_list_instance_accounts_response import AkuityArgocdV1ListInstanceAccountsResponse
from ..models.akuity_argocd_v1_list_instance_addon_errors_response import AkuityArgocdV1ListInstanceAddonErrorsResponse
from ..models.akuity_argocd_v1_list_instance_addon_repos_response import AkuityArgocdV1ListInstanceAddonReposResponse
from ..models.akuity_argocd_v1_list_instance_addons_response import AkuityArgocdV1ListInstanceAddonsResponse
from ..models.akuity_argocd_v1_list_instance_clusters_response import AkuityArgocdV1ListInstanceClustersResponse
from ..models.akuity_argocd_v1_list_instance_managed_secrets_response import (
    AkuityArgocdV1ListInstanceManagedSecretsResponse,
)
from ..models.akuity_argocd_v1_list_instance_repos_response import AkuityArgocdV1ListInstanceReposResponse
from ..models.akuity_argocd_v1_list_instance_versions_response import AkuityArgocdV1ListInstanceVersionsResponse
from ..models.akuity_argocd_v1_list_instances_response import AkuityArgocdV1ListInstancesResponse
from ..models.akuity_argocd_v1_patch_instance_addon_response import AkuityArgocdV1PatchInstanceAddonResponse
from ..models.akuity_argocd_v1_patch_instance_appset_secret_request import (
    AkuityArgocdV1PatchInstanceAppsetSecretRequest,
    AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
)
from ..models.akuity_argocd_v1_patch_instance_image_updater_secret_request import (
    AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest,
    AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict,
)
from ..models.akuity_argocd_v1_patch_instance_notification_secret_request import (
    AkuityArgocdV1PatchInstanceNotificationSecretRequest,
    AkuityArgocdV1PatchInstanceNotificationSecretRequestDict,
)
from ..models.akuity_argocd_v1_patch_instance_response import AkuityArgocdV1PatchInstanceResponse
from ..models.akuity_argocd_v1_patch_instance_secret_request import (
    AkuityArgocdV1PatchInstanceSecretRequest,
    AkuityArgocdV1PatchInstanceSecretRequestDict,
)
from ..models.akuity_argocd_v1_patch_managed_secret_request import (
    AkuityArgocdV1PatchManagedSecretRequest,
    AkuityArgocdV1PatchManagedSecretRequestDict,
)
from ..models.akuity_argocd_v1_refresh_instance_addon_repo_request import (
    AkuityArgocdV1RefreshInstanceAddonRepoRequest,
    AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
)
from ..models.akuity_argocd_v1_refresh_instance_addon_repo_response import (
    AkuityArgocdV1RefreshInstanceAddonRepoResponse,
)
from ..models.akuity_argocd_v1_refresh_instance_addon_request import (
    AkuityArgocdV1RefreshInstanceAddonRequest,
    AkuityArgocdV1RefreshInstanceAddonRequestDict,
)
from ..models.akuity_argocd_v1_refresh_instance_addon_response import AkuityArgocdV1RefreshInstanceAddonResponse
from ..models.akuity_argocd_v1_regenerate_instance_account_password_request import (
    AkuityArgocdV1RegenerateInstanceAccountPasswordRequest,
    AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict,
)
from ..models.akuity_argocd_v1_regenerate_instance_account_password_response import (
    AkuityArgocdV1RegenerateInstanceAccountPasswordResponse,
)
from ..models.akuity_argocd_v1_regenerate_manifests_request import (
    AkuityArgocdV1RegenerateManifestsRequest,
    AkuityArgocdV1RegenerateManifestsRequestDict,
)
from ..models.akuity_argocd_v1_regenerate_manifests_response import AkuityArgocdV1RegenerateManifestsResponse
from ..models.akuity_argocd_v1_rotate_instance_cluster_credentials_request import (
    AkuityArgocdV1RotateInstanceClusterCredentialsRequest,
    AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict,
)
from ..models.akuity_argocd_v1_rotate_instance_cluster_credentials_response import (
    AkuityArgocdV1RotateInstanceClusterCredentialsResponse,
)
from ..models.akuity_argocd_v1_set_cluster_maintenance_mode_request import (
    AkuityArgocdV1SetClusterMaintenanceModeRequest,
    AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
)
from ..models.akuity_argocd_v1_update_addon_marketplace_install_request import (
    AkuityArgocdV1UpdateAddonMarketplaceInstallRequest,
    AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict,
)
from ..models.akuity_argocd_v1_update_addon_marketplace_install_response import (
    AkuityArgocdV1UpdateAddonMarketplaceInstallResponse,
)
from ..models.akuity_argocd_v1_update_instance_account_password_request import (
    AkuityArgocdV1UpdateInstanceAccountPasswordRequest,
    AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_addon_request import (
    AkuityArgocdV1UpdateInstanceAddonRequest,
    AkuityArgocdV1UpdateInstanceAddonRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_addon_response import AkuityArgocdV1UpdateInstanceAddonResponse
from ..models.akuity_argocd_v1_update_instance_cluster_request import (
    AkuityArgocdV1UpdateInstanceClusterRequest,
    AkuityArgocdV1UpdateInstanceClusterRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_cluster_response import AkuityArgocdV1UpdateInstanceClusterResponse
from ..models.akuity_argocd_v1_update_instance_cluster_support_access_request import (
    AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest,
    AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_clusters_agent_version_request import (
    AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest,
    AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_clusters_request import (
    AkuityArgocdV1UpdateInstanceClustersRequest,
    AkuityArgocdV1UpdateInstanceClustersRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_clusters_response import AkuityArgocdV1UpdateInstanceClustersResponse
from ..models.akuity_argocd_v1_update_instance_config_management_plugins_request import (
    AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest,
    AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_css_request import (
    AkuityArgocdV1UpdateInstanceCssRequest,
    AkuityArgocdV1UpdateInstanceCssRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_css_response import AkuityArgocdV1UpdateInstanceCssResponse
from ..models.akuity_argocd_v1_update_instance_image_updater_config_request import (
    AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest,
    AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_image_updater_ssh_config_request import (
    AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest,
    AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_notification_config_request import (
    AkuityArgocdV1UpdateInstanceNotificationConfigRequest,
    AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_request import (
    AkuityArgocdV1UpdateInstanceRequest,
    AkuityArgocdV1UpdateInstanceRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_resource_customizations_request import (
    AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest,
    AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict,
)
from ..models.akuity_argocd_v1_update_instance_response import AkuityArgocdV1UpdateInstanceResponse
from ..models.akuity_argocd_v1_update_instance_workspace_request import (
    AkuityArgocdV1UpdateInstanceWorkspaceRequest,
    AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
)
from ..models.akuity_argocd_v1_update_managed_secret_request import (
    AkuityArgocdV1UpdateManagedSecretRequest,
    AkuityArgocdV1UpdateManagedSecretRequestDict,
)
from ..models.akuity_argocd_v1_upsert_instance_account_request import (
    AkuityArgocdV1UpsertInstanceAccountRequest,
    AkuityArgocdV1UpsertInstanceAccountRequestDict,
)
from ..models.akuity_argocd_v1_upsert_instance_account_response import AkuityArgocdV1UpsertInstanceAccountResponse
from ..models.akuity_argocd_v1_watch_addon_marketplace_installs_response import (
    AkuityArgocdV1WatchAddonMarketplaceInstallsResponse,
)
from ..models.akuity_argocd_v1_watch_instance_addon_repos_response import AkuityArgocdV1WatchInstanceAddonReposResponse
from ..models.akuity_argocd_v1_watch_instance_addons_response import AkuityArgocdV1WatchInstanceAddonsResponse
from ..models.akuity_argocd_v1_watch_instance_clusters_response import AkuityArgocdV1WatchInstanceClustersResponse
from ..models.akuity_argocd_v1_watch_instances_response import AkuityArgocdV1WatchInstancesResponse
from ..models.enums.akuity_argocd_v1_cluster_command_for import AkuityArgocdV1ClusterCommandForOrStr
from ..models.enums.akuity_types_id_v1_type import AkuityTypesIdV1TypeOrStr
from ..server.server import Server


class ArgoCdService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ArgoCdServiceWithRawResponse(client, server, auth)

    def argo_cd_service_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1AddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_addon_marketplace_install(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1AddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_addon_marketplace_install_1(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_apply_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_apply_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_apply_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_apply_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_clear_addon_status_source_history(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ClearAddonStatusSourceHistoryResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_clear_addon_status_source_history(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_clear_addon_status_source_history_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ClearAddonStatusSourceHistoryResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_clear_addon_status_source_history_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance(
        self,
        organization_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance(
                organization_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance_addon_repo(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance_addon_repo_1(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceClusterResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance_cluster(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceClusterResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance_cluster_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance_repo(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_instance_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_create_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_create_managed_secret(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_delete_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_addon_marketplace_install(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_delete_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_addon_marketplace_install_1(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_account(
                organization_id, instance_id, name, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_account_1(
                organization_id, workspace_id, instance_id, name, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_addon(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    def argo_cd_service_delete_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_addon_repo(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_addon_repo_1(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_addon_1(
                organization_id,
                instance_name,
                id_,
                workspace_id=workspace_id,
                instance_id=instance_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_delete_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_addon_2(
                organization_id,
                instance_id,
                id_,
                workspace_id=workspace_id,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    def argo_cd_service_delete_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_cluster(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_cluster_1(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_delete_instance_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_instance_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_delete_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_delete_managed_secret(
                organization_id, workspace_id, instance_id, name, request_options=request_options
            ),
        )

    def argo_cd_service_export_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ExportInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_export_instance(
                organization_id, id_, id_type=id_type, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_export_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ExportInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_export_instance_1(
                organization_id, workspace_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    def argo_cd_service_get_ai_assistant_usage_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetAiAssistantUsageStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_ai_assistant_usage_stats(
                organization_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_get_cluster_api_server_ca_data(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetClusterApiServerCaDataResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_cluster_api_server_ca_data(
                organization_id,
                instance_id=instance_id,
                cluster_name=cluster_name,
                server=server,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_cluster_api_server_ca_data_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetClusterApiServerCaDataResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_cluster_api_server_ca_data_1(
                organization_id,
                workspace_id,
                instance_id=instance_id,
                cluster_name=cluster_name,
                server=server,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance(
                organization_id, id_, id_type=id_type, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_addon(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonRepoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_addon_repo(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonRepoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_addon_repo_1(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_addon_1(
                organization_id,
                instance_name,
                id_,
                workspace_id=workspace_id,
                instance_id=instance_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_addon_2(
                organization_id,
                instance_id,
                id_,
                workspace_id=workspace_id,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAppsetSecretResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_appset_secret(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_appset_secret_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceAppsetSecretResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_appset_secret_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_css(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceCssResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_css(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_css_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceCssResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_css_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster(
                organization_id,
                instance_id,
                id_,
                id_type=id_type,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_cluster_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_command(
                organization_id,
                instance_id,
                id_,
                location_origin=location_origin,
                offline=offline,
                type_=type_,
                skip_namespace=skip_namespace,
                command_for=command_for,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_cluster_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_command_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                location_origin=location_origin,
                offline=offline,
                type_=type_,
                skip_namespace=skip_namespace,
                command_for=command_for,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_cluster_info(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterInfoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_info(
                organization_id,
                instance_id,
                id_,
                id_type=id_type,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_cluster_info_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterInfoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_info_1(
                organization_id, workspace_id, instance_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_cluster_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_manifests(
                organization_id,
                instance_id,
                id_,
                offline_installation=offline_installation,
                skip_namespace=skip_namespace,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_cluster_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_manifests_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                offline_installation=offline_installation,
                skip_namespace=skip_namespace,
                request_options=request_options,
            ),
        )

    def argo_cd_service_get_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_cluster_1(
                organization_id, workspace_id, instance_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceConfigManagementPluginsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_config_management_plugins(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_config_management_plugins_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceConfigManagementPluginsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_config_management_plugins_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_image_updater_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_image_updater_settings(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_image_updater_settings_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_image_updater_settings_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_notification_catalog(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationCatalogResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_notification_catalog(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_notification_catalog_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceNotificationCatalogResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_notification_catalog_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_notification_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_notification_settings(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_notification_settings_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceNotificationSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_notification_settings_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_notification_settings_2(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_notification_settings_2(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResourceCustomizationsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_resource_customizations(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_resource_customizations_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1GetInstanceResourceCustomizationsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_resource_customizations_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_1(
                organization_id, workspace_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    def argo_cd_service_get_instance_2(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_instance_2(
                organization_id, id_, id_type=id_type, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_get_sync_operations_events(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_sync_operations_events(
                organization_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_get_sync_operations_events_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_sync_operations_events_1(
                organization_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_get_sync_operations_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_sync_operations_stats(
                organization_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_get_sync_operations_stats_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_get_sync_operations_stats_1(
                organization_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_list_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListAddonMarketplaceInstallsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_addon_marketplace_installs(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_list_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListAddonMarketplaceInstallsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_addon_marketplace_installs_1(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_accounts(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAccountsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_accounts(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_accounts_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAccountsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_accounts_1(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_addon_errors(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonErrorsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_addon_errors(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    def argo_cd_service_list_instance_addon_errors_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonErrorsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_addon_errors_1(
                organization_id,
                instance_id,
                id_,
                workspace_id=workspace_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    def argo_cd_service_list_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_addon_repos(
                organization_id, workspace_id, instance_id, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_addon_repos_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    def argo_cd_service_list_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_addons(
                organization_id, workspace_id, instance_id, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_addons_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    def argo_cd_service_list_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_clusters(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_clusters_1(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_managed_secrets(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceManagedSecretsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_managed_secrets(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instance_repos(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instance_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1ListInstanceVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.argo_cd_service_list_instance_versions(request_options=request_options))

    def argo_cd_service_list_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instances(
                organization_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1ListInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instances_1(
                organization_id, workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_list_instances_2(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_list_instances_2(
                organization_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceAddonResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_addon(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceAddonResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_addon_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_appset_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_appset_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_appset_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_image_updater_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_image_updater_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_image_updater_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_image_updater_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_notification_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_notification_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_notification_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_notification_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_instance_2(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_instance_2(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_patch_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_patch_managed_secret(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_refresh_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_refresh_instance_addon(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_refresh_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_refresh_instance_addon_repo(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_refresh_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_refresh_instance_addon_repo_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_refresh_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_refresh_instance_addon_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_regenerate_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateInstanceAccountPasswordResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_regenerate_instance_account_password(
                organization_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_regenerate_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateInstanceAccountPasswordResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_regenerate_instance_account_password_1(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_regenerate_manifests(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_regenerate_manifests_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_rotate_instance_cluster_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RotateInstanceClusterCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_rotate_instance_cluster_credentials(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_rotate_instance_cluster_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RotateInstanceClusterCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_rotate_instance_cluster_credentials_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_set_cluster_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_set_cluster_maintenance_mode(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_set_cluster_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_set_cluster_maintenance_mode_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateAddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_addon_marketplace_install(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateAddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_addon_marketplace_install_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_account_password(
                organization_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_account_password_1(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceAddonResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_addon(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceAddonResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_addon_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_css(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceCssResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_css(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_css_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceCssResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_css_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClusterResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_cluster(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_cluster_support_access(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_cluster_support_access(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_cluster_support_access_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_cluster_support_access_1(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClusterResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_cluster_1(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_clusters(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClustersResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_clusters(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_clusters_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_clusters_agent_version(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_clusters_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_clusters_agent_version_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClustersResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_clusters_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_config_management_plugins(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_config_management_plugins_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_config_management_plugins_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_image_updater_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_image_updater_config(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_image_updater_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_image_updater_config_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_image_updater_ssh_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_image_updater_ssh_config(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_image_updater_ssh_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_image_updater_ssh_config_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_notification_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_notification_config(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_notification_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_notification_config_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_resource_customizations(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_resource_customizations_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_resource_customizations_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_workspace(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_workspace_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def argo_cd_service_update_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_update_managed_secret(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_upsert_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpsertInstanceAccountResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_upsert_instance_account(
                organization_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_upsert_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpsertInstanceAccountResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_upsert_instance_account_1(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    def argo_cd_service_watch_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchAddonMarketplaceInstallsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_addon_marketplace_installs(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    def argo_cd_service_watch_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchAddonMarketplaceInstallsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_addon_marketplace_installs_1(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_watch_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_repo_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instance_addon_repos(
                organization_id, workspace_id, instance_id, addon_repo_id=addon_repo_id, request_options=request_options
            ),
        )

    def argo_cd_service_watch_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_repo_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instance_addon_repos_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                addon_repo_id=addon_repo_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_watch_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instance_addons(
                organization_id, workspace_id, instance_id, addon_id=addon_id, request_options=request_options
            ),
        )

    def argo_cd_service_watch_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instance_addons_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                addon_id=addon_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_watch_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instance_clusters(
                organization_id,
                instance_id,
                cluster_id=cluster_id,
                min_cluster_name=min_cluster_name,
                max_cluster_name=max_cluster_name,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def argo_cd_service_watch_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instance_clusters_1(
                organization_id,
                workspace_id,
                instance_id,
                cluster_id=cluster_id,
                min_cluster_name=min_cluster_name,
                max_cluster_name=max_cluster_name,
                request_options=request_options,
            ),
        )

    def argo_cd_service_watch_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instances(
                organization_id, instance_id=instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def argo_cd_service_watch_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.argo_cd_service_watch_instances_1(
                organization_id, workspace_id, instance_id=instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ArgoCdServiceWithRawResponse:
        return self._with_raw_response


class AsyncArgoCdService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncArgoCdServiceWithRawResponse(client, server, auth)

    async def argo_cd_service_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1AddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_addon_marketplace_install(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1AddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_addon_marketplace_install_1(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_apply_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_apply_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_apply_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_apply_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_clear_addon_status_source_history(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ClearAddonStatusSourceHistoryResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_clear_addon_status_source_history(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_clear_addon_status_source_history_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ClearAddonStatusSourceHistoryResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_clear_addon_status_source_history_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance(
        self,
        organization_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance(
                organization_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance_addon_repo(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance_addon_repo_1(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceClusterResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance_cluster(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceClusterResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance_cluster_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance_repo(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1CreateInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_instance_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_create_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_create_managed_secret(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_addon_marketplace_install(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_addon_marketplace_install_1(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_account(
                organization_id, instance_id, name, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_account_1(
                organization_id, workspace_id, instance_id, name, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_addon(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_delete_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_addon_repo(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_addon_repo_1(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_addon_1(
                organization_id,
                instance_name,
                id_,
                workspace_id=workspace_id,
                instance_id=instance_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_delete_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_addon_2(
                organization_id,
                instance_id,
                id_,
                workspace_id=workspace_id,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_delete_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_cluster(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_cluster_1(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_instance_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_delete_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_delete_managed_secret(
                organization_id, workspace_id, instance_id, name, request_options=request_options
            ),
        )

    async def argo_cd_service_export_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ExportInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_export_instance(
                organization_id, id_, id_type=id_type, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_export_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ExportInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_export_instance_1(
                organization_id, workspace_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    async def argo_cd_service_get_ai_assistant_usage_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetAiAssistantUsageStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_ai_assistant_usage_stats(
                organization_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_get_cluster_api_server_ca_data(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetClusterApiServerCaDataResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_cluster_api_server_ca_data(
                organization_id,
                instance_id=instance_id,
                cluster_name=cluster_name,
                server=server,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_cluster_api_server_ca_data_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetClusterApiServerCaDataResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_cluster_api_server_ca_data_1(
                organization_id,
                workspace_id,
                instance_id=instance_id,
                cluster_name=cluster_name,
                server=server,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance(
                organization_id, id_, id_type=id_type, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_addon(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonRepoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_addon_repo(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonRepoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_addon_repo_1(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_addon_1(
                organization_id,
                instance_name,
                id_,
                workspace_id=workspace_id,
                instance_id=instance_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAddonResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_addon_2(
                organization_id,
                instance_id,
                id_,
                workspace_id=workspace_id,
                instance_name=instance_name,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAppsetSecretResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_appset_secret(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_appset_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceAppsetSecretResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_appset_secret_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_css(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceCssResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_css(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_css_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceCssResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_css_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster(
                organization_id,
                instance_id,
                id_,
                id_type=id_type,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_cluster_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_command(
                organization_id,
                instance_id,
                id_,
                location_origin=location_origin,
                offline=offline,
                type_=type_,
                skip_namespace=skip_namespace,
                command_for=command_for,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_cluster_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_command_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                location_origin=location_origin,
                offline=offline,
                type_=type_,
                skip_namespace=skip_namespace,
                command_for=command_for,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_cluster_info(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterInfoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_info(
                organization_id,
                instance_id,
                id_,
                id_type=id_type,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_cluster_info_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterInfoResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_info_1(
                organization_id, workspace_id, instance_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_cluster_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_manifests(
                organization_id,
                instance_id,
                id_,
                offline_installation=offline_installation,
                skip_namespace=skip_namespace,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_cluster_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_manifests_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                offline_installation=offline_installation,
                skip_namespace=skip_namespace,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_get_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceClusterResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_cluster_1(
                organization_id, workspace_id, instance_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceConfigManagementPluginsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_config_management_plugins(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_config_management_plugins_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceConfigManagementPluginsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_config_management_plugins_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_image_updater_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_image_updater_settings(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_image_updater_settings_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_image_updater_settings_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_notification_catalog(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationCatalogResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_notification_catalog(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_notification_catalog_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationCatalogResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_notification_catalog_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_notification_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_notification_settings(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_notification_settings_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_notification_settings_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_notification_settings_2(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceNotificationSettingsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_notification_settings_2(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResourceCustomizationsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_resource_customizations(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_resource_customizations_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResourceCustomizationsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_resource_customizations_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_1(
                organization_id, workspace_id, id_, id_type=id_type, request_options=request_options
            ),
        )

    async def argo_cd_service_get_instance_2(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_instance_2(
                organization_id, id_, id_type=id_type, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_get_sync_operations_events(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_sync_operations_events(
                organization_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_get_sync_operations_events_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_sync_operations_events_1(
                organization_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_get_sync_operations_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_sync_operations_stats(
                organization_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_get_sync_operations_stats_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1GetSyncOperationsStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_get_sync_operations_stats_1(
                organization_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_list_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListAddonMarketplaceInstallsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_addon_marketplace_installs(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_list_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListAddonMarketplaceInstallsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_addon_marketplace_installs_1(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_accounts(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAccountsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_accounts(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_accounts_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAccountsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_accounts_1(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_addon_errors(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonErrorsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_addon_errors(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_list_instance_addon_errors_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonErrorsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_addon_errors_1(
                organization_id,
                instance_id,
                id_,
                workspace_id=workspace_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_list_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_addon_repos(
                organization_id, workspace_id, instance_id, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_addon_repos_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_list_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_addons(
                organization_id, workspace_id, instance_id, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_addons_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_list_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_clusters(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_clusters_1(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_managed_secrets(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceManagedSecretsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_managed_secrets(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstanceReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_repos(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instance_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1ListInstanceVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instance_versions(request_options=request_options)
        )

    async def argo_cd_service_list_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instances(
                organization_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityArgocdV1ListInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instances_1(
                organization_id, workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_list_instances_2(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1ListInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_list_instances_2(
                organization_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceAddonResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_addon(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceAddonResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_addon_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_appset_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_appset_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_appset_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_image_updater_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_image_updater_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_image_updater_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_image_updater_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_notification_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_notification_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_notification_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_notification_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_secret(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_secret_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_instance_2(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1PatchInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_instance_2(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_patch_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_patch_managed_secret(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_refresh_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_refresh_instance_addon(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_refresh_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_refresh_instance_addon_repo(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_refresh_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonRepoResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_refresh_instance_addon_repo_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_refresh_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RefreshInstanceAddonResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_refresh_instance_addon_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_regenerate_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateInstanceAccountPasswordResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_regenerate_instance_account_password(
                organization_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_regenerate_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateInstanceAccountPasswordResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_regenerate_instance_account_password_1(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_regenerate_manifests(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_regenerate_manifests_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_rotate_instance_cluster_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RotateInstanceClusterCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_rotate_instance_cluster_credentials(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_rotate_instance_cluster_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1RotateInstanceClusterCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_rotate_instance_cluster_credentials_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_set_cluster_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_set_cluster_maintenance_mode(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_set_cluster_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_set_cluster_maintenance_mode_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateAddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_addon_marketplace_install(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateAddonMarketplaceInstallResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_addon_marketplace_install_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_account_password(
                organization_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_account_password_1(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceAddonResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_addon(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceAddonResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_addon_1(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_css(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceCssResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_css(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_css_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceCssResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_css_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClusterResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_cluster(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_cluster_support_access(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_cluster_support_access(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_cluster_support_access_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_cluster_support_access_1(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClusterResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_cluster_1(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_clusters(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClustersResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_clusters(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_clusters_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_clusters_agent_version(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_clusters_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_clusters_agent_version_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceClustersResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_clusters_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_config_management_plugins(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_config_management_plugins_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_config_management_plugins_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_image_updater_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_image_updater_config(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_image_updater_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_image_updater_config_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_image_updater_ssh_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_image_updater_ssh_config(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_image_updater_ssh_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_image_updater_ssh_config_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_notification_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_notification_config(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_notification_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_notification_config_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_resource_customizations(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_resource_customizations_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_resource_customizations_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_workspace(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_workspace_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpdateInstanceResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def argo_cd_service_update_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_update_managed_secret(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_upsert_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpsertInstanceAccountResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_upsert_instance_account(
                organization_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_upsert_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1UpsertInstanceAccountResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_upsert_instance_account_1(
                organization_id, workspace_id, instance_id, name, body, request_options=request_options
            ),
        )

    async def argo_cd_service_watch_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchAddonMarketplaceInstallsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_addon_marketplace_installs(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    async def argo_cd_service_watch_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchAddonMarketplaceInstallsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_addon_marketplace_installs_1(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_watch_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_repo_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instance_addon_repos(
                organization_id, workspace_id, instance_id, addon_repo_id=addon_repo_id, request_options=request_options
            ),
        )

    async def argo_cd_service_watch_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_repo_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonReposResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instance_addon_repos_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                addon_repo_id=addon_repo_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_watch_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instance_addons(
                organization_id, workspace_id, instance_id, addon_id=addon_id, request_options=request_options
            ),
        )

    async def argo_cd_service_watch_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceAddonsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instance_addons_1(
                organization_id,
                instance_id,
                workspace_id=workspace_id,
                addon_id=addon_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_watch_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instance_clusters(
                organization_id,
                instance_id,
                cluster_id=cluster_id,
                min_cluster_name=min_cluster_name,
                max_cluster_name=max_cluster_name,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_watch_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstanceClustersResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instance_clusters_1(
                organization_id,
                workspace_id,
                instance_id,
                cluster_id=cluster_id,
                min_cluster_name=min_cluster_name,
                max_cluster_name=max_cluster_name,
                request_options=request_options,
            ),
        )

    async def argo_cd_service_watch_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instances(
                organization_id, instance_id=instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def argo_cd_service_watch_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityArgocdV1WatchInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.argo_cd_service_watch_instances_1(
                organization_id, workspace_id, instance_id=instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncArgoCdServiceWithRawResponse:
        return self._with_raw_response


class ArgoCdServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def argo_cd_service_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1AddonMarketplaceInstallResponse, ArgoCdServiceAddonMarketplaceInstallErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1AddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_addon_marketplace_install_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1AddonMarketplaceInstallResponse, ArgoCdServiceAddonMarketplaceInstall1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1AddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_addon_marketplace_install1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_apply_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceApplyInstanceErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/apply"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_apply_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_apply_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceApplyInstance1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/apply"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_apply_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_clear_addon_status_source_history(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ClearAddonStatusSourceHistoryResponse, ArgoCdServiceClearAddonStatusSourceHistoryErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}/clear-operation-history",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ClearAddonStatusSourceHistoryRequest
                    | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ClearAddonStatusSourceHistoryResponse],
            error_mapper=argo_cd_service_clear_addon_status_source_history_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_clear_addon_status_source_history_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ClearAddonStatusSourceHistoryResponse, ArgoCdServiceClearAddonStatusSourceHistory1ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}/clear-operation-history",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ClearAddonStatusSourceHistoryRequest
                    | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ClearAddonStatusSourceHistoryResponse],
            error_mapper=argo_cd_service_clear_addon_status_source_history1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance(
        self,
        organization_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceResponse, ArgoCdServiceCreateInstanceErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceResponse],
            error_mapper=argo_cd_service_create_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceAddonRepoResponse, ArgoCdServiceCreateInstanceAddonRepoErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_create_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceAddonRepoResponse, ArgoCdServiceCreateInstanceAddonRepo1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_create_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceClusterResponse, ArgoCdServiceCreateInstanceClusterErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceClusterResponse],
            error_mapper=argo_cd_service_create_instance_cluster_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceClusterResponse, ArgoCdServiceCreateInstanceCluster1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceClusterResponse],
            error_mapper=argo_cd_service_create_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceRepoResponse, ArgoCdServiceCreateInstanceRepoErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceRepoResponse],
            error_mapper=argo_cd_service_create_instance_repo_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceResponse, ArgoCdServiceCreateInstance1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1CreateInstanceResponse],
            error_mapper=argo_cd_service_create_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_create_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceCreateManagedSecretErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_create_managed_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteAddonMarketplaceInstallErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_addon_marketplace_install_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_addon_marketplace_install1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAccountErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_account_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAccount1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_account1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("instanceName", instance_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonRepoErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonRepo1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddon1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_name}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_name", instance_name),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id), param[str | None]("instanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddon2ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[str | None]("instanceName", instance_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon2_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceClusterErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_cluster_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceCluster1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_instance_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstance1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_delete_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteManagedSecretErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_managed_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_export_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ExportInstanceResponse, ArgoCdServiceExportInstanceErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/export"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ExportInstanceResponse],
            error_mapper=argo_cd_service_export_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_export_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ExportInstanceResponse, ArgoCdServiceExportInstance1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/export"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ExportInstanceResponse],
            error_mapper=argo_cd_service_export_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_ai_assistant_usage_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetAiAssistantUsageStatsResponse, ArgoCdServiceGetAiAssistantUsageStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/ai-assistant-usage-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetAiAssistantUsageStatsResponse],
            error_mapper=argo_cd_service_get_ai_assistant_usage_stats_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_cluster_api_server_ca_data(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetClusterApiServerCaDataResponse, ArgoCdServiceGetClusterApiServerCaDataErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/utils/cluster-ca-data"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[
                param[str | None]("instanceId", instance_id),
                param[str | None]("clusterName", cluster_name),
                param[str | None]("server", server),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetClusterApiServerCaDataResponse],
            error_mapper=argo_cd_service_get_cluster_api_server_ca_data_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_cluster_api_server_ca_data_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetClusterApiServerCaDataResponse, ArgoCdServiceGetClusterApiServerCaData1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/utils/cluster-ca-data"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            query_params=[
                param[str | None]("instanceId", instance_id),
                param[str | None]("clusterName", cluster_name),
                param[str | None]("server", server),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetClusterApiServerCaDataResponse],
            error_mapper=argo_cd_service_get_cluster_api_server_ca_data1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstanceErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceResponse],
            error_mapper=argo_cd_service_get_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddonErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("instanceName", instance_name)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAddonResponse],
            error_mapper=argo_cd_service_get_instance_addon_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonRepoResponse, ArgoCdServiceGetInstanceAddonRepoErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_get_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonRepoResponse, ArgoCdServiceGetInstanceAddonRepo1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_get_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddon1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_name}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_name", instance_name),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id), param[str | None]("instanceId", instance_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAddonResponse],
            error_mapper=argo_cd_service_get_instance_addon1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddon2ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[str | None]("instanceName", instance_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAddonResponse],
            error_mapper=argo_cd_service_get_instance_addon2_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAppsetSecretResponse, ArgoCdServiceGetInstanceAppsetSecretErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/appset/secret"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAppsetSecretResponse],
            error_mapper=argo_cd_service_get_instance_appset_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_appset_secret_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityArgocdV1GetInstanceAppsetSecretResponse, ArgoCdServiceGetInstanceAppsetSecret1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/appset/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceAppsetSecretResponse],
            error_mapper=argo_cd_service_get_instance_appset_secret1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_css(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceCssResponse, ArgoCdServiceGetInstanceCssErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/css"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceCssResponse],
            error_mapper=argo_cd_service_get_instance_css_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_css_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityArgocdV1GetInstanceCssResponse, ArgoCdServiceGetInstanceCss1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/css"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceCssResponse],
            error_mapper=argo_cd_service_get_instance_css1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterResponse, ArgoCdServiceGetInstanceClusterErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceClusterResponse],
            error_mapper=argo_cd_service_get_instance_cluster_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterCommandResponse, ArgoCdServiceGetInstanceClusterCommandErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/command"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[bool | None]("offline", offline),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
                param[AkuityArgocdV1ClusterCommandForOrStr | None]("commandFor", command_for),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceClusterCommandResponse],
            error_mapper=argo_cd_service_get_instance_cluster_command_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterCommandResponse, ArgoCdServiceGetInstanceClusterCommand1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/command",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[bool | None]("offline", offline),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
                param[AkuityArgocdV1ClusterCommandForOrStr | None]("commandFor", command_for),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceClusterCommandResponse],
            error_mapper=argo_cd_service_get_instance_cluster_command1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_info(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterInfoResponse, ArgoCdServiceGetInstanceClusterInfoErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/info"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceClusterInfoResponse],
            error_mapper=argo_cd_service_get_instance_cluster_info_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_info_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterInfoResponse, ArgoCdServiceGetInstanceClusterInfo1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/info",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceClusterInfoResponse],
            error_mapper=argo_cd_service_get_instance_cluster_info1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ArgoCdServiceGetInstanceClusterManifestsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/manifests"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[bool | None]("offlineInstallation", offline_installation),
                param[bool | None]("skipNamespace", skip_namespace),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[str],
            error_mapper=argo_cd_service_get_instance_cluster_manifests_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ArgoCdServiceGetInstanceClusterManifests1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[bool | None]("offlineInstallation", offline_installation),
                param[bool | None]("skipNamespace", skip_namespace),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[str],
            error_mapper=argo_cd_service_get_instance_cluster_manifests1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterResponse, ArgoCdServiceGetInstanceCluster1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceClusterResponse],
            error_mapper=argo_cd_service_get_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceConfigManagementPluginsResponse,
        ArgoCdServiceGetInstanceConfigManagementPluginsErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/config-management-plugins"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceConfigManagementPluginsResponse],
            error_mapper=argo_cd_service_get_instance_config_management_plugins_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_config_management_plugins_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceConfigManagementPluginsResponse,
        ArgoCdServiceGetInstanceConfigManagementPlugins1ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/config-management-plugins",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceConfigManagementPluginsResponse],
            error_mapper=argo_cd_service_get_instance_config_management_plugins1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_image_updater_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse, ArgoCdServiceGetInstanceImageUpdaterSettingsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse],
            error_mapper=argo_cd_service_get_instance_image_updater_settings_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_image_updater_settings_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse, ArgoCdServiceGetInstanceImageUpdaterSettings1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse],
            error_mapper=argo_cd_service_get_instance_image_updater_settings1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_notification_catalog(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationCatalogResponse, ArgoCdServiceGetInstanceNotificationCatalogErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications/catalog"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceNotificationCatalogResponse],
            error_mapper=argo_cd_service_get_instance_notification_catalog_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_notification_catalog_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationCatalogResponse, ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications/catalog"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceNotificationCatalogResponse],
            error_mapper=argo_cd_service_get_instance_notification_catalog1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_notification_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettingsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceNotificationSettingsResponse],
            error_mapper=argo_cd_service_get_instance_notification_settings_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_notification_settings_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettings1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceNotificationSettingsResponse],
            error_mapper=argo_cd_service_get_instance_notification_settings1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_notification_settings_2(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettings2ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}/notifications"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceNotificationSettingsResponse],
            error_mapper=argo_cd_service_get_instance_notification_settings2_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceResourceCustomizationsResponse, ArgoCdServiceGetInstanceResourceCustomizationsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceResourceCustomizationsResponse],
            error_mapper=argo_cd_service_get_instance_resource_customizations_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_resource_customizations_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceResourceCustomizationsResponse,
        ArgoCdServiceGetInstanceResourceCustomizations1ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceResourceCustomizationsResponse],
            error_mapper=argo_cd_service_get_instance_resource_customizations1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstance1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceResponse],
            error_mapper=argo_cd_service_get_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_instance_2(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstance2ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetInstanceResponse],
            error_mapper=argo_cd_service_get_instance2_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_sync_operations_events(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsEventsResponse, ArgoCdServiceGetSyncOperationsEventsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/sync-operations-events"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetSyncOperationsEventsResponse],
            error_mapper=argo_cd_service_get_sync_operations_events_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_sync_operations_events_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsEventsResponse, ArgoCdServiceGetSyncOperationsEvents1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/sync-operations-events",
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetSyncOperationsEventsResponse],
            error_mapper=argo_cd_service_get_sync_operations_events1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_sync_operations_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsStatsResponse, ArgoCdServiceGetSyncOperationsStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/sync-operations-stats"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetSyncOperationsStatsResponse],
            error_mapper=argo_cd_service_get_sync_operations_stats_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_get_sync_operations_stats_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsStatsResponse, ArgoCdServiceGetSyncOperationsStats1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/sync-operations-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1GetSyncOperationsStatsResponse],
            error_mapper=argo_cd_service_get_sync_operations_stats1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ListAddonMarketplaceInstallsResponse, ArgoCdServiceListAddonMarketplaceInstallsErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/list-addon-marketplace-installs",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ListAddonMarketplaceInstallsRequest
                    | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_list_addon_marketplace_installs_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ListAddonMarketplaceInstallsResponse, ArgoCdServiceListAddonMarketplaceInstalls1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/list-addon-marketplace-installs",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ListAddonMarketplaceInstallsRequest
                    | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_list_addon_marketplace_installs1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_accounts(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAccountsResponse, ArgoCdServiceListInstanceAccountsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAccountsResponse],
            error_mapper=argo_cd_service_list_instance_accounts_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_accounts_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAccountsResponse, ArgoCdServiceListInstanceAccounts1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAccountsResponse],
            error_mapper=argo_cd_service_list_instance_accounts1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_addon_errors(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonErrorsResponse, ArgoCdServiceListInstanceAddonErrorsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-errors/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAddonErrorsResponse],
            error_mapper=argo_cd_service_list_instance_addon_errors_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_addon_errors_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonErrorsResponse, ArgoCdServiceListInstanceAddonErrors1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-errors/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAddonErrorsResponse],
            error_mapper=argo_cd_service_list_instance_addon_errors1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonReposResponse, ArgoCdServiceListInstanceAddonReposErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAddonReposResponse],
            error_mapper=argo_cd_service_list_instance_addon_repos_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonReposResponse, ArgoCdServiceListInstanceAddonRepos1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAddonReposResponse],
            error_mapper=argo_cd_service_list_instance_addon_repos1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonsResponse, ArgoCdServiceListInstanceAddonsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAddonsResponse],
            error_mapper=argo_cd_service_list_instance_addons_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonsResponse, ArgoCdServiceListInstanceAddons1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceAddonsResponse],
            error_mapper=argo_cd_service_list_instance_addons1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceClustersResponse, ArgoCdServiceListInstanceClustersErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceClustersResponse],
            error_mapper=argo_cd_service_list_instance_clusters_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceClustersResponse, ArgoCdServiceListInstanceClusters1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceClustersResponse],
            error_mapper=argo_cd_service_list_instance_clusters1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_managed_secrets(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceManagedSecretsResponse, ArgoCdServiceListInstanceManagedSecretsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceManagedSecretsResponse],
            error_mapper=argo_cd_service_list_instance_managed_secrets_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceReposResponse, ArgoCdServiceListInstanceReposErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceReposResponse],
            error_mapper=argo_cd_service_list_instance_repos_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instance_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityArgocdV1ListInstanceVersionsResponse, ArgoCdServiceListInstanceVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/argocd/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstanceVersionsResponse],
            error_mapper=argo_cd_service_list_instance_versions_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstancesResponse],
            error_mapper=argo_cd_service_list_instances_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstancesResponse],
            error_mapper=argo_cd_service_list_instances1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_list_instances_2(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstances2ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1ListInstancesResponse],
            error_mapper=argo_cd_service_list_instances2_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstanceErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1PatchInstanceResponse],
            error_mapper=argo_cd_service_patch_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceAddonResponse, ArgoCdServicePatchInstanceAddonErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1PatchInstanceAddonResponse],
            error_mapper=argo_cd_service_patch_instance_addon_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceAddonResponse, ArgoCdServicePatchInstanceAddon1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1PatchInstanceAddonResponse],
            error_mapper=argo_cd_service_patch_instance_addon1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceAppsetSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/appset/secret"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_appset_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_appset_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceAppsetSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/appset/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_appset_secret1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_image_updater_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceImageUpdaterSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/secret"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
                    | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_image_updater_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_image_updater_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
                    | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_image_updater_secret1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_notification_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceNotificationSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications/secret"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceNotificationSecretRequest
                    | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_notification_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_notification_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceNotificationSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceNotificationSecretRequest
                    | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_notification_secret1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/secret"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_secret1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstance1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1PatchInstanceResponse],
            error_mapper=argo_cd_service_patch_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_instance_2(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstance2ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1PatchInstanceResponse],
            error_mapper=argo_cd_service_patch_instance2_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_patch_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchManagedSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_managed_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_refresh_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonResponse, ArgoCdServiceRefreshInstanceAddonErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RefreshInstanceAddonResponse],
            error_mapper=argo_cd_service_refresh_instance_addon_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_refresh_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonRepoResponse, ArgoCdServiceRefreshInstanceAddonRepoErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RefreshInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_refresh_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_refresh_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonRepoResponse, ArgoCdServiceRefreshInstanceAddonRepo1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RefreshInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_refresh_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_refresh_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonResponse, ArgoCdServiceRefreshInstanceAddon1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RefreshInstanceAddonResponse],
            error_mapper=argo_cd_service_refresh_instance_addon1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_regenerate_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RegenerateInstanceAccountPasswordResponse, ArgoCdServiceRegenerateInstanceAccountPasswordErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}/regenerate-password"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
                    | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RegenerateInstanceAccountPasswordResponse],
            error_mapper=argo_cd_service_regenerate_instance_account_password_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_regenerate_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RegenerateInstanceAccountPasswordResponse,
        ArgoCdServiceRegenerateInstanceAccountPassword1ErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}/regenerate-password",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
                    | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RegenerateInstanceAccountPasswordResponse],
            error_mapper=argo_cd_service_regenerate_instance_account_password1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RegenerateManifestsResponse, ArgoCdServiceRegenerateManifestsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/regenerate-manifests"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RegenerateManifestsResponse],
            error_mapper=argo_cd_service_regenerate_manifests_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RegenerateManifestsResponse, ArgoCdServiceRegenerateManifests1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/regenerate-manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RegenerateManifestsResponse],
            error_mapper=argo_cd_service_regenerate_manifests1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_rotate_instance_cluster_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RotateInstanceClusterCredentialsResponse, ArgoCdServiceRotateInstanceClusterCredentialsErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/rotate-credentials"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RotateInstanceClusterCredentialsRequest
                    | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RotateInstanceClusterCredentialsResponse],
            error_mapper=argo_cd_service_rotate_instance_cluster_credentials_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_rotate_instance_cluster_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RotateInstanceClusterCredentialsResponse, ArgoCdServiceRotateInstanceClusterCredentials1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/rotate-credentials",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RotateInstanceClusterCredentialsRequest
                    | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1RotateInstanceClusterCredentialsResponse],
            error_mapper=argo_cd_service_rotate_instance_cluster_credentials1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_set_cluster_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceSetClusterMaintenanceModeErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/set-maintenance-mode"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_set_cluster_maintenance_mode_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_set_cluster_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceSetClusterMaintenanceMode1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/set-maintenance-mode",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_set_cluster_maintenance_mode1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1UpdateAddonMarketplaceInstallResponse, ArgoCdServiceUpdateAddonMarketplaceInstallErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateAddonMarketplaceInstallRequest
                    | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateAddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_update_addon_marketplace_install_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1UpdateAddonMarketplaceInstallResponse, ArgoCdServiceUpdateAddonMarketplaceInstall1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateAddonMarketplaceInstallRequest
                    | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateAddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_update_addon_marketplace_install1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceResponse, ArgoCdServiceUpdateInstanceErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceResponse],
            error_mapper=argo_cd_service_update_instance_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceAccountPasswordErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}/password"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceAccountPasswordRequest
                    | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_account_password_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceAccountPassword1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}/password",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceAccountPasswordRequest
                    | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_account_password1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceAddonResponse, ArgoCdServiceUpdateInstanceAddonErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceAddonResponse],
            error_mapper=argo_cd_service_update_instance_addon_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceAddonResponse, ArgoCdServiceUpdateInstanceAddon1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceAddonResponse],
            error_mapper=argo_cd_service_update_instance_addon1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_css(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceCssResponse, ArgoCdServiceUpdateInstanceCssErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/css"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceCssResponse],
            error_mapper=argo_cd_service_update_instance_css_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_css_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceCssResponse, ArgoCdServiceUpdateInstanceCss1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/css"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceCssResponse],
            error_mapper=argo_cd_service_update_instance_css1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClusterResponse, ArgoCdServiceUpdateInstanceClusterErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceClusterResponse],
            error_mapper=argo_cd_service_update_instance_cluster_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_cluster_support_access(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClusterSupportAccessErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/support-access"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
                    | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_cluster_support_access_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_cluster_support_access_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/support-access",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
                    | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_cluster_support_access1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClusterResponse, ArgoCdServiceUpdateInstanceCluster1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceClusterResponse],
            error_mapper=argo_cd_service_update_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_clusters(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClustersResponse, ArgoCdServiceUpdateInstanceClustersErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/clusters"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceClustersResponse],
            error_mapper=argo_cd_service_update_instance_clusters_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_clusters_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClustersAgentVersionErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/agent-version"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
                    | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_clusters_agent_version_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_clusters_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/agent-version",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
                    | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_clusters_agent_version1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClustersResponse, ArgoCdServiceUpdateInstanceClusters1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/clusters"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceClustersResponse],
            error_mapper=argo_cd_service_update_instance_clusters1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceConfigManagementPluginsErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/config-management-plugins"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
                    | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_config_management_plugins_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_config_management_plugins_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceConfigManagementPlugins1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/config-management-plugins",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
                    | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_config_management_plugins1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_image_updater_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/config"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_config_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_image_updater_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterConfig1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/config"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_config1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_image_updater_ssh_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterSshConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/ssh-config"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_ssh_config_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_image_updater_ssh_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterSshConfig1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/ssh-config",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_ssh_config1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_notification_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceNotificationConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceNotificationConfigRequest
                    | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_notification_config_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_notification_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceNotificationConfig1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceNotificationConfigRequest
                    | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_notification_config1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceResourceCustomizationsErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
                    | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_resource_customizations_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_resource_customizations_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceResourceCustomizations1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
                    | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_resource_customizations1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceWorkspaceErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/transfer"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_workspace_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceWorkspace1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/transfer"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_workspace1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceResponse, ArgoCdServiceUpdateInstance1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpdateInstanceResponse],
            error_mapper=argo_cd_service_update_instance1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_update_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateManagedSecretErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_managed_secret_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_upsert_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpsertInstanceAccountResponse, ArgoCdServiceUpsertInstanceAccountErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpsertInstanceAccountResponse],
            error_mapper=argo_cd_service_upsert_instance_account_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_upsert_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpsertInstanceAccountResponse, ArgoCdServiceUpsertInstanceAccount1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1UpsertInstanceAccountResponse],
            error_mapper=argo_cd_service_upsert_instance_account1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1WatchAddonMarketplaceInstallsResponse, ArgoCdServiceWatchAddonMarketplaceInstallsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_watch_addon_marketplace_installs_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1WatchAddonMarketplaceInstallsResponse, ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_watch_addon_marketplace_installs1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_repo_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonReposResponse, ArgoCdServiceWatchInstanceAddonReposErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[str | None]("addonRepoId", addon_repo_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstanceAddonReposResponse],
            error_mapper=argo_cd_service_watch_instance_addon_repos_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_repo_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonReposResponse, ArgoCdServiceWatchInstanceAddonRepos1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[str | None]("addonRepoId", addon_repo_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstanceAddonReposResponse],
            error_mapper=argo_cd_service_watch_instance_addon_repos1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonsResponse, ArgoCdServiceWatchInstanceAddonsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[str | None]("addonId", addon_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstanceAddonsResponse],
            error_mapper=argo_cd_service_watch_instance_addons_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonsResponse, ArgoCdServiceWatchInstanceAddons1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addons",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id), param[str | None]("addonId", addon_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstanceAddonsResponse],
            error_mapper=argo_cd_service_watch_instance_addons1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceClustersResponse, ArgoCdServiceWatchInstanceClustersErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/argocd/instances/{instance_id}/clusters"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("clusterId", cluster_id),
                param[str | None]("minClusterName", min_cluster_name),
                param[str | None]("maxClusterName", max_cluster_name),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstanceClustersResponse],
            error_mapper=argo_cd_service_watch_instance_clusters_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceClustersResponse, ArgoCdServiceWatchInstanceClusters1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[
                param[str | None]("clusterId", cluster_id),
                param[str | None]("minClusterName", min_cluster_name),
                param[str | None]("maxClusterName", max_cluster_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstanceClustersResponse],
            error_mapper=argo_cd_service_watch_instance_clusters1_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstancesResponse, ArgoCdServiceWatchInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/stream/orgs/{organization_id}/argocd/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("instanceId", instance_id), param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstancesResponse],
            error_mapper=argo_cd_service_watch_instances_error_mapper,
            request_options=request_options,
        )

    def argo_cd_service_watch_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstancesResponse, ArgoCdServiceWatchInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            query_params=[param[str | None]("instanceId", instance_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityArgocdV1WatchInstancesResponse],
            error_mapper=argo_cd_service_watch_instances1_error_mapper,
            request_options=request_options,
        )


class AsyncArgoCdServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def argo_cd_service_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1AddonMarketplaceInstallResponse, ArgoCdServiceAddonMarketplaceInstallErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1AddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_addon_marketplace_install_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1AddonMarketplaceInstallResponse, ArgoCdServiceAddonMarketplaceInstall1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1AddonMarketplaceInstallRequest | AkuityArgocdV1AddonMarketplaceInstallRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1AddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_addon_marketplace_install1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_apply_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceApplyInstanceErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/apply"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_apply_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_apply_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceApplyInstance1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/apply"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1ApplyInstanceRequest | AkuityArgocdV1ApplyInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_apply_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_clear_addon_status_source_history(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ClearAddonStatusSourceHistoryResponse, ArgoCdServiceClearAddonStatusSourceHistoryErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}/clear-operation-history",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ClearAddonStatusSourceHistoryRequest
                    | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ClearAddonStatusSourceHistoryResponse],
            error_mapper=argo_cd_service_clear_addon_status_source_history_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_clear_addon_status_source_history_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1ClearAddonStatusSourceHistoryRequest | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ClearAddonStatusSourceHistoryResponse, ArgoCdServiceClearAddonStatusSourceHistory1ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}/clear-operation-history",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ClearAddonStatusSourceHistoryRequest
                    | AkuityArgocdV1ClearAddonStatusSourceHistoryRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ClearAddonStatusSourceHistoryResponse],
            error_mapper=argo_cd_service_clear_addon_status_source_history1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance(
        self,
        organization_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceResponse, ArgoCdServiceCreateInstanceErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceResponse],
            error_mapper=argo_cd_service_create_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceAddonRepoResponse, ArgoCdServiceCreateInstanceAddonRepoErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_create_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceAddonRepoResponse, ArgoCdServiceCreateInstanceAddonRepo1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1CreateInstanceAddonRepoRequest | AkuityArgocdV1CreateInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_create_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceClusterResponse, ArgoCdServiceCreateInstanceClusterErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceClusterResponse],
            error_mapper=argo_cd_service_create_instance_cluster_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceClusterResponse, ArgoCdServiceCreateInstanceCluster1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceClusterRequest | AkuityArgocdV1CreateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceClusterResponse],
            error_mapper=argo_cd_service_create_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceRepoResponse, ArgoCdServiceCreateInstanceRepoErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceRepoRequest | AkuityArgocdV1CreateInstanceRepoRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceRepoResponse],
            error_mapper=argo_cd_service_create_instance_repo_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1CreateInstanceResponse, ArgoCdServiceCreateInstance1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateInstanceRequest | AkuityArgocdV1CreateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1CreateInstanceResponse],
            error_mapper=argo_cd_service_create_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_create_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceCreateManagedSecretErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1CreateManagedSecretRequest | AkuityArgocdV1CreateManagedSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_create_managed_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteAddonMarketplaceInstallErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_addon_marketplace_install_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteAddonMarketplaceInstall1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_addon_marketplace_install1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAccountErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_account_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAccount1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_account1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("instanceName", instance_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonRepoErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddonRepo1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddon1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_name}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_name", instance_name),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id), param[str | None]("instanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceAddon2ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[str | None]("instanceName", instance_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_addon2_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceClusterErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_cluster_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstanceCluster1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteInstance1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_delete_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceDeleteManagedSecretErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_delete_managed_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_export_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ExportInstanceResponse, ArgoCdServiceExportInstanceErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/export"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ExportInstanceResponse],
            error_mapper=argo_cd_service_export_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_export_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ExportInstanceResponse, ArgoCdServiceExportInstance1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/export"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ExportInstanceResponse],
            error_mapper=argo_cd_service_export_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_ai_assistant_usage_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetAiAssistantUsageStatsResponse, ArgoCdServiceGetAiAssistantUsageStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/ai-assistant-usage-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetAiAssistantUsageStatsRequest | AkuityArgocdV1GetAiAssistantUsageStatsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetAiAssistantUsageStatsResponse],
            error_mapper=argo_cd_service_get_ai_assistant_usage_stats_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_cluster_api_server_ca_data(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetClusterApiServerCaDataResponse, ArgoCdServiceGetClusterApiServerCaDataErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/utils/cluster-ca-data"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[
                param[str | None]("instanceId", instance_id),
                param[str | None]("clusterName", cluster_name),
                param[str | None]("server", server),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetClusterApiServerCaDataResponse],
            error_mapper=argo_cd_service_get_cluster_api_server_ca_data_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_cluster_api_server_ca_data_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        cluster_name: str | None = None,
        server: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetClusterApiServerCaDataResponse, ArgoCdServiceGetClusterApiServerCaData1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_name: Value sent with the request.
            server: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/utils/cluster-ca-data"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            query_params=[
                param[str | None]("instanceId", instance_id),
                param[str | None]("clusterName", cluster_name),
                param[str | None]("server", server),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetClusterApiServerCaDataResponse],
            error_mapper=argo_cd_service_get_cluster_api_server_ca_data1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstanceErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceResponse],
            error_mapper=argo_cd_service_get_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddonErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("instanceName", instance_name)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAddonResponse],
            error_mapper=argo_cd_service_get_instance_addon_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonRepoResponse, ArgoCdServiceGetInstanceAddonRepoErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_get_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonRepoResponse, ArgoCdServiceGetInstanceAddonRepo1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_get_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_addon_1(
        self,
        organization_id: str,
        instance_name: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddon1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_name: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_name}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_name", instance_name),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id), param[str | None]("instanceId", instance_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAddonResponse],
            error_mapper=argo_cd_service_get_instance_addon1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_addon_2(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        instance_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAddonResponse, ArgoCdServiceGetInstanceAddon2ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[str | None]("instanceName", instance_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAddonResponse],
            error_mapper=argo_cd_service_get_instance_addon2_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAppsetSecretResponse, ArgoCdServiceGetInstanceAppsetSecretErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/appset/secret"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAppsetSecretResponse],
            error_mapper=argo_cd_service_get_instance_appset_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_appset_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceAppsetSecretResponse, ArgoCdServiceGetInstanceAppsetSecret1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/appset/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceAppsetSecretResponse],
            error_mapper=argo_cd_service_get_instance_appset_secret1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_css(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceCssResponse, ArgoCdServiceGetInstanceCssErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/css"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceCssResponse],
            error_mapper=argo_cd_service_get_instance_css_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_css_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceCssResponse, ArgoCdServiceGetInstanceCss1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/css"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceCssResponse],
            error_mapper=argo_cd_service_get_instance_css1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterResponse, ArgoCdServiceGetInstanceClusterErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceClusterResponse],
            error_mapper=argo_cd_service_get_instance_cluster_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterCommandResponse, ArgoCdServiceGetInstanceClusterCommandErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/command"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[bool | None]("offline", offline),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
                param[AkuityArgocdV1ClusterCommandForOrStr | None]("commandFor", command_for),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceClusterCommandResponse],
            error_mapper=argo_cd_service_get_instance_cluster_command_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        offline: bool | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        command_for: AkuityArgocdV1ClusterCommandForOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterCommandResponse, ArgoCdServiceGetInstanceClusterCommand1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            offline: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            command_for: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/command",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[bool | None]("offline", offline),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
                param[AkuityArgocdV1ClusterCommandForOrStr | None]("commandFor", command_for),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceClusterCommandResponse],
            error_mapper=argo_cd_service_get_instance_cluster_command1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_info(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterInfoResponse, ArgoCdServiceGetInstanceClusterInfoErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/info"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceClusterInfoResponse],
            error_mapper=argo_cd_service_get_instance_cluster_info_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_info_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterInfoResponse, ArgoCdServiceGetInstanceClusterInfo1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/info",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceClusterInfoResponse],
            error_mapper=argo_cd_service_get_instance_cluster_info1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ArgoCdServiceGetInstanceClusterManifestsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/manifests"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[bool | None]("offlineInstallation", offline_installation),
                param[bool | None]("skipNamespace", skip_namespace),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[str],
            error_mapper=argo_cd_service_get_instance_cluster_manifests_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        offline_installation: bool | None = None,
        skip_namespace: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ArgoCdServiceGetInstanceClusterManifests1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            offline_installation: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[bool | None]("offlineInstallation", offline_installation),
                param[bool | None]("skipNamespace", skip_namespace),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[str],
            error_mapper=argo_cd_service_get_instance_cluster_manifests1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceClusterResponse, ArgoCdServiceGetInstanceCluster1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceClusterResponse],
            error_mapper=argo_cd_service_get_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceConfigManagementPluginsResponse,
        ArgoCdServiceGetInstanceConfigManagementPluginsErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/config-management-plugins"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceConfigManagementPluginsResponse],
            error_mapper=argo_cd_service_get_instance_config_management_plugins_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_config_management_plugins_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceConfigManagementPluginsResponse,
        ArgoCdServiceGetInstanceConfigManagementPlugins1ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/config-management-plugins",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceConfigManagementPluginsResponse],
            error_mapper=argo_cd_service_get_instance_config_management_plugins1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_image_updater_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse, ArgoCdServiceGetInstanceImageUpdaterSettingsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse],
            error_mapper=argo_cd_service_get_instance_image_updater_settings_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_image_updater_settings_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse, ArgoCdServiceGetInstanceImageUpdaterSettings1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceImageUpdaterSettingsResponse],
            error_mapper=argo_cd_service_get_instance_image_updater_settings1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_notification_catalog(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationCatalogResponse, ArgoCdServiceGetInstanceNotificationCatalogErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications/catalog"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceNotificationCatalogResponse],
            error_mapper=argo_cd_service_get_instance_notification_catalog_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_notification_catalog_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationCatalogResponse, ArgoCdServiceGetInstanceNotificationCatalog1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications/catalog"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceNotificationCatalogResponse],
            error_mapper=argo_cd_service_get_instance_notification_catalog1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_notification_settings(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettingsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceNotificationSettingsResponse],
            error_mapper=argo_cd_service_get_instance_notification_settings_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_notification_settings_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettings1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceNotificationSettingsResponse],
            error_mapper=argo_cd_service_get_instance_notification_settings1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_notification_settings_2(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceNotificationSettingsResponse, ArgoCdServiceGetInstanceNotificationSettings2ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}/notifications"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceNotificationSettingsResponse],
            error_mapper=argo_cd_service_get_instance_notification_settings2_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceResourceCustomizationsResponse, ArgoCdServiceGetInstanceResourceCustomizationsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceResourceCustomizationsResponse],
            error_mapper=argo_cd_service_get_instance_resource_customizations_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_resource_customizations_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1GetInstanceResourceCustomizationsResponse,
        ArgoCdServiceGetInstanceResourceCustomizations1ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceResourceCustomizationsResponse],
            error_mapper=argo_cd_service_get_instance_resource_customizations1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstance1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            query_params=[param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceResponse],
            error_mapper=argo_cd_service_get_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_instance_2(
        self,
        organization_id: str,
        id_: str,
        *,
        id_type: AkuityTypesIdV1TypeOrStr | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetInstanceResponse, ArgoCdServiceGetInstance2ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            id_type: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[
                param[AkuityTypesIdV1TypeOrStr | None]("idType", id_type),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetInstanceResponse],
            error_mapper=argo_cd_service_get_instance2_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_sync_operations_events(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsEventsResponse, ArgoCdServiceGetSyncOperationsEventsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/sync-operations-events"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetSyncOperationsEventsResponse],
            error_mapper=argo_cd_service_get_sync_operations_events_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_sync_operations_events_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsEventsResponse, ArgoCdServiceGetSyncOperationsEvents1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/sync-operations-events",
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsEventsRequest | AkuityArgocdV1GetSyncOperationsEventsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetSyncOperationsEventsResponse],
            error_mapper=argo_cd_service_get_sync_operations_events1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_sync_operations_stats(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsStatsResponse, ArgoCdServiceGetSyncOperationsStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/sync-operations-stats"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetSyncOperationsStatsResponse],
            error_mapper=argo_cd_service_get_sync_operations_stats_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_get_sync_operations_stats_1(
        self,
        organization_id: str,
        body: AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1GetSyncOperationsStatsResponse, ArgoCdServiceGetSyncOperationsStats1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/sync-operations-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1GetSyncOperationsStatsRequest | AkuityArgocdV1GetSyncOperationsStatsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1GetSyncOperationsStatsResponse],
            error_mapper=argo_cd_service_get_sync_operations_stats1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ListAddonMarketplaceInstallsResponse, ArgoCdServiceListAddonMarketplaceInstallsErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/list-addon-marketplace-installs",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ListAddonMarketplaceInstallsRequest
                    | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_list_addon_marketplace_installs_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1ListAddonMarketplaceInstallsRequest | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1ListAddonMarketplaceInstallsResponse, ArgoCdServiceListAddonMarketplaceInstalls1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/list-addon-marketplace-installs",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1ListAddonMarketplaceInstallsRequest
                    | AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_list_addon_marketplace_installs1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_accounts(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAccountsResponse, ArgoCdServiceListInstanceAccountsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAccountsResponse],
            error_mapper=argo_cd_service_list_instance_accounts_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_accounts_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAccountsResponse, ArgoCdServiceListInstanceAccounts1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAccountsResponse],
            error_mapper=argo_cd_service_list_instance_accounts1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_addon_errors(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonErrorsResponse, ArgoCdServiceListInstanceAddonErrorsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-errors/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAddonErrorsResponse],
            error_mapper=argo_cd_service_list_instance_addon_errors_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_addon_errors_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonErrorsResponse, ArgoCdServiceListInstanceAddonErrors1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-errors/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAddonErrorsResponse],
            error_mapper=argo_cd_service_list_instance_addon_errors1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonReposResponse, ArgoCdServiceListInstanceAddonReposErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAddonReposResponse],
            error_mapper=argo_cd_service_list_instance_addon_repos_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonReposResponse, ArgoCdServiceListInstanceAddonRepos1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAddonReposResponse],
            error_mapper=argo_cd_service_list_instance_addon_repos1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonsResponse, ArgoCdServiceListInstanceAddonsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAddonsResponse],
            error_mapper=argo_cd_service_list_instance_addons_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceAddonsResponse, ArgoCdServiceListInstanceAddons1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            limit: Value sent with the request.
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceAddonsResponse],
            error_mapper=argo_cd_service_list_instance_addons1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceClustersResponse, ArgoCdServiceListInstanceClustersErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceClustersResponse],
            error_mapper=argo_cd_service_list_instance_clusters_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceClustersResponse, ArgoCdServiceListInstanceClusters1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceClustersResponse],
            error_mapper=argo_cd_service_list_instance_clusters1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_managed_secrets(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceManagedSecretsResponse, ArgoCdServiceListInstanceManagedSecretsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceManagedSecretsResponse],
            error_mapper=argo_cd_service_list_instance_managed_secrets_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstanceReposResponse, ArgoCdServiceListInstanceReposErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/repos"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceReposResponse],
            error_mapper=argo_cd_service_list_instance_repos_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instance_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityArgocdV1ListInstanceVersionsResponse, ArgoCdServiceListInstanceVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/argocd/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstanceVersionsResponse],
            error_mapper=argo_cd_service_list_instance_versions_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstancesResponse],
            error_mapper=argo_cd_service_list_instances_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstancesResponse],
            error_mapper=argo_cd_service_list_instances1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_list_instances_2(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1ListInstancesResponse, ArgoCdServiceListInstances2ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1ListInstancesResponse],
            error_mapper=argo_cd_service_list_instances2_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstanceErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1PatchInstanceResponse],
            error_mapper=argo_cd_service_patch_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceAddonResponse, ArgoCdServicePatchInstanceAddonErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1PatchInstanceAddonResponse],
            error_mapper=argo_cd_service_patch_instance_addon_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceAddonResponse, ArgoCdServicePatchInstanceAddon1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1PatchInstanceAddonResponse],
            error_mapper=argo_cd_service_patch_instance_addon1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_appset_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceAppsetSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/appset/secret"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_appset_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_appset_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceAppsetSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/appset/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1PatchInstanceAppsetSecretRequest | AkuityArgocdV1PatchInstanceAppsetSecretRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_appset_secret1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_image_updater_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceImageUpdaterSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/secret"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
                    | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_image_updater_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_image_updater_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
            | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceImageUpdaterSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceImageUpdaterSecretRequest
                    | AkuityArgocdV1PatchInstanceImageUpdaterSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_image_updater_secret1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_notification_secret(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceNotificationSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications/secret"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceNotificationSecretRequest
                    | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_notification_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_notification_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1PatchInstanceNotificationSecretRequest
            | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceNotificationSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1PatchInstanceNotificationSecretRequest
                    | AkuityArgocdV1PatchInstanceNotificationSecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_notification_secret1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_secret(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/secret"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_secret_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchInstanceSecret1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/secret"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1PatchInstanceSecretRequest | AkuityArgocdV1PatchInstanceSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_instance_secret1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstance1ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1PatchInstanceResponse],
            error_mapper=argo_cd_service_patch_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_instance_2(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1PatchInstanceResponse, ArgoCdServicePatchInstance2ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/argocd/instances/{id}"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1PatchInstanceResponse],
            error_mapper=argo_cd_service_patch_instance2_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_patch_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServicePatchManagedSecretErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1PatchManagedSecretRequest | AkuityArgocdV1PatchManagedSecretRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_patch_managed_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_refresh_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonResponse, ArgoCdServiceRefreshInstanceAddonErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RefreshInstanceAddonResponse],
            error_mapper=argo_cd_service_refresh_instance_addon_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_refresh_instance_addon_repo(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonRepoResponse, ArgoCdServiceRefreshInstanceAddonRepoErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RefreshInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_refresh_instance_addon_repo_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_refresh_instance_addon_repo_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonRepoResponse, ArgoCdServiceRefreshInstanceAddonRepo1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1RefreshInstanceAddonRepoRequest | AkuityArgocdV1RefreshInstanceAddonRepoRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RefreshInstanceAddonRepoResponse],
            error_mapper=argo_cd_service_refresh_instance_addon_repo1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_refresh_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RefreshInstanceAddonResponse, ArgoCdServiceRefreshInstanceAddon1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}/refresh",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RefreshInstanceAddonRequest | AkuityArgocdV1RefreshInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RefreshInstanceAddonResponse],
            error_mapper=argo_cd_service_refresh_instance_addon1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_regenerate_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RegenerateInstanceAccountPasswordResponse, ArgoCdServiceRegenerateInstanceAccountPasswordErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}/regenerate-password"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
                    | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RegenerateInstanceAccountPasswordResponse],
            error_mapper=argo_cd_service_regenerate_instance_account_password_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_regenerate_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
            | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RegenerateInstanceAccountPasswordResponse,
        ArgoCdServiceRegenerateInstanceAccountPassword1ErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}/regenerate-password",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RegenerateInstanceAccountPasswordRequest
                    | AkuityArgocdV1RegenerateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RegenerateInstanceAccountPasswordResponse],
            error_mapper=argo_cd_service_regenerate_instance_account_password1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RegenerateManifestsResponse, ArgoCdServiceRegenerateManifestsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/regenerate-manifests"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RegenerateManifestsResponse],
            error_mapper=argo_cd_service_regenerate_manifests_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1RegenerateManifestsResponse, ArgoCdServiceRegenerateManifests1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/regenerate-manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1RegenerateManifestsRequest | AkuityArgocdV1RegenerateManifestsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RegenerateManifestsResponse],
            error_mapper=argo_cd_service_regenerate_manifests1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_rotate_instance_cluster_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RotateInstanceClusterCredentialsResponse, ArgoCdServiceRotateInstanceClusterCredentialsErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/rotate-credentials"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RotateInstanceClusterCredentialsRequest
                    | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RotateInstanceClusterCredentialsResponse],
            error_mapper=argo_cd_service_rotate_instance_cluster_credentials_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_rotate_instance_cluster_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1RotateInstanceClusterCredentialsRequest
            | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1RotateInstanceClusterCredentialsResponse, ArgoCdServiceRotateInstanceClusterCredentials1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/rotate-credentials",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1RotateInstanceClusterCredentialsRequest
                    | AkuityArgocdV1RotateInstanceClusterCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1RotateInstanceClusterCredentialsResponse],
            error_mapper=argo_cd_service_rotate_instance_cluster_credentials1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_set_cluster_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceSetClusterMaintenanceModeErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/set-maintenance-mode"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_set_cluster_maintenance_mode_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_set_cluster_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceSetClusterMaintenanceMode1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/set-maintenance-mode",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1SetClusterMaintenanceModeRequest | AkuityArgocdV1SetClusterMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_set_cluster_maintenance_mode1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_addon_marketplace_install(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1UpdateAddonMarketplaceInstallResponse, ArgoCdServiceUpdateAddonMarketplaceInstallErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateAddonMarketplaceInstallRequest
                    | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateAddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_update_addon_marketplace_install_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_addon_marketplace_install_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateAddonMarketplaceInstallRequest | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1UpdateAddonMarketplaceInstallResponse, ArgoCdServiceUpdateAddonMarketplaceInstall1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs/{id}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateAddonMarketplaceInstallRequest
                    | AkuityArgocdV1UpdateAddonMarketplaceInstallRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateAddonMarketplaceInstallResponse],
            error_mapper=argo_cd_service_update_addon_marketplace_install1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceResponse, ArgoCdServiceUpdateInstanceErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceResponse],
            error_mapper=argo_cd_service_update_instance_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_account_password(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceAccountPasswordErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}/password"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceAccountPasswordRequest
                    | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_account_password_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_account_password_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: (
            AkuityArgocdV1UpdateInstanceAccountPasswordRequest | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceAccountPassword1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}/password",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceAccountPasswordRequest
                    | AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_account_password1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_addon(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceAddonResponse, ArgoCdServiceUpdateInstanceAddonErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceAddonResponse],
            error_mapper=argo_cd_service_update_instance_addon_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_addon_1(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceAddonResponse, ArgoCdServiceUpdateInstanceAddon1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/orgs/{organization_id}/argocd/instances/{instance_id}/addons/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceAddonRequest | AkuityArgocdV1UpdateInstanceAddonRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceAddonResponse],
            error_mapper=argo_cd_service_update_instance_addon1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_css(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceCssResponse, ArgoCdServiceUpdateInstanceCssErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/css"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceCssResponse],
            error_mapper=argo_cd_service_update_instance_css_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_css_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceCssResponse, ArgoCdServiceUpdateInstanceCss1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/css"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceCssRequest | AkuityArgocdV1UpdateInstanceCssRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceCssResponse],
            error_mapper=argo_cd_service_update_instance_css1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_cluster(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClusterResponse, ArgoCdServiceUpdateInstanceClusterErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceClusterResponse],
            error_mapper=argo_cd_service_update_instance_cluster_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_cluster_support_access(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClusterSupportAccessErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/{id}/support-access"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
                    | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_cluster_support_access_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_cluster_support_access_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
            | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClusterSupportAccess1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}/support-access",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest
                    | AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_cluster_support_access1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_cluster_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClusterResponse, ArgoCdServiceUpdateInstanceCluster1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceClusterRequest | AkuityArgocdV1UpdateInstanceClusterRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceClusterResponse],
            error_mapper=argo_cd_service_update_instance_cluster1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_clusters(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClustersResponse, ArgoCdServiceUpdateInstanceClustersErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/clusters"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceClustersResponse],
            error_mapper=argo_cd_service_update_instance_clusters_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_clusters_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClustersAgentVersionErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/clusters/agent-version"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
                    | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_clusters_agent_version_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_clusters_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
            | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceClustersAgentVersion1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters/agent-version",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest
                    | AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_clusters_agent_version1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceClustersResponse, ArgoCdServiceUpdateInstanceClusters1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/clusters"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceClustersRequest | AkuityArgocdV1UpdateInstanceClustersRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceClustersResponse],
            error_mapper=argo_cd_service_update_instance_clusters1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_config_management_plugins(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceConfigManagementPluginsErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/config-management-plugins"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
                    | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_config_management_plugins_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_config_management_plugins_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
            | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceConfigManagementPlugins1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/config-management-plugins",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest
                    | AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_config_management_plugins1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_image_updater_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/config"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_config_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_image_updater_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterConfig1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/config"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_config1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_image_updater_ssh_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterSshConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/image-updater/ssh-config"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_ssh_config_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_image_updater_ssh_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
            | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceImageUpdaterSshConfig1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/image-updater/ssh-config",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequest
                    | AkuityArgocdV1UpdateInstanceImageUpdaterSshConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_image_updater_ssh_config1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_notification_config(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceNotificationConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/notifications"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceNotificationConfigRequest
                    | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_notification_config_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_notification_config_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceNotificationConfigRequest
            | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceNotificationConfig1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/notifications"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceNotificationConfigRequest
                    | AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_notification_config1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_resource_customizations(
        self,
        organization_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceResourceCustomizationsErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
                    | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_resource_customizations_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_resource_customizations_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
            | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceResourceCustomizations1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/resource-customizations"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest
                    | AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_resource_customizations1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceWorkspaceErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/argocd/instances/{id}/transfer"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_workspace_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateInstanceWorkspace1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}/transfer"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityArgocdV1UpdateInstanceWorkspaceRequest | AkuityArgocdV1UpdateInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_instance_workspace1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpdateInstanceResponse, ArgoCdServiceUpdateInstance1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateInstanceRequest | AkuityArgocdV1UpdateInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpdateInstanceResponse],
            error_mapper=argo_cd_service_update_instance1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_update_managed_secret(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ArgoCdServiceUpdateManagedSecretErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/managed-secrets/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpdateManagedSecretRequest | AkuityArgocdV1UpdateManagedSecretRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=argo_cd_service_update_managed_secret_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_upsert_instance_account(
        self,
        organization_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpsertInstanceAccountResponse, ArgoCdServiceUpsertInstanceAccountErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/argocd/instances/{instance_id}/accounts/{name}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpsertInstanceAccountResponse],
            error_mapper=argo_cd_service_upsert_instance_account_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_upsert_instance_account_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        name: str,
        body: AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1UpsertInstanceAccountResponse, ArgoCdServiceUpsertInstanceAccount1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/accounts/{name}",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("name", name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityArgocdV1UpsertInstanceAccountRequest | AkuityArgocdV1UpsertInstanceAccountRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1UpsertInstanceAccountResponse],
            error_mapper=argo_cd_service_upsert_instance_account1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_addon_marketplace_installs(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1WatchAddonMarketplaceInstallsResponse, ArgoCdServiceWatchAddonMarketplaceInstallsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_watch_addon_marketplace_installs_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_addon_marketplace_installs_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityArgocdV1WatchAddonMarketplaceInstallsResponse, ArgoCdServiceWatchAddonMarketplaceInstalls1ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addon-marketplace-installs",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchAddonMarketplaceInstallsResponse],
            error_mapper=argo_cd_service_watch_addon_marketplace_installs1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instance_addon_repos(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_repo_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonReposResponse, ArgoCdServiceWatchInstanceAddonReposErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addon-repos",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[str | None]("addonRepoId", addon_repo_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstanceAddonReposResponse],
            error_mapper=argo_cd_service_watch_instance_addon_repos_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instance_addon_repos_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_repo_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonReposResponse, ArgoCdServiceWatchInstanceAddonRepos1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_repo_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addon-repos",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("workspaceId", workspace_id),
                param[str | None]("addonRepoId", addon_repo_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstanceAddonReposResponse],
            error_mapper=argo_cd_service_watch_instance_addon_repos1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instance_addons(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        addon_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonsResponse, ArgoCdServiceWatchInstanceAddonsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/addons"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[param[str | None]("addonId", addon_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstanceAddonsResponse],
            error_mapper=argo_cd_service_watch_instance_addons_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instance_addons_1(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        addon_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceAddonsResponse, ArgoCdServiceWatchInstanceAddons1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            addon_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/addons/stream/orgs/{organization_id}/argocd/instances/{instance_id}/addons",
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id), param[str | None]("addonId", addon_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstanceAddonsResponse],
            error_mapper=argo_cd_service_watch_instance_addons1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instance_clusters(
        self,
        organization_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceClustersResponse, ArgoCdServiceWatchInstanceClustersErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/argocd/instances/{instance_id}/clusters"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("clusterId", cluster_id),
                param[str | None]("minClusterName", min_cluster_name),
                param[str | None]("maxClusterName", max_cluster_name),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstanceClustersResponse],
            error_mapper=argo_cd_service_watch_instance_clusters_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instance_clusters_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        cluster_id: str | None = None,
        min_cluster_name: str | None = None,
        max_cluster_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstanceClustersResponse, ArgoCdServiceWatchInstanceClusters1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            cluster_id: Value sent with the request.
            min_cluster_name: Value sent with the request.
            max_cluster_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances/{instance_id}/clusters",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[
                param[str | None]("clusterId", cluster_id),
                param[str | None]("minClusterName", min_cluster_name),
                param[str | None]("maxClusterName", max_cluster_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstanceClustersResponse],
            error_mapper=argo_cd_service_watch_instance_clusters1_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstancesResponse, ArgoCdServiceWatchInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/stream/orgs/{organization_id}/argocd/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("instanceId", instance_id), param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstancesResponse],
            error_mapper=argo_cd_service_watch_instances_error_mapper,
            request_options=request_options,
        )

    async def argo_cd_service_watch_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityArgocdV1WatchInstancesResponse, ArgoCdServiceWatchInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/argocd/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            query_params=[param[str | None]("instanceId", instance_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityArgocdV1WatchInstancesResponse],
            error_mapper=argo_cd_service_watch_instances1_error_mapper,
            request_options=request_options,
        )
