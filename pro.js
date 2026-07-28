        function getComputerChoice() {

            const choices = ['rock', 'paper', 'scissors'];
            const randomIndex = Math.floor(Math.random() * choices.length);
            return choices[randomIndex];

        }

        function getHumanChoice() {
            const userInput = prompt("Enter rock, paper, or scissors:").toLowerCase();
            if (['rock', 'paper', 'scissors'].includes(userInput)) {
                return userInput;
            } else {
                alert("Invalid choice. Please try again.");
                return getHumanChoice();
            }
        }

        let computerScore = 0;
        let humanScore = 0;

        function playRound(humanChoice, computerChoice) {

            if (humanChoice === computerChoice) {
                alert(`It's a tie! Both chose ${humanChoice}.`);
            } else if (
                (humanChoice === 'rock' && computerChoice === 'scissors') ||
                (humanChoice === 'paper' && computerChoice === 'rock') ||
                (humanChoice === 'scissors' && computerChoice === 'paper')
            ) {
                humanScore++;
                alert(`You win! ${humanChoice} beats ${computerChoice}.`);
            } else {
                computerScore++;
                alert(`You lose! ${computerChoice} beats ${humanChoice}.`);
            }

            alert(`Score: You - ${humanScore}, Computer - ${computerScore}`);
        

}

function playGame() {
    while (humanScore < 5 && computerScore < 5) {
        const humanSelection = getHumanChoice();
        const computerSelection = getComputerChoice();
        playRound(humanSelection, computerSelection);
    }

    if (humanScore === 5) {
        alert("Congratulations! You won the game!");
    } else {
        alert("Sorry! The computer won the game.");
    }
}

const humanSelection = getHumanChoice();
const computerSelection = getComputerChoice();

playRound(humanSelection, computerSelection);


        console.log(getComputerChoice());
        console.log(getHumanChoice());
