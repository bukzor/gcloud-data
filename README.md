# Sentry.io GCP org security data

This is a json dump of our security data. This makes many operations much
simpler, and could also can serve as a history of changes.

## How-To

### refresh data

This will also delete any objects that no longer exist.

```sh
direnv allow
gcloud-dump-iam-policy
```

### handy commands

- find usage of a role: `git grep -l 'custom.browser' '**/iam-policy.json'`

#### find all aliases of an object

```
$ find -follow -samefile !$
find -follow -samefile roles/myRole/role.json
./organizations/\$GOOGLE_CLOUD_ORGANIZATION/folders/Production/Single Tenant/projects/example-project/roles/myRole/role.json
./organizations/example.com/folders/Production/Single Tenant/projects/example-project/roles/myRole/role.json
./projects/example-project/roles/myRole/role.json
./projects/EXAMPLE_PROJECT_ID/roles/myRole/role.json
./roles/myRole/role.json
./folders/EXAMPLE_FOLDER_ID_7/Single Tenant/projects/example-project/roles/myRole/role.json
./folders/Single Tenant/projects/example-project/roles/myRole/role.json
./folders/EXAMPLE_FOLDER_ID_8/projects/example-project/roles/myRole/role.json
./folders/Production/Single Tenant/projects/example-project/roles/myRole/role.json
```

#### list roles containig a permission, by size:

```sh
$ find -name 'role.json' | xargs grep -l resourcemanager.projects.delete | xargs ls -lhS
-rw-r--r-- 1 user staff 331K Aug 16 12:30 ./roles/owner/role.json
-rw-r--r-- 1 user staff 5.8K Aug 16 12:29 ./roles/billing/admin/role.json
-rw-r--r-- 1 user staff  344 Aug 16 12:29 ./roles/billing/projectManager/role.json
-rw-r--r-- 1 user staff  239 Aug 16 12:30 ./roles/resourcemanager/projectDeleter/role.json
```
