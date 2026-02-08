import localforage from "localforage";

export const saveOffline = (k, v) => localforage.setItem(k, v);
export const loadOffline = (k) => localforage.getItem(k);
