# Web Browser Engineering

https://browser.engineering/

## Introduction

What the difference between the web and the internet?

With all that’s changed, some things have stayed the same, the core building blocks that are the essence of the web:

- The web is a network of information linked by hyperlinks.
- The user uses a user agent, called a browser, to navigate the web.
- Information is requested with the HyperText Transfer Protocol (HTTP) and structured with the HTML document format.
- Documents are identified by Uniform Resource Locators (URLs), not by their content, and may be dynamically generated.
- Web pages can link to auxiliary assets in different formats, including images, videos, Cascading Style Sheets (CSS), and JavaScript.
- All these building blocks are open, standardized, and free to use or reuse.

### Browser Code Concepts

inversion of control, constraint programming, and declarative programming

### History of the Web

As We May Think essay
Memex

Computers, and the internet, allow us to process and store the information we want. But it is the web that helps us organize and find that information, that knowledge, making it useful.

The concept of hypertext documents linked by hyperlinks was invented in 1964–65 by Project Xanadu, led by Ted Nelson

Douglas Engelbart’s mother of all demos, 1968

In 1989–1990, the first web browser (named WorldWideWeb, see Figure 4) and web server (named httpd, for HTTP Daemon, according to UNIX naming conventions) were born, written by Tim Berners-Lee.

The first web page: https://info.cern.ch/hypertext/WWW/TheProject.html

There was clearly a need for something like Enquire (Enquire was a predecessor web-like database system, also written by Berners-Lee.) but accessible to everyone. I wanted it to scale so that if two people started to use it independently, and later started to work together, they could start linking together their information without making any other changes. This was the concept of the web.

This quote captures one of the key value propositions of the web: its decentralized nature.

Browser Wars

In parallel with these developments was another, equally important, one—the standardization of web APIs. In October 1994, the World Wide Web Consortium (W3C) was founded to provide oversight and standards for web features.

Later on, the HTML specification ended up moving to a different standards body called the WHATWG, but CSS and other features are still standardized at the W3C. JavaScript is standardized at yet another standards body, TC39 (Technical Committee 39) at ECMA. HTTP is standardized by the IETF. The important point is that the standards process set up in the mid-1990s is still with us.

### Exercises

iii-1 What comes next? Based on what you learned about how the web came about and took its current form, what trends do you predict for its future evolution? For example, do you think it’ll compete effectively against other non-web technologies and platforms?

iii-2 What became of the original ideas? The way the web works in practice is significantly different than the memex; one key difference is that there is no built-in way for the user of the web to add links between pages or notate them. Why do you think this is? Can you think of other goals from the original work that remain unrealized?

## Loading Pages

### Downloading Web Pages

A web browser displays information identified by a URL. And the first step is to use that URL to connect to and download information from a server somewhere on the internet.

Use nc command to test network connections
https://en.wikipedia.org/wiki/Netcat

HTTP Codes

the 100s are informational messages;
the 200s mean you were successful;
the 300s request follow-up action (usually a redirect);
the 400s mean you sent a bad request;
the 500s mean the server handled the request badly.
