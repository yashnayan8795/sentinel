import { UserManager, WebStorageStateStore, type User } from "oidc-client-ts";

const authority = import.meta.env.VITE_OIDC_AUTHORITY ?? "http://127.0.0.1:8180/realms/sentinel";
const clientId = import.meta.env.VITE_OIDC_CLIENT_ID ?? "sentinel-workspace";
const redirectUri = `${window.location.origin}/auth/callback`;

export const identity = new UserManager({
  authority,
  client_id: clientId,
  redirect_uri: redirectUri,
  post_logout_redirect_uri: window.location.origin,
  response_type: "code",
  scope: "openid profile",
  automaticSilentRenew: false,
  userStore: new WebStorageStateStore({ store: window.sessionStorage }),
});

export function singleFlight<T>(work: () => Promise<T>): () => Promise<T> {
  let pending: Promise<T> | undefined;
  return () => {
    if (!pending) pending = Promise.resolve().then(work);
    return pending;
  };
}

const redirectCallback = singleFlight(async () => {
  try {
    return await identity.signinRedirectCallback();
  } finally {
    if (window.location.pathname === "/auth/callback") {
      window.history.replaceState({}, document.title, "/");
    }
  }
});

export const signIn = () => identity.signinRedirect();
export const signOut = () => identity.signoutRedirect();
export const completeSignInCallback = redirectCallback;
export type { User };
