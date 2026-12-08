let cb = null;
const ler = () => {try{return JSON.parse(localStorage.getItem('__mockUser'))}catch(e){return null}};
const pôr = u => {u ? localStorage.setItem('__mockUser', JSON.stringify(u)) : localStorage.removeItem('__mockUser'); setTimeout(() => cb && cb(u), 5)};
export function getAuth(){return {}}
export class GoogleAuthProvider{}
export function onAuthStateChanged(a, f){cb = f; setTimeout(() => f(ler()), 5)}
export function getRedirectResult(){return Promise.resolve(null)}
export function signInWithPopup(){pôr({uid:'uid-jaco', email:'ramesonjaco@gmail.com', displayName:'Rameson Jacó'}); return Promise.resolve()}
export function signInWithRedirect(){}
export function signInWithEmailAndPassword(a, e, s){if(s !== '123456') return Promise.reject({code:'auth/invalid-credential'}); pôr({uid:'uid-'+e, email:e}); return Promise.resolve()}
export function createUserWithEmailAndPassword(a, e, s){if(s.length < 6) return Promise.reject({code:'auth/weak-password'}); pôr({uid:'uid-'+e, email:e}); return Promise.resolve()}
export function sendPasswordResetEmail(){return Promise.resolve()}
export function signOut(){pôr(null); return Promise.resolve()}
