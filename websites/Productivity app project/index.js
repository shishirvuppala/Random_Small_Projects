
let deficits = "CS104 = -11.6(AA if i grind)<br> MA110 = -11.5(AA maybe if i grind) <br> CH117 = -9.25(AB or maybe AA) <br> BB101 = -15.287 (AB) <br> MS101 = idk bruh at this point (AB)";

window.onload = function() {
    document.getElementById("deficitstrack").innerHTML = deficits;
  };


function settingtoggle(){
    console.log("HELLO");
    const setdia = document.getElementById("settingdialog");
    if(setdia.classList.contains("hidden")){
        setdia.classList.remove("hidden");
        setdia.classList.add("showing");
    } 
    else{
        setdia.classList.remove("showing");
        setdia.classList.add("hidden");
    }
}

function toggleon(idofparent){
    const onbutton = document.querySelector(idofparent + " .on");
    const offbutton = document.querySelector(idofparent + " .off");
    onbutton.classList.remove("raised");
    onbutton.classList.add("down");
    offbutton.classList.remove("down");
    offbutton.classList.add("raised");
    if(idofparent = "#deficitsshower"){
        document.getElementById('deficits').classList.add("showing")
        document.getElementById('deficits').classList.remove("hidden")
    }
}

function toggleoff(idofparent){
    const onbutton = document.querySelector(idofparent + " .on");
    const offbutton = document.querySelector(idofparent + " .off");
    offbutton.classList.remove("raised");
    offbutton.classList.add("down");
    onbutton.classList.remove("down");
    onbutton.classList.add("raised");
    if(idofparent = "#deficitsshower"){
        document.getElementById('deficits').classList.add("hidden")
        document.getElementById('deficits').classList.remove("showing")
    }
}

let colorset = {
    "red" : ['#E25050','#AF1D1D','#E87373','#D32222','#DD2C2C','#8C1717'],
    "green" : ['#64CE84','#2C8C49','#83D89C','#36AB59','#45C46B','#226D39'],
    "purple" : ['#CE85C5','#A04095','#DCA7D6','#B950AD','#C56DBB','#83347A']
}


function colorchange(color){
    document.documentElement.style.setProperty("--lightcol", colorset[color][0]);
    document.documentElement.style.setProperty("--darkcol", colorset[color][1]);
    document.documentElement.style.setProperty("--hoverlightcol", colorset[color][2]);
    document.documentElement.style.setProperty("--hoverdarkcol", colorset[color][3]);
    document.documentElement.style.setProperty("--activelightcol", colorset[color][4]);
    document.documentElement.style.setProperty("--activedarkcol", colorset[color][5]);
}

function showdeficitbox(){
    document.getElementById("editdeficitbox").classList.add("showing");
    document.getElementById("editdeficitbox").classList.remove("hidden");
    document.getElementById("editdeficitboxtext").value = deficits;
}

function submitdeficit(){
    console.log("submit");
    deficits = document.getElementById("editdeficitboxtext").value;
    console.log(deficits);
    document.getElementById("deficitstrack").innerHTML = deficits;
    document.getElementById("editdeficitbox").classList.add("hidden");
    document.getElementById("editdeficitbox").classList.remove("showing");
}

function canceldeficit(){
    console.log(deficits);
    document.getElementById("editdeficitbox").classList.add("hidden");
    document.getElementById("editdeficitbox").classList.remove("showing");
}

function select(theid){
    console.log("hello");
    const x = document.querySelector(".Navbarbutton.current");
    x.classList.toggle("current");
    x.classList.toggle("notcurrent");
    const y = document.getElementById(theid);
    y.classList.toggle("current");
    y.classList.toggle("notcurrent");
}