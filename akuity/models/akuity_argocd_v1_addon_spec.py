from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_app_template import AkuityArgocdV1AppTemplate, AkuityArgocdV1AppTemplateDict
from .akuity_argocd_v1_cluster_selector import AkuityArgocdV1ClusterSelector, AkuityArgocdV1ClusterSelectorDict
from .akuity_argocd_v1_helm_values import AkuityArgocdV1HelmValues, AkuityArgocdV1HelmValuesDict
from .akuity_argocd_v1_manifest_source import AkuityArgocdV1ManifestSource, AkuityArgocdV1ManifestSourceDict
from .akuity_argocd_v1_patch_customization import AkuityArgocdV1PatchCustomization, AkuityArgocdV1PatchCustomizationDict


class AkuityArgocdV1AddonSpec(SdkBaseModel):
    addon_type: Optional[str] = Field(default=UNSET, alias="addonType")
    app_template: Optional[AkuityArgocdV1AppTemplate] = Field(default=UNSET, alias="appTemplate")
    cluster_overrides: Optional[dict[str, AkuityArgocdV1ManifestSource]] = Field(
        default=UNSET, alias="clusterOverrides"
    )
    cluster_selector: Optional[AkuityArgocdV1ClusterSelector] = Field(default=UNSET, alias="clusterSelector")
    default_manifest: Optional[AkuityArgocdV1ManifestSource] = Field(default=UNSET, alias="defaultManifest")
    enabled: Optional[bool] = UNSET
    env_overrides: Optional[dict[str, AkuityArgocdV1ManifestSource]] = Field(default=UNSET, alias="envOverrides")
    helm_values: Optional[AkuityArgocdV1HelmValues] = Field(default=UNSET, alias="helmValues")
    name: Optional[str] = UNSET
    patch_customizations: Optional[list[AkuityArgocdV1PatchCustomization]] = Field(
        default=UNSET, alias="patchCustomizations"
    )


class AkuityArgocdV1AddonSpecDict(TypedDict):
    addon_type: NotRequired[str]
    app_template: NotRequired[AkuityArgocdV1AppTemplateDict]
    cluster_overrides: NotRequired[dict[str, AkuityArgocdV1ManifestSourceDict]]
    cluster_selector: NotRequired[AkuityArgocdV1ClusterSelectorDict]
    default_manifest: NotRequired[AkuityArgocdV1ManifestSourceDict]
    enabled: NotRequired[bool]
    env_overrides: NotRequired[dict[str, AkuityArgocdV1ManifestSourceDict]]
    helm_values: NotRequired[AkuityArgocdV1HelmValuesDict]
    name: NotRequired[str]
    patch_customizations: NotRequired[list[AkuityArgocdV1PatchCustomizationDict]]
