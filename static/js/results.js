function load_pop(path) {
    document.getElementById("iframe").contentWindow.document.body.onclick = function () {
        window.open(path);
    }
}