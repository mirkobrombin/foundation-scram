#!/bin/sh
# Writes testdata/certificates.txt: certificates signed in several ways, and
# the digest that a login is bound to, both in hexadecimal.
set -e
work=$(mktemp -d)
hex() { od -An -v -tx1 | tr -d ' \n'; }
one() {
    digest=$1
    shift
    openssl req -x509 -nodes -subj /CN=db.example -days 1 -keyout "$work/key" \
        -outform DER -out "$work/der" "$@" 2>"$work/log"
    printf '%s ' "$(hex <"$work/der")"
    if [ "$digest" = - ]; then echo -; return; fi
    openssl dgst "-$digest" -binary "$work/der" | hex
    echo
}
curve="ec -pkeyopt ec_paramgen_curve:P-256"
{
    one sha256 -newkey rsa:2048 -sha256
    one sha256 -newkey rsa:2048 -sha1
    one sha512 -newkey rsa:2048 -sha512
    one sha384 -newkey $curve -sha384
    one sha256 -newkey $curve -sha256
    one sha384 -newkey rsa:2048 -sha384 -sigopt rsa_padding_mode:pss
    one sha256 -newkey rsa:2048 -sha256 -sigopt rsa_padding_mode:pss
    one - -newkey ed25519
} >testdata/certificates.txt
rm -r "$work"
