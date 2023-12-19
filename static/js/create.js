document.addEventListener('DOMContentLoaded', function () {
    const urlCheckButton = document.querySelector('#url-check-button');
    const urlInput = document.querySelector('#basic-url');
    const urlMessage = document.querySelector('#url-message');
    const saveButton = document.querySelector('#save-button')
    const previewButton = document.querySelector('#preview-button');
    const htmlTextarea = document.querySelector('#html-textarea');

    urlCheckButton.addEventListener('click', function () {
        const desiredURL = urlInput.value;

        // 서버로 요청을 보내는 함수
        function checkURLAvailability(url) {
            return fetch(`/@/api/check-url?desiredURL=${url}`)
                .then(response => response.json())
                .then(data => {
                    if (data.available) {
                        saveButton.disabled = false
                        urlInput.readOnly = true
                        urlInput.value = data.path
                        urlMessage.style.color = 'green'
                        urlMessage.textContent = 'Available!';

                    } else {
                        saveButton.disabled = true
                        urlInput.value = ''
                        urlMessage.style.color = 'red'
                        urlMessage.textContent = 'Unavailable!';
                    }
                })
                .catch(error => {
                    console.error('Error:', error);
                });
        }

        // URL 사용 가능 여부 확인 요청 보내기
        checkURLAvailability(desiredURL);
    });

    previewButton.addEventListener('click', function () {
        const htmlContent = htmlTextarea.value;

        // 모달 창 열기
        const previewModal = new bootstrap.Modal(document.getElementById('previewModal'));
        previewModal.show();

        // 미리보기 프레임에 HTML 내용 적용
        const previewFrame = document.getElementById('previewFrame');
        const previewDocument = previewFrame.contentDocument;
        previewDocument.open();
        previewDocument.write(htmlContent);
        previewDocument.close();
    });


});