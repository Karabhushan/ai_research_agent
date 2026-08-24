async function runAgent(){
 const q=document.getElementById("q").value;
 const r=await fetch("http://127.0.0.1:8000/api/research",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q})});
 document.getElementById("out").textContent=JSON.stringify(await r.json(),null,2);
}
