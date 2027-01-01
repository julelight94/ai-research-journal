---
title: "Why can someone still open a cloud file after I remove its sharing link?"
description: "A three-minute access audit separating link audience, view/edit capabilities, and direct or inherited permissions."
permalink: "/en/columns/2027/01/01/cloud-sharing-link-access-audit/"
category: "Everyday technology"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/cloud-sharing-link-access-audit/"
image: "/assets/images/cloud-sharing-link-access-audit-en.svg"
image_alt: "Fictional access matrix: Public view + direct edit Link holder View / Invited editor Edit; Remove public link access only None / Edit; Remove direct edit only View / View; Remove both; no inheritance None / None."
image_caption: "Original fictional permission model, not a live account test."
date: 2027-01-01 11:35:00 +0900
sources:
  - title: "Google Drive — Share and manage access to files and folders"
    url: "https://support.google.com/drive/answer/7166529?co=GENIE.Platform%3Ddesktop&hl=en"
    note: "Audience, roles, folder inheritance and download settings."
  - title: "Microsoft — Share files and folders in Microsoft OneDrive"
    url: "https://support.microsoft.com/en-us/onedrive/share-files-and-folders-in-microsoft-onedrive"
    note: "OneDrive audience, capabilities and account differences."
  - title: "Microsoft — Manage sharing and permissions in OneDrive and SharePoint"
    url: "https://support.microsoft.com/en-us/onedrive/sharepoint/manage-sharing-and-permissions-in-onedrive-and-sharepoint"
    note: "Multiple access paths in work/school settings."
  - title: "Apple — Share files and folders in iCloud Drive on iPhone"
    url: "https://support.apple.com/guide/iphone/share-files-and-folders-in-icloud-drive-iph17f9f92a6/27/ios/27"
    note: "iOS 27 guide; access changes and resharing."
---

If someone can still open a cloud document after a link is removed, what should you check? Sharing audience, permitted actions and the source of access are separate questions.

## 1. Three questions before sending a link

- **Audience:** Check who can access: selected people, your organization or anyone holding a link. Google Drive's restricted versus anyone-with-link settings, OneDrive's audience options and iCloud Drive's chosen-person versus link-holder modes differ in names and conditions. A general link can sometimes be forwarded to others who gain access.
- **Capability:** Check viewing, commenting/reviewing and editing. View-only does not mean private, and download restrictions are separate.
- **Access path:** Inspect direct invitations, links, groups and inherited permissions from a parent folder or site. Google Drive describes inheritance from shared folders; Microsoft says the highest permission across access sources applies. Lowering an individual file permission may still leave another access path.

## 2. A fictional permission matrix

Imagine a dummy PDF containing no personal information, with a public view link and a separate direct edit grant for invited account B. This simplified model assumes no other paths or service exceptions; it illustrates roles, not guaranteed PDF editing functionality.

| Setting | Uninvited link holder | B holding the same link |
|---|---|---|
| Public view + direct edit | View | Edit permission |
| Remove public link access only | No access | Edit permission |
| Remove direct edit only | View | View |
| Remove both; no inheritance | No access | No access |

Each row is an independent change from the initial state. If B also has view permission via a group or parent folder, removing both paths can still leave B able to view. If a particular URL becomes invalid, B may retain access through another authorized route. Permission and whether a particular URL works are distinct.

## 3. Revoking access is not recalling a copy

OneDrive documentation for work or school describes separate settings for primary and additional links, direct grants, groups and folders. Personal-account screens can differ. Apple explains that changing iCloud Drive from anyone-with-link to chosen people invalidates the original link and requires new invitations; an old link can become valid again when the item is reshared.

Google Drive offers download, copying and printing restrictions, but revocation alone cannot guarantee retrieval of an independent copy someone already saved. Visible content may also be transferred in other ways. Share only the minimum necessary sensitive material and follow organizational rules.

## 4. A three-minute audit

1. Create a separate dummy file without personal information, and test only in an authorized sharing environment. Do not expose sensitive originals or arbitrarily change real work permissions.
2. In access management, record audience, view/edit, direct grants, groups and folders. If the intended recipient account can take part in an authorized test, check it there; also use a separate signed-out browser window to test public accessibility. Do not rely only on the owner's screen.
3. End sharing of the test link and repeat the two perspectives. Preserve necessary permissions and clean up unnecessary test paths. Blocking an uninvited signed-out window does not prove that organization members or other signed-in accounts are blocked.

Three minutes is an example sequence. Do not change settings restricted by an administrator; follow their guidance. The official sources below were checked January 1, 2027. No real file or account permissions were changed for this article.
