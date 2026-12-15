from plone.app.upgrade.utils import installOrReinstallProduct
from plone.app.upgrade.utils import loadMigrationProfile
from Products.CMFCore.utils import getToolByName


def install_datagridfield(context):
    portal = getToolByName(context, "portal_url").getPortalObject()
    installOrReinstallProduct(
        portal,
        "collective.z3cform.datagridfield",
        hidden=True,
    )


def reload_gs_profile(context):
    loadMigrationProfile(
        context,
        "profile-collective.behavior.seo:default",
    )
