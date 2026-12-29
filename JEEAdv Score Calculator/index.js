const parser = new DOMParser();
paper1responses = {};
paper2responses = {};
paper1counter = 1;
paper2counter = 1;
const subjectarray = ["Math","Physics","Chemistry"]
const paper1answerkey = {1:"C",2:"A",3:"C",4:"C",
    5:"AC",6:"AD",7:"AD",
    8:105,9:[1.15,1.25],10:762,11:[2.35,2.45],12:96,13:2,
    14:"C",15:"B",16:"A",
    17:"A",18:"D",19:"A",20:"C",
    21:"BD",22:"D",23:"AD",
    24:2,25:[21,25],26:3,27:new Set([0.5,0.75]),28:[75,79],29:72,
    30:"C",31:"A",32:"C",
    33:"A",34:"A",35:"B",36:"B",
    37:"BC",38:"AB",39:"B",
    40:100 , 41:[2.2,2.3] , 42:[-7.2,-7] , 43:[29.8,29.95] , 44:280 , 45:175,
    46:"A",47:"B",48:"B"}
const paper2answerkey = {1:"C",2:"B",3:"C",4:"A",
    5:"AB",6:"AC",7:"AC",8:"BCD",
    9:[0.7,0.8] , 10:6 , 11:[0.27,0.33] , 12:-2 , 13:-2 , 14:[0.2,0.3] , 15:3 , 16:21,
    17:"B",18:"C",19:"C",20:"bonus",
    21:"ABC",22:"AB",23:"A",24:"ABC",
    25:[1.65,1.67] , 26:[11.7,11.9] , 27:1.6 , 28:[2.3,2.4] , 29:0.2 , 30:1.2 , 31:[167,171] , 32:[26,33] ,
    33:"A",34:"A",35:"D",36:"C",
    37:"CD",38:"BD",39:"AC",40:"BC",
    41:[10.85,11.1] , 42:[3.85,4.15] , 43:[15.5,16.5] , 44:[4,4.25] , 45:[2.4,2.55] , 46:[105.4,105.6] , 47:[7.5,7.8] , 48:2,
}
    
paper1keymap = {}
paper2keymap = {}
optionrange = ['A','B','C','D']

function questionswrite(section,responsedict,whichpaper,curmap){
    const questions = section.querySelectorAll(".question-pnl");
    tempdict = {};
    type = "";
    counter = 0;
    tempmap = {}
    if(whichpaper==1){
        counter = paper1counter;
    }
    if(whichpaper==2){
        counter = paper2counter;
    }
    questions.forEach(question => {
        const outertable = question.querySelector('table');
        const innertd = outertable.querySelector('tbody > tr > td');
        const innerTables = innertd.querySelectorAll('table');
        question = innerTables[0];
        params = innerTables[1].querySelectorAll('tbody > tr');
        type = params[0].querySelector('td.bold').textContent;
        id = params[1].querySelector('td.bold').textContent;
        parts = question.querySelectorAll('tbody > tr');
        if(type == "MCQ"){
            ansgiven = params[3].querySelector('td.bold').textContent;
            map = {};
            optionrange.forEach((option,i) => {
                map[parts[3+i].querySelectorAll("td")[1].querySelector("img").getAttribute("src").slice(-5,-4).toUpperCase()] = option
            })
            tempdict[id] = ansgiven;
            tempmap[id] = map;
        }
        else if(type == "MSQ"){
            ansgiven = params[3].querySelector('td.bold').textContent.split(',');
            map = {};
            optionrange.forEach((option,i) => {
                map[parts[3+i].querySelectorAll("td")[1].querySelector("img").getAttribute("src").slice(-5,-4).toUpperCase()] = option
            })
            tempdict[id] = ansgiven;
            tempmap[id] = map;
        }
        else if(type == "SA"){
            ansgiven = parts[4].querySelector('td.bold').textContent;
            tempdict[id] = ansgiven;
            tempmap[id] = "";
        }
        else{ // unrecognised format :(
            tempdict[id] = " -- "
        }
    });
    const sortedkeys = Object.keys(tempdict).sort();
    for(const key of sortedkeys){
        responsedict[counter]=[type,key,tempdict[key]];
        curmap[counter] = tempmap[key];
        counter = counter + 1;
    }
    if(whichpaper==1){
        paper1counter = counter;
    }
    if(whichpaper==2){
        paper2counter = counter;
    }
}



