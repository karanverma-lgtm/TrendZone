// ###TOOLTIP###

let screenWidth = window.matchMedia("(min-width: 1080px)")
if (screenWidth.matches) {
    const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
    const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))
}

// -----------------------------------------------------

// ###DATE_PICKER###

flatpickr("input[type=date]", {
    disableMobile: "true"
});
flatpickr("input[type=datetime]", {
    enableTime: true,
    dateFormat: "Y-m-d H:i",
    disableMobile: "true"
});

// -----------------------------------------------------

// ###SUMMERNOTE###

$('.summernoteInit').summernote({
    placeholder: 'Enter Description',
    tabsize: 2,
    height: 250,
    toolbar: [
        ['style', ['style']],
        ['font', ['bold', 'underline', 'clear']],
        ['para', ['ul', 'ol', 'paragraph']],
        ['table', ['table']],
        ['insert', ['link', 'picture']],
        ['view', ['fullscreen', 'codeview', 'help']]
    ]
});

// -----------------------------------------------------

// ###SELECT_SEARCH###

try {
    $(document).ready(function () {
        $('#selectCountry').select2();
        $('#selectState').select2();
    });
} catch (e) {

}

// -----------------------------------------------------

// ###SHOW_PASSWORD###

let btns = document.querySelectorAll(".show-password")
btns.forEach((btn) => {
    let passwordField = btn.previousElementSibling
    btn.addEventListener('click', function (event) {
        if (passwordField.getAttribute("type") === 'password') {
            btn.classList.add('show-password-active')
            passwordField.setAttribute("type", "text")
        } else {
            btn.classList.remove('show-password-active')
            passwordField.setAttribute("type", "password")
        }
    })
})

// -----------------------------------------------------

// ###OTP_VERIFICATION###

document.addEventListener('DOMContentLoaded', function () {
    const inputs = document.querySelectorAll('.ap-otp-input');
    inputs.forEach((input, index) => {
        input.addEventListener('input', function () {
            let maxLength = 1;
            if (this.value.length > maxLength) {
                this.value = this.value.slice(0, maxLength);
            }
            if (this.value && index + 1 < inputs.length) {
                inputs[index + 1].focus();
            }
        });

        input.addEventListener('keydown', function (event) {
            if (!this.value && event.key === "Backspace" && index > 0) {
                inputs[index - 1].focus();
            }
        });

    });
});

// -----------------------------------------------------

// ###SIDEBAR###

let sidebarProcess = document.querySelector('.sidebar')

if (sidebarProcess) {
    document.addEventListener("DOMContentLoaded", function () {
        let savedState = localStorage.getItem('sidebarState');
        if (savedState === "expanded") {
            expandSidebarLabels();
        } else {
            collapseSidebarLabels();
        }
    });

    function sidebarExpand() {
        let savedState = localStorage.getItem('sidebarState');

        if (savedState === "expanded") {
            collapseSidebarLabels();
            localStorage.setItem('sidebarState', 'collapsed');
        } else {
            expandSidebarLabels();
            localStorage.setItem('sidebarState', 'expanded');
        }
    }

    function expandSidebarLabels() {
        let asideOptionLabels = document.querySelectorAll(".aside-op-label");
        let accordionOptionLabels = document.querySelectorAll(".accordion-option-text");
        let asideOption = document.querySelector(".aside-options")

        asideOptionLabels.forEach(label => {
            label.style.display = "block";
        });

        accordionOptionLabels.forEach(label => {
            label.style.display = "block";
        });

        asideOption.classList.remove("aside-options-collapse")
    }

    function collapseSidebarLabels() {
        let asideOptionLabels = document.querySelectorAll(".aside-op-label");
        let accordionOptionLabels = document.querySelectorAll(".accordion-option-text");
        let asideOption = document.querySelector(".aside-options")

        asideOptionLabels.forEach(label => {
            label.style.display = "none";
        });

        accordionOptionLabels.forEach(label => {
            label.style.display = "none";
        });

        asideOption.classList.add("aside-options-collapse")
    }
}

// -----------------------------------------------------

// #####NUMBER_CHECK#####

function numberCheck(input) {
    input.addEventListener('input', function (event) {
        let maxLength = 10;
        if (input.value.length > maxLength) {
            input.value = input.value.slice(0, maxLength);
        }
    });
}

// -----------------------------------------------------

// ###HandleFileUpload###

// function nameDom() {
//     let placeholder = document.querySelector(".product-img-info")
//     let labelField = document.querySelector(".product-img-selected")
//     let fileInput = document.querySelector("#productImgs")

//     labelField.innerHTML = "";

//     let files = fileInput.files;

//     for (let i = 0; i < files.length; i++) {
//         let nameContainer = document.createElement("span")
//         let name = document.createTextNode(files[i].name)
//         nameContainer.appendChild(name)
//         labelField.appendChild(nameContainer)

//         if (i < files.length - 1) {
//             labelField.appendChild(document.createTextNode(", "))
//         }
//     }

//     placeholder.style.display = "none"
//     labelField.style.display = "block"
// }

// function editNameDom() {
//     let placeholder = document.querySelector(".edit-product-img-info")
//     let labelField = document.querySelector(".edit-product-img-selected")
//     let fileInput = document.querySelector("#editProductImgs")


//     labelField.innerHTML = "";

//     let files = fileInput.files;

//     for (let i = 0; i < files.length; i++) {
//         let nameContainer = document.createElement("span")
//         let name = document.createTextNode(files[i].name)
//         nameContainer.appendChild(name)
//         labelField.appendChild(nameContainer)

//         if (i < files.length - 1) {
//             labelField.appendChild(document.createTextNode(", "))
//         }
//     }

//     placeholder.style.display = "none"
//     labelField.style.display = "block"
// }

