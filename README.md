# Nodbar for Google Tag Manager

Use this tag in a **Web** container to set Google Consent Mode v2 defaults, restore
a saved choice and load the [Nodbar](https://nodbar.com) cookie banner.

1. Publish a banner in Nodbar and copy the 16-character site key from Launch.
2. Download [template.tpl](https://app.nodbar.com/integrations/nodbar-gtm.tpl).
   In GTM, open Templates → Tag Templates → New → More actions → Import.
3. Review the permissions, save the template and create a tag using it.
4. Paste the site key. Choose **Consent Initialization – All Pages** as the trigger.
   Remove any duplicate Nodbar installation or conflicting default consent tag.
5. In Preview, test a new visit, rejection, acceptance and a returning visit.
   Configure consent checks on third-party tags before publishing the container.
   The asynchronous banner alone cannot prevent other tags from firing first.

Analytics, advertising, functionality and personalization default to denied.
Security storage defaults to granted. The tag reads the nodbar_consent cookie
and loads the script from cdn.nodbar.com. See the [developer guide](https://nodbar.com/en/developers).

## Releases

This repository mirrors the template distributed by Nodbar. The scheduled workflow
checks the published file hourly. It commits changed templates first and records
the corresponding commit in metadata.yaml. Older releases stay pinned.
Please report issues here. Changes belong in the upstream Nodbar project.