function analyse(){
    paper1  = parser.parseFromString(document.getElementById("paper1").value, 'text/html');
    paper2  = parser.parseFromString(document.getElementById("paper2").value, 'text/html');
    paper1sections = paper1.querySelectorAll("div.section-cntnr");
    paper2sections = paper2.querySelectorAll("div.section-cntnr");
    numberofsections = paper1sections.length;
    paper1sections.forEach((section,i) =>{
        questionswrite(section,paper1responses,1,paper1keymap);
    })
    numberofsections = paper1sections.length;
    paper2sections.forEach((section,i) =>{
        questionswrite(section,paper2responses,2,paper2keymap);
    })
    paper1stat = actualchecker("paper1res",paper1responses,paper1keymap,paper1answerkey);
    paper2stat = actualchecker("paper2res",paper2responses,paper2keymap,paper2answerkey);
    score = paper1stat[3]+paper2stat[3];
    const div1 = document.getElementById("res");
    const h3 = document.createElement("h3");
    h3.textContent = "You have achieved a score of " + String(score) + " in JEE Advanced 2025"
    div1.appendChild(h3);
    const table1 = document.createElement("table");
    const table = document.createElement("tablebody");
    tr = document.createElement("tr");
    td1 = document.createElement("td");
    td1.textContent = "";
    td2 = document.createElement("td");
    td2.textContent = "Paper-1";
    td3 = document.createElement("td");
    td3.textContent = "Paper-2";
    td4 = document.createElement("td");
    td4.textContent = "Total";
    tr.appendChild(td1);
    tr.appendChild(td2);
    tr.appendChild(td3);
    tr.appendChild(td4);
    table.appendChild(tr);
    sub = ["Math","Physics","Chemistry","Total"];
    for(let i = 0;i<4;i++){
        tr = document.createElement("tr");
        td1 = document.createElement("td");
        td1.textContent = sub[i];
        td2 = document.createElement("td");
        td2.textContent = paper1stat[i];
        td3 = document.createElement("td");
        td3.textContent = paper2stat[i];
        td4 = document.createElement("td");
        td4.textContent = paper1stat[i]+paper2stat[i];
        tr.appendChild(td1);
        tr.appendChild(td2);
        tr.appendChild(td3);
        tr.appendChild(td4);
        table.appendChild(tr);
    }
    table1.appendChild(table);
    div1.appendChild(table1);
}


