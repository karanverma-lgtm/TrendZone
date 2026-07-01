document.addEventListener("DOMContentLoaded", function(){

    const lenis = new Lenis()

    function raf(time) {
        lenis.raf(time)
        requestAnimationFrame(raf)
    }
    
    requestAnimationFrame(raf)

    function startLoader() {
        let counterElement = document.querySelector(".count p")
        let currentValue = 0
    
        function updateCounter() {
            if (currentValue < 100){
                let increment = Math.floor(Math.random() * 10) + 1
                currentValue = Math.min(currentValue + increment, 100)
                counterElement.textContent = currentValue + "%"
    
                let delay = Math.floor(Math.random() * 200) + 25
                setTimeout(updateCounter, delay)
            }
        }

        if(counterElement) {
            updateCounter()
        }
    }
    startLoader()

    let indexAnime = document.querySelector(".preloader")

    if(indexAnime) {
        gsap.to(".count", { opacity: 0, delay: 3.5,duration: 0.5 })

        let loadingAnimation = gsap.timeline()
        
        loadingAnimation.from(".title", { y:"100px", opacity:0, duration:.5, stagger:.1 })
        loadingAnimation.to(".title span", { y:"100%", duration:.5, delay:1.5, stagger:.05 })
        loadingAnimation.to(".title",{ width:"fit-content" })
        loadingAnimation.to(".title span", {y:"0%", duration:.5, stagger:.05 })
        loadingAnimation.to(".title span:last-child", { opacity:1 })
        .to(".loader-fg",{ height: "0", duration:1, ease: "Expo.easeInOut"})
        .to(".preloader",{ height: "0%", duration:1, ease: "Expo.easeInOut", delay:-1})
    }   
})

function dynamicDot(){
    let field = document.querySelector(".landing")
    let dot = document.querySelector(".dot")
    let magnetBtn = document.querySelector(".landing-btn")

    if(field){
        field.addEventListener("mousemove", function(position){
            gsap.to(dot,{
                x:position.x,
                y:position.y
            })
        })
        
        field.addEventListener("mouseenter", function(){
            gsap.to(dot,{
                scale:1,
                opacity:1
            })
        })
        
        field.addEventListener("mouseleave", function(){
            gsap.to(dot,{
                scale:0,
                opacity:0
            })
        })
        
        magnetBtn.addEventListener("mousemove", function(){
            gsap.to(dot,{
                scale:8,
                mixBlendMode: "difference"
            })
        })
        
        magnetBtn.addEventListener("mouseleave", function(){
            gsap.to(dot,{
                scale:1,
                mixBlendMode: "unset"
            })
        })
    }
}

dynamicDot()

function morph() {
    let morphAnimation = gsap.timeline()
    morphAnimation.to(".landing",{ height: "0", bottom:"100%", duration:1, ease: "Expo.easeInOut"})
    morphAnimation.to(".hero", {opacity:1, duration:.5 })
    morphAnimation.from(".web-logo", { y:"-100px", duration:1, ease: "Expo.easeInOut"})
    morphAnimation.from(".nav-toggle", { y:"-100px", duration:1, ease: "Expo.easeInOut", delay:-.5})
    morphAnimation.from(".hero-title h1", { y:"50%", opacity:0, duration:1 })
    morphAnimation.from(".scroll-down", { y:"50%", opacity:0, duration:1 })

    morphAnimation.to(".scroll-down", { 
        opacity:0, 
        duration:1,
        scrollTrigger: {
            trigger:".scroll-down",
            scroll:"body",
            start:"top 70%",
            end: "top 75%",
            scrub: 2,
        }
    })

    let screenMob = window.matchMedia("(min-width: 280px) and (max-width: 667px)")
    let screenTab = window.matchMedia("(min-width: 668px) and (max-width: 1199px)")

    if (screenMob.matches){
        gsap.to(".testimonials-container",{
            transform: "translateX(-85%)",
            scrollTrigger:{
                trigger:".testimonials-section",
                scroll:"body",
                start:"top 0%",
                end:"top -250%",
                scrub:2,
                pin:true,
            }
        })
    // } if (screenTab.matches) {
    //     gsap.to(".testimonials-container",{
    //         transform: "translateX(-70%)",
    //         scrollTrigger:{
    //             trigger:".testimonials-section",
    //             scroll:"body",
    //             start:"top 0%",
    //             end:"top -250%",
    //             scrub:2,
    //             pin:true,
    //         }
    //     })
    } else {
        gsap.to(".testimonials-container",{
            transform: "translateX(-60%)",
            scrollTrigger:{
                trigger:".testimonials-section",
                scroll:"body",
                start:"top 0%",
                end:"top -250%",
                scrub:2,
                pin:true,
            }
        })
    }
}

