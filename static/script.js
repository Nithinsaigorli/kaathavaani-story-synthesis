const storyInput = document.getElementById("story");
const countDisplay = document.getElementById("count");

if (storyInput && countDisplay) {

    storyInput.addEventListener("input", function () {

        countDisplay.textContent = this.value.length;

    });

}
