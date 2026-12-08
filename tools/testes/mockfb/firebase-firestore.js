const db = () => JSON.parse(localStorage.getItem('__mockdb') || '{}');
const put = x => localStorage.setItem('__mockdb', JSON.stringify(x));
export function getFirestore(){return {}}
export function doc(d, c, id){return c + '/' + id}
export function collection(d, c){return c}
export function query(c, ...r){return c}
export function orderBy(){return null}
export function limit(){return null}
export function getDoc(p){const v = db()[p]; return Promise.resolve({exists: () => !!v, data: () => v})}
export function getDocs(c){const x = db(); return Promise.resolve({docs:Object.keys(x).filter(k => k.startsWith(c+'/')).map(k => ({id:k.split('/')[1], data:() => x[k]}))})}
export function setDoc(p, v, o){const x = db(); x[p] = o && o.merge ? {...(x[p]||{}), ...v} : v; put(x); window.__writes = (window.__writes||0) + 1; return Promise.resolve()}
export function deleteDoc(p){const x = db(); delete x[p]; put(x); return Promise.resolve()}
