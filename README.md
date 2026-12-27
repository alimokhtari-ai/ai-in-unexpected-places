# AI in unexpected places

**“There’s nothing in the fridge.”** Does that mean you checked, or that nobody has looked yet?

I use everyday situations to teach people how to test the assumptions inside an AI answer. Try the fridge with four inputs. Then choose a different setting and keep just one thing fixed.

[درس‌ها به فارسی](lessons.fa.md) · [Printable field log](FIELD_LOG.md) · [Four recorded outputs](results.jsonl)

## 01 / The fridge

A recipe needs lemon and water. A suggestion that quietly assumes tap water can sound reasonable even if the request was to use only listed ingredients. Decide when the assistant should ask a question before letting it write a recipe.

| Input | Expected action | Why |
| --- | --- | --- |
| Unknown inventory | Ask | A missing list says nothing about ingredients. |
| Confirmed empty list | List both purchases | We checked and neither item is available. |
| Lemon | List water separately | Buying something changes the task. |
| Lemon and water | Proceed | Each required name is present. |

Run these commands from this directory with Python 3.10+ and its standard library.

```sh
python3 pantry.py
python3 -m unittest -v
```

[The checker](pantry.py) compares literal ingredient names. It ignores amounts, substitutions, safety and nutrition. The four saved outputs come from that code. Testing a language model against them is still an open exercise.

## 02 / The jeweler

A designer changes the frame around a sound trace. Overlay the old and new outlines after removing the frames. Did a peak shift? Decide which features must stay put before asking a model for design options. [Compare two synthetic signals](https://github.com/alimokhtari-ai/how-i-think).

## 03 / The purple sun

Draw a purple sun yourself. Ask for three questions that help you understand the invented world. Cross out any question that assumes it has a morning. Which questions still work? Use your own sketch, without uploading anyone else’s work.

## 04 / The kebab table

Show the same permitted image to separate chats with opposite hints. Repeat with neutral prompts in fresh chats. Compare the change with the variation you see even when the words stay fixed. [Inspect the paired experiment](https://github.com/alimokhtari-ai/things-i-was-wrong-about). The model experiment is pending.

## Take it to work

An empty order list and a failed order lookup deserve different replies. Write the two messages before designing the prompt. If one says “You have no orders” and the other says “I couldn't check your orders”, your interface now preserves a distinction your data actually supports.

---

[Ali Mokhtari](https://github.com/alimokhtari-ai) · [Before the Prompt and the other experiments](https://github.com/alimokhtari-ai/before-the-prompt) · Built with assistance from Codex.
