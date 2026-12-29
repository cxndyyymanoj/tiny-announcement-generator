# Task 2: N-Gram Text Generator and Evaluation

## 1. Learn the idea

Read the first 20 lines of `data/announcements_train.txt`. The file has plain reminders,
departure notices, delay notices, lost-and-found notices and Hindi lines.
It is messy on purpose: extra spaces, capital letters, `<br>` and `<b>` tags, `&amp;`,
times like `8:15 pm`, `17.15` and `09:00 hrs`, cut-off lines, empty lines and many repeats.

## 2. Load the lines

| Measure | Count |
| --- | --- |
| Lines in the file | 3,200 |
| Non-empty lines | 3,174 |
| Words in the non-empty lines (split with `tokenize`) | 47,565 |
| Different words in the non-empty lines | 335 |
| Clean lines after the cleaning rules | 1,058 |
| Words in the clean lines | 18,071 |
| Different words in the clean lines | 273 |

The model adds two special tokens (`</s>` and `<unk>`), so the model vocabulary is 275.

## 3. Count word pairs

Counted on the 1,058 clean lines. The three most common next words:

| Word | Next word 1 | Next word 2 | Next word 3 |
| --- | --- | --- | --- |
| ferry | to (511) | jetty (113) | — (only two next words) |
| jetty | 1 (255) | 2 (123) | 3 (33) |

## 4. Write new lines

Trigram model (n = 3, k = 0.01), sampling with temperature 0.5 and seed 42.
Each line is built one word at a time from the start of the line.

1. the 06:10 ferry to rajhans ghat is delayed by 10 minutes due to an engine check.
2. the 06:00 ferry to rajhans ghat will leave from jetty 2. departure at 13:30.
3. the 18:30 ferry to rajhans ghat, please board mv kanakchampa. please collect it from the ticket counter at rajhans ghat is delayed by 5 minutes due to low water.
4. the 10:00 ferry to shimulbari ghat is delayed by 25 minutes due to an engine check.
5. the 13:30 ferry to phulpara ghat is delayed by 20 minutes due to low water.
6. the 10:00 ferry to rajhans ghat will leave from jetty 1 se chalegi.
7. the 08:15 ferry to shimulbari ghat, please board mv shalik. please collect it from the ticket counter at rajhans ghat is delayed by 40 minutes due to heavy traffic on the river.
8. a blue phone cover was found on mv doyel at jetty 1. departure at 08:00.
9. the 18:00 ferry to phulpara ghat is delayed by 30 minutes due to fog.
10. a green pair of glasses was found on mv bulbuli at jetty 2 se chalegi.

## 5. Judge the 10 lines

Rule: **makes sense** = reads like a real announcement and agrees with the timetable;
**almost** = reads like an announcement but one part is wrong or two sentences are mixed;
**nonsense** = broken or mixed-up text.

| # | Judgement | Why | Fact check |
| --- | --- | --- | --- |
| 1 | almost | Reads well, but the real 06:10 ferry goes to kalachar ghat, not rajhans ghat. | impossible |
| 2 | almost | The 06:00 ferry to rajhans ghat leaves from jetty 1, and the line adds a second time, 13:30. | impossible |
| 3 | nonsense | Three templates are glued into one sentence. | impossible |
| 4 | almost | Reads well, but there is no 10:00 departure to shimulbari ghat. | impossible |
| 5 | makes sense | The 13:30 ferry to phulpara ghat exists, and the sentence is clean. | valid |
| 6 | nonsense | No 10:00 ferry to rajhans ghat, and English and Hindi are mixed. | impossible |
| 7 | nonsense | Two templates are glued together; a lost item is claimed in a departure sentence. | impossible |
| 8 | almost | A lost-and-found line with a departure sentence added at the end. | no_claim |
| 9 | makes sense | Clean sentence and it agrees with the timetable. | valid |
| 10 | nonsense | A lost-and-found line that ends with a Hindi ferry phrase. | no_claim |

**Copied word for word?** Yes. Line 9 is exactly a line in the clean training file
(`line in train_set` is True). None of the other 9 lines is copied.

## 6. What I learned

The model is good at the shape of an announcement. It learned that a time comes before
"ferry to", that a ghat name comes after "to", and that "delayed by ... minutes due to ..."
follows. So most of its lines sound fluent, and some of them are fully correct.
But it only looks at the last two words, so it cannot check a fact.
It picks "rajhans ghat" after "ferry to" because that pair is common, not because a boat
goes there at that time. It also glues parts of different sentence types together, for
example a lost-and-found line and a delay line, because both can follow common words like
"please" or "ghat". The timetable is not stored in the model; the model stores only word
counts. The 10 lines show this: 6 look like real announcements, but only 2 match the
timetable, and 1 of those is copied. A boat really leaving at that time can only be known
by checking the timetable, so every generated line needs a fact check before it is read out.
