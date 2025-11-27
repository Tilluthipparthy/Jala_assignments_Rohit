// Single line comment
/* Multi-line
   comment example */

// Array of fruits and sort descending on button click
var fruits = ["Apple","Mango","Banana","Orange"];
function sortFruits(){
    var i, j, temp;
    for(i=0;i<fruits.length;i++){
        for(j=i+1;j<fruits.length;j++){
            if(fruits[i]<fruits[j]){
                temp=fruits[i];
                fruits[i]=fruits[j];
                fruits[j]=temp;
            }
        }
    }
    alert(fruits);
}

// For/In loop example
var person = {firstName:"Rohit", lastName:"Kumar"};
for(var key in person){
    console.log(key + " : " + person[key]);
}

// Object access in two ways
console.log(person.firstName);
console.log(person["lastName"]);

// Variable hoisting example
x = 5;
var x;
console.log(x);

// Strict mode example
"use strict";
// y = 10; // would cause error if uncommented

// Counter example
var count = 0;
function increment(){
    count = count + 1;
    document.getElementById("counter").innerHTML = count;
}

// "this" keyword example
function hideButton(btn){
    btn.style.display = "none";
}

// Call and Apply example
var obj = {num: 5};
function showNum(a,b){
    alert(this.num + " " + a + " " + b);
}
showNum.call(obj,1,2);
showNum.apply(obj,[1,2]);

// Getter and Setter example
var counterObj = {
    value:0,
    get val(){
        return this.value;
    },
    set val(x){
        this.value = x;
    }
};
counterObj.val = 10;
console.log(counterObj.val);

// Object prototype example
function Person(name){
    this.name = name;
}
Person.prototype.greet = function(){
    console.log("Hello " + this.name);
}
var p = new Person("Rohit");
p.greet();
