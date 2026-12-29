
const urlForContries = 'https://v6.exchangerate-api.com/v6/34e1d885a628809890e372c0/codes';

let countryArray = [];


fetch(urlForContries)
    .then(response => {
        if (!response.ok) {
        throw new Error('Network response was not ok');
        }
        return response.json();
        }
    ).then(data => {
        countryArray = data.supported_codes;
        const startcountry = document.getElementById('startcurrency')
        countryArray.forEach(element => {
            let name = element[0] + '(' + element[1] + ')';
            const option = document.createElement('option');
            option.value = element[0]; 
            option.textContent = name;
            startcountry.appendChild(option)
        });
        const endcountry = document.getElementById('endcurrency')
        countryArray.forEach(element => {
            let name = element[0] + '(' + element[1] + ')';
            const option = document.createElement('option');
            option.value = element[0]; 
            option.textContent = name;
            endcountry.appendChild(option)
        });
    })
    .catch(error => {
        console.log("We have an error; " + error);
    })

document.getElementById('convert').addEventListener('click', function() {
    let startcode = document.getElementById('startcurrency');
    let endcode = document.getElementById('endcurrency');
    let number = document.getElementById('number');
    if(startcode.value != "" && endcode.value != "" && number.value != ""){
        let dis = document.getElementById('displayer');
        dis.style.color = "black";
        const urlForConversion = 'https://v6.exchangerate-api.com/v6/34e1d885a628809890e372c0/latest/' + startcode.value;
        console.log(urlForConversion);
        fetch(urlForConversion)
            .then(response => {
                if (!response.ok) {
                throw new Error('Network response was not ok');
                }
                return response.json();
                }
            ).then(data => {
                const converting = data.conversion_rates;
                let newval = converting[endcode.value] * number.value;
                let final = document.getElementById('final');
                final.value = newval;
            })
            .catch(error => {
                console.log("We have an error; " + error);
            })
        }
    else{
        console.log("inputs are not entered")
        let dis = document.getElementById('displayer')
        dis.innerText = "All of the inputs have not been entered!"
        dis.style.color = "red";
        let final = document.getElementById('final');
        final.value = "";
    }
})

document.getElementById('midcons').addEventListener('click', function() {
    let startcode = document.getElementById('startcurrency');
    let endcode = document.getElementById('endcurrency');
    let number = document.getElementById('number');
    if(startcode.value != "" && endcode.value != "" && number.value != ""){
        let dis = document.getElementById('displayer');
        dis.style.color = "black";
        const urlForConversionstart = 'https://v6.exchangerate-api.com/v6/34e1d885a628809890e372c0/latest/' + startcode.value;
        console.log(urlForConversionstart);
        fetch(urlForConversionstart)
            .then(response => {
                if (!response.ok) {
                throw new Error('Network response was not ok');
                }
                return response.json();
                }
            ).then(data => {
                const startconv = data.conversion_rates;
                const urlForConversionend = 'https://v6.exchangerate-api.com/v6/34e1d885a628809890e372c0/latest/' + endcode.value;
                fetch(urlForConversionend)
                .then(response => {
                    if (!response.ok) {
                    throw new Error('Network response was not ok');
                    }
                    return response.json();
                    }
                ).then(data2 => {
                    const endconv = data2.conversion_rates;
                    const finmap = new Map(Object.entries(endconv));
                    const finarr = new Array();
                    console.log(typeof(finmap));
                    finmap.forEach((value,key) => {
                        let totalconv =  startconv[key] / value;
                        console.log(totalconv);
                        finarr.push([key,totalconv]);
                    })
                    finarr.sort((a, b) => b[1]-a[1]);
                    let dis = document.getElementById('displayer');
                    dis.style.color = "green";
                    console.log(finarr)
                    dis.innerHTML = "The top three options for midconverting are <br> 1.)" + finarr[0][0] + " rate="+finarr[0][1] + " which leads to a final value of " + (number.value*finarr[0][1]) + "<br> 2.)" + finarr[1][0] + " rate=" + finarr[1][1] + " which leads to a final value of " + (number.value*finarr[1][1]) + "<br> 3.)"+ finarr[2][0] + " rate="+finarr[2][1] + " which leads to a final value of " + (number.value*finarr[2][1]) +  "<br> compared to the actual rate of " + startconv[endcode.value] + " between " + startcode.value + " and " + endcode.value + " which would lead to " + number.value*startconv[endcode.value];
                })
            })
            .catch(error => {
                console.log("We have an error; " + error);
            })
        }
    else{
        console.log("inputs are not entered")
        let dis = document.getElementById('displayer')
        dis.innerText = "All of the inputs have not been entered!"
        dis.style.color = "red";
        let final = document.getElementById('final');
        final.value = "";
    }
})

