========================================
hpack: HTTP/2 Header Encoding for Python
========================================

.. image:: https://github.com/python-hyper/hpack/workflows/CI/badge.svg
    :target: https://github.com/python-hyper/hpack/actions
    :alt: Build Status
.. image:: https://readthedocs.org/projects/hpack/badge/?version=latest
    :target: https://hpack.readthedocs.io/en/latest/
    :alt: Documentation Status

.. image:: https://raw.github.com/python-hyper/documentation/master/source/logo/hyper-black-bg-white.png

This library contains the HTTP/2 HPACK header encoding logic for use in Python
programs that implement HTTP/2. It is used primarily in the `python-hyper/h2`_
project. It provides a pure-Python codebase that is capable of encoding /
decoding HPACK binary data. It is intended to be used as a library, and not as a
standalone application.

The primary references are:

* `RFC 7541`_ - HPACK: Header Compression for HTTP/2

.. _RFC 7541: https://datatracker.ietf.org/doc/html/rfc7541


Documentation
=============

Documentation is available at https://hpack.readthedocs.io .

Quickstart:

.. code-block:: python

    from hpack import Encoder, Decoder

    headers = [
        (':method', 'GET'),
        (':path', '/jimiscool/'),
        ('X-Some-Header', 'some_value'),
    ]

    e = Encoder()
    encoded_bytes = e.encode(headers)

    d = Decoder()
    decoded_headers = d.decode(encoded_bytes)


Contributing
============

We welcome contributions from anyone! Unlike many other projects we are happy to
accept cosmetic contributions and small contributions, in addition to large
feature requests and changes.

Before you contribute (either by opening an issue or filing a pull request),
please `read the contribution guidelines`_.

.. _read the contribution guidelines: http://hyper.readthedocs.org/en/development/contributing.html

License
=======

This library is made available under the MIT License. For more details, see the
``LICENSE`` file in the repository.

Authors
=======

This library was created by Cory Benfield, is actively maintained by the
`python-hyper`_ team, with contributions from others.

.. _`python-hyper`: https://github.com/python-hyper
.. _`python-hyper/h2`: https://github.com/python-hyper/h2
