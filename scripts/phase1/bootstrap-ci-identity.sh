#!/usr/bin/env bash
set -euo pipefail

: "${SENTINEL_KEYCLOAK_ADMIN:?}"
: "${SENTINEL_KEYCLOAK_ADMIN_PASSWORD:?}"
: "${SENTINEL_E2E_OPERATOR_PASSWORD:?}"
: "${SENTINEL_E2E_READER_PASSWORD:?}"
: "${SENTINEL_E2E_OTHER_OPERATOR_PASSWORD:?}"
: "${SENTINEL_E2E_AUDITOR_PASSWORD:?}"

base="http://127.0.0.1:8180"
admin_token=$(curl --fail --silent --show-error --data-urlencode client_id=admin-cli \
  --data-urlencode username="$SENTINEL_KEYCLOAK_ADMIN" \
  --data-urlencode password="$SENTINEL_KEYCLOAK_ADMIN_PASSWORD" \
  --data-urlencode grant_type=password "$base/realms/master/protocol/openid-connect/token" | jq -r .access_token)
test -n "$admin_token" && test "$admin_token" != null
auth=(-H "Authorization: Bearer $admin_token" -H 'Content-Type: application/json')

scope_attribute=$(jq -n '{name:"sentinel_scopes",displayName:"SENTINEL authorized application and environment scopes",multivalued:true,permissions:{view:["admin"],edit:["admin"]},validations:{pattern:{pattern:"^[a-z0-9][a-z0-9_-]{1,63}:[a-z0-9][a-z0-9_-]{1,63}$"},multivalued:{min:1,max:64}}}')
profile=$(curl --fail --silent --show-error "${auth[@]}" "$base/admin/realms/sentinel/users/profile")
profile=$(jq --argjson scope_attribute "$scope_attribute" '.attributes = ((.attributes // []) | map(select(.name != "sentinel_scopes")) + [$scope_attribute])' <<< "$profile")
curl --fail --silent --show-error -X PUT "${auth[@]}" --data-binary "$profile" "$base/admin/realms/sentinel/users/profile" >/dev/null
verified_profile=$(curl --fail --silent --show-error "${auth[@]}" "$base/admin/realms/sentinel/users/profile")
jq -e '.attributes[] | select(.name == "sentinel_scopes" and .multivalued == true and .permissions.view == ["admin"] and .permissions.edit == ["admin"])' <<< "$verified_profile" >/dev/null

create_user() {
  local username="$1" password="$2" role="$3" scopes="$4" user_id role_json
  user_json=$(jq -n --arg username "$username" --arg email "$username@sentinel.invalid" --arg scopes "$scopes" \
    '{username:$username,email:$email,emailVerified:true,firstName:"Sentinel",lastName:$username,enabled:true,attributes:{sentinel_scopes:[$scopes]}}')
  curl --fail --silent --show-error -X POST "${auth[@]}" -d "$user_json" "$base/admin/realms/sentinel/users" >/dev/null
  user_id=$(curl --fail --silent --show-error "${auth[@]}" "$base/admin/realms/sentinel/users?username=$username&exact=true" | jq -r '.[0].id')
  test -n "$user_id" && test "$user_id" != null
  jq -n --arg password "$password" '{type:"password",value:$password,temporary:false}' | \
    curl --fail --silent --show-error -X PUT "${auth[@]}" --data-binary @- "$base/admin/realms/sentinel/users/$user_id/reset-password"
  role_json=$(curl --fail --silent --show-error "${auth[@]}" "$base/admin/realms/sentinel/roles/$role")
  curl --fail --silent --show-error -X POST "${auth[@]}" -d "[$role_json]" \
    "$base/admin/realms/sentinel/users/$user_id/role-mappings/realm" >/dev/null
  curl --fail --silent --show-error "${auth[@]}" "$base/admin/realms/sentinel/users/$user_id" |
    jq -e --arg scope "$scopes" '.attributes.sentinel_scopes == [$scope]' >/dev/null
  curl --fail --silent --show-error "${auth[@]}" "$base/admin/realms/sentinel/users/$user_id/role-mappings/realm/composite" |
    jq -e --arg role "$role" 'any(.[]; .name == $role)' >/dev/null
}

create_user phase1-operator "$SENTINEL_E2E_OPERATOR_PASSWORD" sentinel-operator phase1-demo:development
create_user phase1-reader "$SENTINEL_E2E_READER_PASSWORD" sentinel-reader phase1-demo:development
create_user phase1-other-operator "$SENTINEL_E2E_OTHER_OPERATOR_PASSWORD" sentinel-operator unassigned-app:staging
create_user phase1-auditor "$SENTINEL_E2E_AUDITOR_PASSWORD" sentinel-auditor phase1-demo:development
unset admin_token auth
