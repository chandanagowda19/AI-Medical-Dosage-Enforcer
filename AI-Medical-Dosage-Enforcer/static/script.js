console.log("AI Pediatric Drug Dosage Calculator Loaded Successfully");

function filterMedicine() {

    let input = document.getElementById("search").value.toUpperCase();

    let select = document.getElementById("drug");

    let option = select.getElementsByTagName("option");

    for (let i = 0; i < option.length; i++) {

        let txt = option[i].text.toUpperCase();

        if (txt.indexOf(input) > -1) {
            option[i].style.display = "";
        }
        else {
            option[i].style.display = "none";
        }

    }

}