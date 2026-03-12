var foldBtns = document.getElementsByClassName("fold-button");

for (var i = 0; i < foldBtns.length; i++) {
    foldBtns[i].addEventListener("click", function(e) {
        var element = e.target;
        while (element && !element.classList.contains("one-post")) {
            element = element.parentElement;
        }
        if (element.classList.contains("folded")) {
            e.target.innerHTML = "Свернуть";
            element.classList.remove("folded");
        } else {
            e.target.innerHTML = "Развернуть";
            element.classList.add("folded");
        }
    });
}