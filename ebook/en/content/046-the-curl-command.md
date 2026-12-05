# The `curl` command

The `curl` command sends requests to a server and transfers data to or from it, most often over HTTP and HTTPS.

## What it does

`curl` talks to a server at a URL and prints the answer in the terminal. It supports many protocols, including HTTP, HTTPS, FTP and SFTP. People use it to download files, check whether a website works, look at HTTP headers and test web APIs (services that programs talk to over HTTP).

By default, `curl` sends a `GET` request and writes the body of the answer to the terminal. It does not save anything to a file unless you ask it to with `-o` or `-O`. It also does not follow redirects unless you add `-L`.

`curl` is installed on most Linux systems. If it is missing, install it with `sudo apt install curl` on Ubuntu and Debian, or `sudo dnf install curl` on Fedora and RHEL. Run `curl --version` to check.

## Syntax

```bash
curl [OPTIONS] URL
```

- `OPTIONS` change the request, the output and how errors are handled. `curl` has more than 200 options.
- `URL` is the address to send the request to.

## Common options

| Option | Long form | What it does |
|:---|:---|:---|
| `-o FILE` | `--output FILE` | Saves the answer to `FILE` |
| `-O` | `--remote-name` | Saves the answer to a file with the same name as on the server |
| `-L` | `--location` | Follows redirects to the new address |
| `-I` | `--head` | Shows only the response headers |
| `-i` | `--include` | Shows the response headers before the body |
| `-s` | `--silent` | Hides the progress bar and error messages |
| `-S` | `--show-error` | Shows errors even when `-s` is used |
| `-f` | `--fail` | Fails with an error on HTTP errors such as `404`, instead of printing the error page |
| `-X METHOD` | `--request METHOD` | Uses another HTTP method, such as `POST`, `PUT` or `DELETE` |
| `-H HEADER` | `--header HEADER` | Adds a header to the request |
| `-d DATA` | `--data DATA` | Sends `DATA` in the body of a `POST` request |
| `-v` | `--verbose` | Shows the full request and response, for troubleshooting |

## Examples

### 1. Show a web page in the terminal

```bash
curl https://example.com
```

`curl` prints the HTML source of the page. This is the simplest use of `curl`.

### 2. Download a file

```bash
curl -L -O https://github.com/bobbyiliev/101-linux-commands/releases/latest/download/101-linux-commands.epub
```

`-O` saves the file in the current directory as `101-linux-commands.epub`. GitHub sends a redirect for this kind of link, so `-L` is needed to reach the real file.

### 3. Download a file and give it a new name

```bash
curl -L -o linux-book.epub https://github.com/bobbyiliev/101-linux-commands/releases/latest/download/101-linux-commands.epub
```

### 4. Show only the headers

```bash
curl -I https://example.com
```

Example output:

```text
HTTP/2 200
date: Sat, 05 Dec 2026 10:37:02 GMT
content-type: text/html; charset=utf-8
server: cloudflare
last-modified: Fri, 04 Dec 2026 18:02:55 GMT
accept-ranges: bytes
```

The first line shows the HTTP status. `200` means OK, `301` means the page has moved, `404` means not found and `500` means a server error.

### 5. Follow a redirect

```bash
curl -sI http://github.com
```

Example output:

```text
HTTP/1.1 301 Moved Permanently
Content-Length: 0
Location: https://github.com/
```

The `Location` header shows the new address. Add `-L` to make `curl` go there.

### 6. Show only the status code

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://example.com
```

Example output:

```text
200
```

`-o /dev/null` throws the page away, and `-w` prints the status code. This is useful in scripts that check if a site is up.

### 7. Send data with a POST request

```bash
curl -d 'name=alex' https://httpbin.org/post
```

`-d` sends the data as a form and makes the request a `POST`. To send JSON, add a header:

```bash
curl -H 'Content-Type: application/json' -d '{"name": "alex"}' https://httpbin.org/post
```

### 8. Stop on HTTP errors

```bash
curl -fsS https://example.com/missing
```

Example output:

```text
curl: (22) The requested URL returned error: 404
```

Without `-f`, `curl` prints the error page and exits with success. With `-f`, it exits with an error code, so a script can see that the request failed.

## Tips and common mistakes

- Put URLs that contain `&` or `?` in quotes, for example `curl 'https://example.com/search?q=linux&page=2'`. Otherwise the shell treats `&` as a special character.
- `curl` prints to the terminal by default. If you download a binary file, such as a ZIP file, without `-o` or `-O`, you get unreadable characters on your screen.
- `-o` with a small `o` takes a file name. `-O` with a capital `O` uses the name from the URL.
- Do not use `-k` (`--insecure`) to hide certificate errors on real sites. It turns off the check that you are talking to the right server.
- Be careful with `curl URL | bash`. It runs a script from the internet without showing it to you first. Download it, read it, then run it.

## Try it yourself

1. Run `curl -I https://example.com` and find the status code and the `content-type` header.
2. Run `curl -o page.html https://example.com` and open `page.html` with `less`.
3. Run `curl -s -o /dev/null -w '%{http_code}\n'` with a URL that does not exist on a site and see which code you get.

## Going further

- `curl -v URL` shows each step of the connection, including the TLS handshake and all headers.
- `curl -u alex URL` sends a user name and asks for the password, for sites with basic login.
- `curl -C - -O URL` resumes a download that stopped.
- `curl --json '{"name": "alex"}' URL` (curl 7.82 and later) sends JSON and sets the right headers for you.

## Related commands

- `wget`: downloads files and whole websites.
- `nc`: opens raw TCP and UDP connections.
- `ping`: checks whether a host answers.
- `dig`: looks up DNS records for a domain.
