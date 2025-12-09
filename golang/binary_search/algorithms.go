package main

import (
	"bufio"
	"log"
	"os"
	"sort"
	"strconv"
	"strings"
	"time"
)

type BinarySearchAlgorithms struct {
	orderedList []int
}

func (bsa *BinarySearchAlgorithms) readFile(path string) error {
	file, err := os.Open(path)
	if err != nil {
		return err
	}
	defer file.Close()

	scanner := bufio.NewScanner(file)
	nums := []int{}

	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		n, err := strconv.Atoi(line)
		if err != nil {
			return err
		}
		nums = append(nums, n)
	}

	if err := scanner.Err(); err != nil {
		return err
	}

	sort.Ints(nums)
	bsa.orderedList = nums
	return nil
}

func (bsa *BinarySearchAlgorithms) execute(value int) int {
	result := -1
	loopCount := 1
	firstIndex := 0
	lastIndex := len(bsa.orderedList) - 1
	middleIndex := (firstIndex + lastIndex) / 2

	for firstIndex <= lastIndex {
		log.Printf("Loop count: %d", loopCount)
		loopCount++

		if bsa.orderedList[middleIndex] < value {
			firstIndex = middleIndex + 1
		} else if bsa.orderedList[middleIndex] == value {
			result = middleIndex
			break
		} else {
			lastIndex = middleIndex - 1
		}
		middleIndex = (firstIndex + lastIndex) / 2
	}
	return result
}

func main() {
	start := time.Now()

	bsa := BinarySearchAlgorithms{}

	err := bsa.readFile("golang/binary_search/aleatory_numbers.txt")
	if err != nil {
		log.Fatal("Erro ao ler arquivo:", err)
	}

	result := bsa.execute(36)
	deltaTime := time.Since(start)

	log.Printf("Result: %d", result)
	log.Printf("Execution time: %d ms", deltaTime.Milliseconds())
}
