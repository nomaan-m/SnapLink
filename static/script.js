// =========================
// Elements
// =========================

const form = document.getElementById("url-form");

const longUrl = document.getElementById("long-url");
const alias = document.getElementById("alias");

const result = document.getElementById("result");

const originalUrl = document.getElementById("original-url");
const shortUrl = document.getElementById("short-url");

const copyBtn = document.getElementById("copy-btn");
const status = document.getElementById("status");


// =========================
// Copy Button
// =========================

copyBtn.addEventListener("click", function(){

    navigator.clipboard.writeText(shortUrl.textContent.trim());


    status.textContent = "Copied Successfully!";


    setTimeout(function(){

        status.textContent = "URL Shortened Successfully";

    },2000);

});

window.addEventListener("load", function () {

    const result = document.getElementById("result");

    if (result.style.display === "block") {
        result.scrollIntoView({
            behavior: "smooth"
        });
    }

});

