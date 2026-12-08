from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_app_creation_options import (
    AkuityArgocdV1AppCreationOptions,
    AkuityArgocdV1AppCreationOptionsDict,
)
from .akuity_argocd_v1_app_deletion_options import (
    AkuityArgocdV1AppDeletionOptions,
    AkuityArgocdV1AppDeletionOptionsDict,
)
from .akuity_argocd_v1_app_sync_options import AkuityArgocdV1AppSyncOptions, AkuityArgocdV1AppSyncOptionsDict
from .akuity_argocd_v1_helm_options import AkuityArgocdV1HelmOptions, AkuityArgocdV1HelmOptionsDict
from .akuity_argocd_v1_kustomize_options import AkuityArgocdV1KustomizeOptions, AkuityArgocdV1KustomizeOptionsDict


class AkuityArgocdV1AppTemplate(SdkBaseModel):
    creation_options: Optional[AkuityArgocdV1AppCreationOptions] = Field(default=UNSET, alias="creationOptions")
    deletion_options: Optional[AkuityArgocdV1AppDeletionOptions] = Field(default=UNSET, alias="deletionOptions")
    helm_options: Optional[AkuityArgocdV1HelmOptions] = Field(default=UNSET, alias="helmOptions")
    kustomize_options: Optional[AkuityArgocdV1KustomizeOptions] = Field(default=UNSET, alias="kustomizeOptions")
    name_template: Optional[str] = Field(default=UNSET, alias="nameTemplate")
    namespace_template: Optional[str] = Field(default=UNSET, alias="namespaceTemplate")
    project_template: Optional[str] = Field(default=UNSET, alias="projectTemplate")
    sync_options: Optional[AkuityArgocdV1AppSyncOptions] = Field(default=UNSET, alias="syncOptions")


class AkuityArgocdV1AppTemplateDict(TypedDict):
    creation_options: NotRequired[AkuityArgocdV1AppCreationOptionsDict]
    deletion_options: NotRequired[AkuityArgocdV1AppDeletionOptionsDict]
    helm_options: NotRequired[AkuityArgocdV1HelmOptionsDict]
    kustomize_options: NotRequired[AkuityArgocdV1KustomizeOptionsDict]
    name_template: NotRequired[str]
    namespace_template: NotRequired[str]
    project_template: NotRequired[str]
    sync_options: NotRequired[AkuityArgocdV1AppSyncOptionsDict]
