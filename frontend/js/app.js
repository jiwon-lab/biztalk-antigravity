const form = document.querySelector("#convert-form");
const audience = document.querySelector("#audience");
const original = document.querySelector("#original");
const convertButton = document.querySelector("#convert-button");
const result = document.querySelector("#result");
const copyButton = document.querySelector("#copy-button");
const status = document.querySelector("#status");
const emptyResult = result.textContent;

function showStatus(message, isError = false) {
  status.toggleAttribute("data-error", isError);
  status.textContent = message;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (convertButton.disabled) return;

  const text = original.value;
  const targetAudience = new FormData(form).get("target_audience");

  if (!text.trim()) {
    showStatus("변환할 문장을 입력해 주세요.", true);
    original.focus();
    return;
  }

  if (!targetAudience) {
    showStatus("받는 사람을 선택해 주세요.", true);
    audience.querySelector("input").focus();
    return;
  }

  convertButton.disabled = true;
  convertButton.textContent = "변환 중…";
  original.readOnly = true;
  audience.disabled = true;
  copyButton.disabled = true;
  result.textContent = emptyResult;
  showStatus("문장을 변환하고 있습니다.");

  try {
    const response = await fetch("/api/convert", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, target_audience: targetAudience }),
    });

    if (!response.ok) {
      showStatus(response.status === 422
        ? "원문과 받는 사람을 확인해 주세요."
        : "변환에 실패했습니다. 잠시 후 다시 시도해 주세요.", true);
      return;
    }

    const data = await response.json();
    result.textContent = data.converted_text;
    copyButton.disabled = false;
    showStatus("변환이 완료되었습니다.");
  } catch {
    showStatus("변환 결과를 가져오지 못했습니다. 연결을 확인한 뒤 다시 시도해 주세요.", true);
  } finally {
    original.readOnly = false;
    audience.disabled = false;
    convertButton.disabled = false;
    convertButton.textContent = "변환하기";
  }
});

copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(result.textContent);
    showStatus("결과를 복사했습니다.");
  } catch {
    showStatus("복사할 수 없습니다. 결과를 직접 선택해 복사해 주세요.", true);
  }
});
