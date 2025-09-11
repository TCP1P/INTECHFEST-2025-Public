# solver
### tldr for getting username
- The first step to get username have 2 ways to leaked it. first using FAST DNS REBINDING to bypass the origin such as https://github.com/nccgroup/singularity/wiki/Speed or you can using scroll to text in browser https://xsleaks.dev/docs/attacks/experiments/scroll-to-text-fragment/

### tldr for getting password
- to leak the password simply we can check if the response code is 2xx or not. because it using contains any. we can use redraw timing https://issues.chromium.org/issues/40077686 or we can use fast DNS rebinding again to make singularity origin to check if our input was 2xx or not but in here we need to get the IP of the docker network that attached we cant just give `web-existential-app` in the dns registry.

in this section solver
- Username leak Use `scroll to text fragment with symbols per correct char` ( ./1shot )
- Password Leak use History Correct Leak  `redraw timing and statistic` ( ./historyleak ) 
- Testing scroll to text exploit ( ./testing )