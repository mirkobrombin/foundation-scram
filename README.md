# scram

Logins that never send the password, for Foundation programs: SCRAM of RFC 5802 and RFC 7677 with SHA-1, SHA-256, SHA-384 or
SHA-512, as databases, mail servers and message brokers use it. Both sides are here.

- `NewClient` starts a login. Send `First`, give what comes back to `Answer` and send the result, and give what comes then
  to `Check`: it tells whether the server knows the password too.
- `NewSecret` makes what a server keeps of a password. `Text` and `ParseSecret` write and read it as PostgreSQL does.
- `Start` reads the first message of a client. `Challenge` and `Finish` of the `Server` give the two answers.
- `Decoy` makes a secret for names that do not exist, so that nobody can find out which ones do.
- `Binding` ties the login to the TLS connection below it, so that nobody can stand between the two sides.
- `BindCertificate` makes the binding from the certificate of the server.
- `Prepare` brings passwords beyond ASCII into the form that both sides use, with SASLprep of RFC 4013.

How the messages travel is for the protocol around it. Without TLS, somebody who listens can try passwords on what was said.

## Use

```
dependency scram ^0.1.0 registry foundation
```

```foundation
import scram

fn login(password String, send fn(String) String) Result<void, String> {
    var client = scram.NewClient(.SHA256, "anna", password, .None)
    const answered = client.Answer(send(client.First()))
    const answer = answered else reason {
        return .Err(reason)
    }
    client.Check(send(answer))
}
```

The tests hold the examples of both standards, a secret made by PostgreSQL, and 607 passwords prepared by Python, written by
`gen/passwords.py`. The bindings of certificates are compared with OpenSSL.

## License

MIT OR Apache-2.0.
