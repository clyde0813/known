document.getElementById("ai-button").addEventListener("click", async function() {
    // "생성 중..."을 특정 textarea에 표시
    var textarea = document.getElementById("html-textarea");
    textarea.value = "생성 중...";

    // 특정 URL로 보낼 데이터 및 URL 설정
    var postData = document.getElementById("ai-textarea").value;
    var postUrl = "";

    try {
        // POST 요청 보내기
        var response = await postDataToServer(postUrl, postData);

        // 응답값을 textarea에 입력
        textarea.value = response;
    } catch (error) {
        // 요청 실패 시의 처리
        textarea.value = "POST 요청이 실패하였습니다.";
        console.error(error);
    }
});

// Promise를 사용하여 POST 요청을 보내는 함수
function postDataToServer(url, data) {
    return new Promise(function(resolve, reject) {
        var xhr = new XMLHttpRequest();
        xhr.open("POST", url, true);
        xhr.setRequestHeader("Content-Type", "application/x-www-form-urlencoded");

        xhr.onload = function() {
            if (xhr.status === 200) {
                resolve(xhr.responseText);
            } else {
                reject(xhr.statusText);
            }
        };

        xhr.onerror = function() {
            reject("네트워크 에러");
        };

        xhr.send("data=" + encodeURIComponent(data));
    });
}