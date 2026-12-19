
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func parse(text string) (int, error) {
	return strconv.Atoi(strings.TrimSpace(text))
}

func main() {
	scanner := bufio.NewScanner(os.Stdin)

	for i := 0; i < 2; i++ {
		if !scanner.Scan() {
			break
		}

		n, err := parse(scanner.Text())

		if err != nil {
			fmt.Println("Not a number")
		} else {
			fmt.Println(n * 2)
		}
	}
}

