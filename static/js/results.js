function load_pop(path) {
    document.getElementById("iframe").contentWindow.document.body.onclick = function() {
        console.log(path)
window.open("http://eschyles.mireene.com/", "", "width=400, height=300,  scrollbars=1");
    }
}