const board = document.getElementById("board");
const turnText = document.getElementById("turn");
const info = document.getElementById("info");
const white = document.getElementById("white");
const black=document.getElementById("black");
const count = document.getElementById("count")
const moves =document.getElementById("moves");

let game=[
     ["r","n","b","q","k","b","n","r"],
    ["p","p","p","p","p","p","p","p"],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    ["P","P","P","P","P","P","P","P"],
    ["R","N","B","Q","K","B","N","R"]
];

let selected = null;
let legal =[];
let turn ="white";
let history=[];
let flipped = false;
let moveList=[];
let lastPawn=null;
let rights=[false,false,false,false,false,false];
let halfMoves = 0;
let gameOver=false;
let pending=null;

function showBoard(){
    board.innerHTML ="";

   