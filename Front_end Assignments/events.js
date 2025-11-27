// Button click to show current date and time
function showDateTime(){
    var now = new Date();
    alert(now);
}

// Form validation: text box must not be empty
function validateForm(){
    var x = document.getElementById("name").value;
    if(x == ""){
        alert("Text box cannot be empty");
        return false;
    }
    return true;
}

// Using console.log() for debugging
function debugExample(){
    var a = 10;
    var b = 20;
    var c = a + b;
    console.log("Value of c is: " + c);
}
