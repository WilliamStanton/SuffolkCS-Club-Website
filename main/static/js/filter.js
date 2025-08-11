const filter = document.getElementsByClassName('filter')[0]
let currentFilter = ""

// add event listeners for each category button
for (let btn of filter.children) {
    btn.addEventListener('click', () => {
        // check each post not meeting chosen category
        for (let post of document.getElementsByClassName("card")) {
            // show all posts if clicking already selected category
            if (btn.innerText === currentFilter) {
                post.style.display = "" // show posts
                currentFilter = "" // reset filter
            }

            // filter posts
            else {
                currentFilter = btn.innerText // update filter

                // show/hide post if category is met
                if (post.getElementsByTagName('h4')[0].innerText !== btn.innerText)
                    post.style.display = "none" // hide post
                else
                    post.style.display = "" // show post
            }
        }
    })
}