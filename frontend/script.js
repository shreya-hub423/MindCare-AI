function check(){

fetch("http://127.0.0.1:5000/predict",
{
method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

stress:stress.value,
sleep:sleep.value,
mood:mood.value

})

})

.then(res=>res.json())
.then(data=>{

document.getElementById("result").innerHTML =
data.recommendation+
"<br>Reward Score: "+data.reward;

})

}