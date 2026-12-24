const BASE = 'http://localhost:8000';
export async function compare(text){const r=await fetch(BASE+'/compare',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text})});return r.json();}
export async function search(q){const r=await fetch(BASE+'/search?q='+encodeURIComponent(q));return r.json();}
export async function addToCart(id){const r=await fetch(BASE+'/cart/add',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({product_id:id,quantity:1,confirmed:true})});return r.json();}
export async function getCart(){const r=await fetch(BASE+'/cart');return r.json();}
export async function getHistory(){const r=await fetch(BASE+'/history');return r.json();}
