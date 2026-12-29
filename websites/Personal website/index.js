
function changePage(name){
        let sections = document.querySelectorAll('.section');
        sections.forEach(section => {
            section.classList.remove("active")
    });
    document.getElementById(name).classList.add('active');
};


const hobbies ={
    gaming:{
        img: "./images/gaming.png",
        desc: "I mostly enjoy sandbox games, RPG games, incrementals<br>and story-based games. Some of my favourite games/game series are Minecraft, Pokemon, Ace Attorney, Honkai Star Rail. In the future I’m also interested in trying to make my own games!"
    },
    keyboard:{
        img: "./images/keyboard.jpg",
        desc: "I started learning keyboard in 9th grade and continued till 11th grade. I stopped it in 12th grade because of JEE but now i try to practice keyboard every weekend. I have finished up to grade 3 in trinity keyboard and grade 2 in music theory."
    },
    debating:{
        img: "./images/debating.jpg",
        desc: "I started debating im my first semester and so far im really liking it. IIT Bombay mainly follows british parliamentary debate format. I’m not extremely good at debating yet but I hope to keep  getting better!"
    },
    mathematics:{
        img: "./images/mathematics.png",
        desc: "I’ve always had a interest in math since i was a kid. My interest in math usually manifests in watching many  math videos on youtube or solving math problems for fun.  Im also considering to get a minor in math or statistics  in the future"
    },
    tabletennis:{
        img: "./images/tabletennis.jpg",
        desc: "Table Tennis is my favourite sport. I played it somewhat  regularly from 6th to 8th but then stopped playing it  in lockdown period. I don’t regularly play it however i’m always up for a table tennis game."
    },
    musiclistening:{
        img: "./images/gaming.png",
        desc: "I mostly enjoy sandbox games, RPG games, incrementals and story-based games. Some of my favourite games/game series are Minecraft, Pokemon, Ace Attorney, Honkai Star Rail. In the future I’m also interested in trying to make my own games!"
    },
};

let clickedbefore = false;


function showHobby(hobby) {
    if(!clickedbefore){
        clickedbefore = true;
        document.getElementById("hello").classList.add("roundedbox");
        document.getElementById("hobbies").style.height = "900px";
        document.getElementById("hobbydetails").style.display = "block";

    }
    document.getElementById("bighobbyimage").src = hobbies[hobby].img;
    document.getElementById("bighobbyimage").style.border = "1px solid black";
    document.getElementById("hobbydesc").innerHTML = hobbies[hobby].desc;
    };