// function nameDomPDF() {
//     let placeholder = document.querySelector(".product-pdf-info")
//     let labelField = document.querySelector(".product-pdf-selected")
//     let fileInput = document.querySelector("#productPDF")

//     labelField.innerHTML = "";

//     let files = fileInput.files;

//     for (let i = 0; i < files.length; i++) {
//         let nameContainer = document.createElement("span")
//         let name = document.createTextNode(files[i].name)
//         nameContainer.appendChild(name)
//         labelField.appendChild(nameContainer)

//         if (i < files.length - 1) {
//             labelField.appendChild(document.createTextNode(", "))
//         }
//     }

//     placeholder.style.display = "none"
//     labelField.style.display = "block"
// }

// function editNameDomPDF() {
//   let placeholder = document.querySelector(".edit-product-pdf-info")
//   let labelField = document.querySelector(".edit-product-pdf-selected")
//   let fileInput = document.querySelector("#editProductPDF")

//   labelField.innerHTML = "";

//   let files = fileInput.files;

//   for (let i = 0; i < files.length; i++) {
//       let nameContainer = document.createElement("span")
//       let name = document.createTextNode(files[i].name)
//       nameContainer.appendChild(name)
//       labelField.appendChild(nameContainer)

//       if (i < files.length - 1) {
//           labelField.appendChild(document.createTextNode(", "))
//       }
//   }

//   placeholder.style.display = "none"
//   labelField.style.display = "block"
// }


// -----------------------------------------------------

// ###THEME###

const themeSwitch = document.querySelector("#theme")
let darkMode = localStorage.getItem("darkMode")
let themeRoot = document.querySelector(":root")

const enableDarkmode = () => {
    themeSwitch.innerHTML = '<svg width="35" height="35" viewBox="0 0 35 35" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M17.5007 23.6968C20.9249 23.6968 23.7007 20.9209 23.7007 17.4968C23.7007 14.0727 20.9249 11.2969 17.5007 11.2969C14.0766 11.2969 11.3008 14.0727 11.3008 17.4968C11.3008 20.9209 14.0766 23.6968 17.5007 23.6968Z" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M17.5039 2V5.09997" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M17.5039 29.9023V33.0023" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.54297 6.54297L8.72845 8.72845" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M26.2773 26.2695L28.4628 28.455" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00391 17.5H5.10388" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M29.9023 17.5H33.0023" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.72845 26.2695L6.54297 28.455" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M28.4628 6.54297L26.2773 8.72845" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    document.body.classList.add('dark-mode')
    localStorage.setItem("darkMode", "enabled")
}

const disableDarkmode = () => {
    themeSwitch.innerHTML = '<svg width="31" height="29" viewBox="0 0 31 29" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M15.5 1.5C13.7098 3.22391 12.7041 5.56203 12.7041 8C12.7041 10.438 13.7098 12.7761 15.5 14.5C17.2902 16.2239 19.7183 17.1924 22.25 17.1924C24.7817 17.1924 27.2098 16.2239 29 14.5C29 17.0712 28.2082 19.5846 26.7248 21.7224C25.2414 23.8602 23.133 25.5265 20.6662 26.5104C18.1994 27.4944 15.485 27.7518 12.8663 27.2502C10.2475 26.7486 7.84207 25.5105 5.95406 23.6924C4.06605 21.8743 2.78031 19.5579 2.2594 17.0362C1.7385 14.5144 2.00585 11.9006 3.02763 9.52511C4.04941 7.14967 5.77974 5.11935 7.99981 3.69089C10.2199 2.26244 12.83 1.5 15.5 1.5Z" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    document.body.classList.remove('dark-mode')
    localStorage.setItem("darkMode", null)
}

if (darkMode === 'enabled') {
    enableDarkmode()
}

if (themeSwitch) {

    themeSwitch.addEventListener('click', function (event) {
        darkMode = localStorage.getItem("darkMode")
        if (darkMode !== "enabled") {
            enableDarkmode()
        } else {
            disableDarkmode()
        }
    })

}

// -----------------------------------------------------

function generateAI() {
    const blogTitle = document.getElementById('blogTitle').value;
    const aiURL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=AIzaSyB_7p5ytWDI2GQmx_Djy1vUnznKtgR74CY"
    const data = {
        contents: [{
            parts: [{
                text : `Write an SEO-friendly blog post on the topic ${blogTitle}, with a word count between 1500 to 2000 words. 
                The blog should comprehensively cover various aspects of the topic.
                Ensure to incorporate the company's name "Trendzone India" and mention the website "https://www.trendzoneindia.com" within the content.
                Format the output as HTML code, providing only the content within the <body> tag. Do not use <h1> and <h2> tags in your formatting. 
                Use relevant keywords throughout the post to enhance SEO, and structure the article with headings, subheadings, and bullet points for better readability. 
                The tone should remain formal and informative to engage a professional audience.`
            }]
        }]
    };
    if (blogTitle) {
        let aiBtn = document.querySelector('#aiBtn')
        let aiBtnText = document.querySelector('.loaded-text')
        let aiBtnLoader = document.querySelector('.loading-anime')

        aiBtnText.style.display = "none"
        aiBtnLoader.style.display = "block"
        aiBtn.disabled = true
        
        fetch(aiURL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', },
            body: JSON.stringify(data),
        }).then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        }).then(data => {
            let content = data['candidates'][0]['content']['parts'][0]['text'].replace(/^```html\s*/, '').replace(/```\s*$/, '')
            $('.summernoteInit').summernote('code', content);
            aiBtnLoader.style.display = "none"
            aiBtnText.style.display = "block"
            aiBtn.disabled = false
    
        }).catch(error => {
            console.error('Error:', error);
        });
    }else {
        alert("Please enter a title")
    }
}