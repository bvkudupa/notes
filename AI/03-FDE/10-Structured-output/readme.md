![alt text](image.png)

```
cat > /root/fde-structured-output/get-prose.py <<'PY'
> from openai import OpenAI
> 
> client = OpenAI()
> ticket = """From: maria.santos@example.com
> I was charged twice on my March invoice. Please fix this quickly,
> we are a small company and cash matters."""
> 
> resp = client.chat.completions.create(
>     model="deepseek-v4-flash",
>     messages=[{"role": "user", "content":
>         "Read this support ticket and tell me the category, the priority, "
>         "the customer, and a one-sentence summary.\n\n" + ticket}],
> )
> open("/root/fde-structured-output/prose-reply.txt", "w").write(
>     resp.choices[0].message.content)
> PY
root@escbash-lab:~/fde-structured-output# python3 /root/fde-structured-output/get-prose.py
root@escbash-lab:~/fde-structured-output# 
root@escbash-lab:~/fde-structured-output# cat > /root/fde-structured-output/try-parse.py <<'PY'
> import json
> 
> try:
>     data = json.load(open("/root/fde-structured-output/prose-reply.txt"))
>     result = "parsed ok: " + str(data)
> except json.JSONDecodeError as e:
>     result = "parse failed: " + str(e)
> 
> open("/root/fde-structured-output/parse-result.txt", "w").write(result + "\n")
> print(result)
> PY
root@escbash-lab:~/fde-structured-output# python3 /root/fde-structured-output/try-parse.py
parse failed: Expecting value: line 1 column 1 (char 0)
```