function actualchecker(idname,responses,keymap,answerkey){
    scores = [];
    // make the table first
    const div1 = document.getElementById(idname);
    const table1 = document.createElement("table");
    const tablehead = document.createElement("thead");
    const trh = document.createElement("tr");
    const th1 = document.createElement("th");
    th1.textContent = "Ques No.";
    const th2 = document.createElement("th");
    th2.textContent = "Given Answer";
    const th3 = document.createElement("th");
    th3.textContent = "Correct Answer";
    const th4 = document.createElement("th");
    th4.textContent = "Score";
    trh.appendChild(th1);
    trh.appendChild(th2);
    trh.appendChild(th3);
    trh.appendChild(th4);
    tablehead.appendChild(trh);
    table1.appendChild(tablehead);
    tablebody = document.createElement("tbody");
    // check the paper
    for(let i = 0;i<(Object.keys(answerkey).length);i++){
        // table 
        if(i%16==0){
            tr = document.createElement("tr");
            td1 = document.createElement("td");
            td1.colSpan = 4;
            if(i == 0){
                td1.textContent = "MATH";
            }
            if(i == 16){
                td1.textContent = "PHYSICS";
            }
            if(i == 32){
                td1.textContent = "CHEMISTRY";
            }
            tr.appendChild(td1);
            tablebody.appendChild(tr);
        }
        score = 0
        if(responses[i+1][0] == "MCQ"){
            if(responses[i+1][2] == " -- "){
                score = 0
            }
            else if(answerkey[i+1] == "bonus"){
                score=4;
            }
            else{
                corans = keymap[i+1][answerkey[i+1]];
                if(responses[i+1][2] == corans){
                    arr = [13,14,15];
                    if(arr.includes(i%16)){
                        score = 4
                    }
                    else{
                        score = 3
                    }
                }
                else{
                    score = -1
                }
            }
        }
        if(responses[i+1][0] == "MSQ"){
            if(responses[i+1][2] == " -- "){
                score = 0;
            }
            else if(answerkey[i+1] == "bonus"){
                score=4;
            }
            else{
                corans = [];
                anslol = [...answerkey[i+1]]
                anslol.forEach(ans => {
                    alterans = keymap[i+1][ans];
                    corans.push(alterans);
                })
                score = 0;
                ansarr = responses[i+1][2];
                for(const ans of ansarr){
                    if(corans.includes(ans)){
                        score = score + 1;
                    }
                    else{
                        score = -2;
                        break;
                    }
                }
                if(score != -2){
                    if(ansarr.length == corans.length){
                        score = 4;
                    }
                }
            }
        }
        if(responses[i+1][0] == "SA"){
            if(responses[i+1][2] == " -- "){
                score = 0
            }
            else if(answerkey[i+1] == "bonus"){
                score=4;
            }
            else{
                corans = answerkey[i+1];
                if(Array.isArray(corans)){
                    if(corans[0] <= responses[i+1][2] && responses[i+1][2] <= corans[1]){
                        score = 4
                    }
                }
                else if(corans instanceof Set){
                    for (let value of corans) {
                        if(responses[i+1][2] == value){
                            score = 4
                        }
                    }
                }
                else{
                    if(responses[i+1][2] == corans){
                        score = 4
                    }
                }
            }
        }
        // enter details into the table
        scores.push(score);
        tr = document.createElement("tr");
        td1 = document.createElement("td");
        td1.textContent = i+1;
        td2 = document.createElement("td");
        td2.textContent = responses[i+1][2];
        td3 = document.createElement("td");
        if(responses[i+1][0] == "SA"){
            if(answerkey[i+1] == "bonus"){
                td3.textContent = answerkey[i+1]
            }
            else{
                corans = answerkey[i+1];
                if(Array.isArray(corans)){
                    td3.textContent = String(corans[0]) + " to " + String(corans[1]);
                }
                else if(corans instanceof Set){
                    let corarr = [...corans];
                    td3.textContent = String(corarr[0]) + " or " + String(corarr[1]);
                }
                else{
                    td3.textContent = answerkey[i+1];
                }
            }
        }
        else if(responses[i+1][0] == "MCQ"){
            if(answerkey[i+1] == "bonus"){
                td3.textContent = answerkey[i+1]
            }
            else{
                td3.textContent = keymap[i+1][answerkey[i+1]];
            }
        }
        else if(responses[i+1][0] == "MSQ"){
            if(answerkey[i+1] == "bonus"){
                td3.textContent = answerkey[i+1]
            }
            else{
                corans = [];
                anslol = [...answerkey[i+1]];
                anslol.forEach(ans => {
                    alterans = keymap[i+1][ans];
                    corans.push(alterans);
                })
                corans.sort();
                td3.textContent = corans;
            }
        }
        td4 = document.createElement("td");
        td4.textContent = score;
        tr.appendChild(td1);
        tr.appendChild(td2);
        tr.appendChild(td3);
        tr.appendChild(td4);
        tablebody.appendChild(tr);
    }
    table1.appendChild(tablebody);
    table1.style.border = "1px solid black";
    div1.appendChild(table1);
    // paper 2
    let mathsum = scores.slice(0, 16).reduce((acc, val) => acc + val, 0);
    let physum = scores.slice(16, 32).reduce((acc, val) => acc + val, 0);
    let chemsum = scores.slice(32, 48).reduce((acc, val) => acc + val, 0);
    let fullscore = scores.slice(0,48).reduce((acc,val)=> acc + val,0);
    return [mathsum,physum,chemsum,fullscore];
}