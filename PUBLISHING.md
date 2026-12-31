# Publishing the validated archive

The user has authorized scheduled publication under WORKFLOW.md after verification. Use the latest remote main as the base, preserve unrelated local work, reconcile all archive dates and work/version pairs, and keep published IDs and archive dates stable. Record the expected Git object ID of the validated reader before publishing.

## Normal Git publication

Commit the related source records, licensed assets, workflow documentation and rendered reader in an isolated checkout. Fetch main again and push only a fast-forward update. Verify the deployed reader and then synchronize the same source archive and reader locally.

## Connected GitHub fallback

If the local Git client has no credentials, use the connected GitHub service with the user's repository write permission. Do not read or export account credentials. Create content-addressed blobs, a tree and a commit through the Git data API; verify returned blob IDs against the validated local files. Update main with a matching expected old SHA and without force.

The reader embeds original figures and can exceed the connector's request size. In that case:

1. Upload the changed source and asset blobs, retaining the existing index.html in the provisional tree. Create a temporary build branch from the current main. Do not publish that provisional tree on main.
2. On that temporary branch only, use a small GitHub Actions workflow with contents: write. Run the unchanged repository renderer with the expected latest date, run --check and the unit tests, and compare git hash-object index.html with the previously recorded reader object ID. Commit the generated index.html to the temporary branch using the workflow's GITHUB_TOKEN.
3. Verify the successful workflow and generated reader object. Build the final tree from the original main tree plus all validated changed blobs, including the generated reader blob. Restore the original production workflows rather than promoting the temporary assembly workflow.
4. Require the final tree object ID to equal the validated local tree. Create the release commit with the current main as its parent, then update main by a guarded fast-forward. A concurrent main update requires reconciliation and renewed verification.
5. Remove the temporary branch after the published commit and deployment have been verified. Temporary build files and workflows must not leak into the production tree.

GitHub Actions is used to execute the same verified renderer, not to change research content. A failed upload, build or object comparison leaves main and the online reader unchanged.

## Deployment and local synchronization

Wait for GitHub Pages and retrieve the actual online reader. Compare its bytes, complete date set, latest date and research IDs with the validated build. Check date navigation in both languages and at desktop and phone widths. Report a deployment failure instead of claiming the draft is online.

Before synchronizing local files, save a full working-file backup and confirm no new user edits appeared during publication. Preserve unrelated files and any staged changes. Keep a backup branch for the previous local HEAD if local history has diverged. Align the local main and the verified published files without a hard reset or force-push, then run --check and compare the local and served reader again.