function sidebarToggleOpen() {
    let sidebarAmine = gsap.timeline()
    sidebarAmine.to(".sidebar", { right:0, opacity:1, duration:.2, ease: "Expo.easeInOut"})
    sidebarAmine.from(".tzi-sidebar-body a", { opacity:0, x:"150px", filter: "blur(10px)", duration:.5, delay:-.009, stagger:.05})
}

function sidebarToggleClose() {
    let sidebarAmine = gsap.timeline()
    sidebarAmine.to(".sidebar", { right:"-100%", duration:.2, ease: "Expo.easeInOut"})
}

function pageLoading() {
    let animeInit = document.querySelector(".page-container")

    let pageAnimation = gsap.timeline()

    if(animeInit) {
        pageAnimation.from(".page-container", { opacity:0, filter: "blur(10px)", duration:1, })
        pageAnimation.from(".web-logo", { y:"-100px", duration:1, ease: "Expo.easeInOut"})
        pageAnimation.from(".nav-toggle", { y:"-100px", duration:1, ease: "Expo.easeInOut", delay:-.8})
        pageAnimation.from(".service-page-heading , .gsap-top-animation", { y:"50%", filter: "blur(10px)", opacity:0, duration:1, delay:-.8 })
        pageAnimation.from(".scroll-down", { y:"50%", opacity:0, duration:1 })
        gsap.to(".scroll-down", { 
            opacity:0, 
            duration:1,
            scrollTrigger: {
                trigger:".scroll-down",
                scroll:"body",
                start:"top 70%",
                end: "top 75%",
                scrub: 2,
            }
        })
    }
}

document.addEventListener("DOMContentLoaded", function(){
    pageLoading()
})

async function shareBlog() {
    if (navigator.share) {
        try {
            await navigator.share({
                title: document.title,
                url: window.location.href
            });
        } catch (error) {
            console.error('Error sharing the blog:', error);
        }
    } else {
        alert("Your browser/device does not support Web Share API")
    }
}

function numberCheck(input) {
    input.addEventListener('input', function (event) {
        let maxLength = 10;
        if (input.value.length > maxLength) {
            input.value = input.value.slice(0, maxLength);
        }
    });
}

let file_name = document.querySelector("#careersResume")
let span = document.querySelector(".file_name_class")
let fileTrigger = document.querySelector("#careersResume")

if(fileTrigger){
    file_name.addEventListener("change", function(event){
        let name = String(file_name.value).split("\\").splice(-1)
        span.textContent = name
    })
}

const eventContainers = document.querySelectorAll('.event-container');
const popupSlider = document.querySelector('.popup-slider');
const sliderImg = document.querySelector('.slider-img');
const closeBtn = document.querySelector('.close-btn');
const prevBtn = document.querySelector('.prev-btn');
const nextBtn = document.querySelector('.next-btn');
const overlay = document.querySelector('.slider-overlay');

let currentImages = [];
let currentIndex = 0;

eventContainers.forEach((container) => {
    const images = container.querySelectorAll('.event-img-arr img');
    images.forEach((img, index) => {
        img.addEventListener('click', () => {
            currentImages = Array.from(images);
            currentIndex = index;

            showImage();
            popupSlider.classList.add('visible');
            gsap.fromTo(popupSlider, { opacity: 0 }, { opacity: 1, duration: 0.5 });
            gsap.fromTo(sliderImg, { opacity: 0 }, { opacity: 1, duration: 0.5 });
        });
    });
});

function showImage() {
    sliderImg.src = currentImages[currentIndex].src;
}

closeBtn.addEventListener('click', () => {
    gsap.to(popupSlider, { opacity: 0, duration: 0.5, onComplete: () => popupSlider.classList.remove('visible') });
});

prevBtn.addEventListener('click', () => {
    currentIndex = (currentIndex - 1 + currentImages.length) % currentImages.length;
    gsap.fromTo(sliderImg, { opacity: 0 }, { opacity: 1, duration: 0.5 });
    showImage();
});

nextBtn.addEventListener('click', () => {
    currentIndex = (currentIndex + 1) % currentImages.length;
    gsap.fromTo(sliderImg, { opacity: 0 }, { opacity: 1, duration: 0.5 });
    showImage();
});

overlay.addEventListener('click', () => {
    gsap.to(popupSlider, { opacity: 0, duration: 0.5, onComplete: () => popupSlider.classList.remove('visible') });
});

